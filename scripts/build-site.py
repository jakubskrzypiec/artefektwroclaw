"""Package the static site and referenced assets, excluding source notes and tests."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import hashlib
import shutil

root = Path(__file__).resolve().parents[1]
destination = root / 'dist'
assert destination.resolve().parent == root and destination.name == 'dist'
if destination.is_symlink():
    raise RuntimeError('Refusing to replace a symlinked output directory')
if destination.exists():
    shutil.rmtree(destination)
destination.mkdir()

class Assets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        self.refs.extend(attrs[key] for key in ['src', 'href'] if attrs.get(key))
        self.refs.extend(item.strip().split()[0] for item in attrs.get('srcset', '').split(',') if item.strip())

pending = [p.relative_to(root) for p in root.glob('*.html')]
pending += [Path(name) for name in ['.htaccess', 'robots.txt', 'sitemap.xml', 'llms.txt', 'og.jpg', 'media/fonts/OFL.txt']]
copied = set()
while pending:
    relative = pending.pop()
    if relative in copied:
        continue
    source = (root / relative).resolve()
    if not source.is_relative_to(root) or not source.is_file():
        raise RuntimeError(f'Missing or unsafe site resource: {relative}')
    target = destination / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    copied.add(relative)
    if source.suffix not in ['.html', '.css', '.js']:
        continue
    content = source.read_text(encoding='utf-8')
    refs = []
    if source.suffix == '.html':
        parser = Assets()
        parser.feed(content)
        refs.extend(parser.refs)
    if source.suffix == '.css':
        refs.extend(re.findall(r'url\([\'"]?([^\)\'"\s]+)', content))
    if source.suffix == '.js':
        refs.extend(re.findall(r'[\'"]([^\'"\s<>]+\.(?:js|css|png|webp|jpe?g|svg|woff2))[\'"]', content))
        refs.extend(re.findall(r'media/[A-Za-z0-9_./-]+\.(?:woff2|webp|png|jpe?g|svg)', content))
    for ref in refs:
        parts = urlsplit(ref)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        candidate = (relative.parent / unquote(parts.path))
        normalized = (root / candidate).resolve()
        if normalized.is_relative_to(root):
            pending.append(normalized.relative_to(root))

# Fingerprint the actual deployment assets after copying them. Future CSS/JS edits
# therefore cannot leave visitors with stale cached files.
for page in destination.glob('*.html'):
    source = page.read_text(encoding='utf-8')
    def fingerprint(match):
        path = urlsplit(match.group(2)).path
        asset = destination / path
        if not asset.is_file():
            return match.group(0)
        version = hashlib.sha256(asset.read_bytes()).hexdigest()[:10]
        return match.group(1) + path + '?v=' + version + match.group(3)
    source = re.sub(r'((?:src|href)=[\'"])([^\'"<>]+\.(?:css|js)(?:\?[^\'"<>]*)?)([\'"])', fingerprint, source)
    page.write_text(source, encoding='utf-8')

size = sum((destination / p).stat().st_size for p in copied)
print(f'Packaged {len(copied)} public files, {size / 1024**2:.2f} MiB, in dist/.')
