"""Offline publication checks. Uses only Python's standard library."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET
import argparse
import hashlib
import json
import re

parser = argparse.ArgumentParser()
parser.add_argument('--directory', default='dist')
args = parser.parse_args()
root = Path(args.directory).resolve()
errors = []

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.json = []
        self.schema = None
    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        self.tags.append((tag, attrs))
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.schema = ''
    def handle_data(self, data):
        if self.schema is not None:
            self.schema += data
    def handle_endtag(self, tag):
        if tag == 'script' and self.schema is not None:
            self.json.append(json.loads(self.schema))
            self.schema = None

pages = {}
for path in root.glob('*.html'):
    page = Page()
    page.feed(path.read_text(encoding='utf-8'))
    pages[path.name] = page
    tags = page.tags
    ids = [a['id'] for _, a in tags if 'id' in a]
    if len(ids) != len(set(ids)):
        errors.append(f'{path.name}: duplicate IDs')
    if path.name != 'realizacje.html' and sum(t == 'h1' for t, _ in tags) != 1:
        errors.append(f'{path.name}: expected one h1')
    for kind in ['description', 'robots']:
        if sum(t == 'meta' and a.get('name') == kind for t, a in tags) != 1:
            errors.append(f'{path.name}: missing or duplicate {kind}')
    canonicals = [a['href'] for t, a in tags if t == 'link' and a.get('rel') == 'canonical']
    if len(canonicals) != 1 or not canonicals[0].startswith('https://artefekt.pl/'):
        errors.append(f'{path.name}: invalid canonical')
    if path.name not in ['404.html', 'realizacje.html'] and not page.json:
        errors.append(f'{path.name}: no structured data')
    for tag, attrs in tags:
        if tag == 'img' and attrs.get('src') and not all(k in attrs for k in ['alt', 'width', 'height']):
            errors.append(f'{path.name}: image lacks alt or dimensions: {attrs.get("src")}')
        if tag == 'script' and attrs.get('src') and 'defer' not in attrs:
            errors.append(f'{path.name}: blocking script')

for filename, page in pages.items():
    for tag, attrs in page.tags:
        refs = [attrs[k] for k in ['href', 'src'] if attrs.get(k)]
        refs += [s.strip().split()[0] for s in attrs.get('srcset', '').split(',') if s.strip()]
        for ref in refs:
            parts = urlsplit(ref)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            target = (root / unquote(parts.path)).resolve()
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f'{filename}: missing asset {ref}')
            if parts.query.startswith('v=') and target.is_file():
                actual = hashlib.sha256(target.read_bytes()).hexdigest()[:10]
                if parts.query != 'v=' + actual:
                    errors.append(f'{filename}: stale cache version for {ref}')

blog = pages['artykuly.html']
assert sum(t == 'a' and 'nb-card' in a.get('class', '').split() for t, a in blog.tags) == 8
gallery = pages['projekty.html']
assert sum(t == 'img' for t, _ in gallery.tags) >= 199
ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
sitemap = ET.parse(root / 'sitemap.xml')
urls = [node.text for node in sitemap.findall('.//' + ns + 'loc')]
expected = {'https://artefekt.pl/' if name == 'index.html' else 'https://artefekt.pl/' + name for name in pages if name not in ['404.html', 'realizacje.html']}
if set(urls) != expected:
    errors.append('Sitemap does not match indexable pages')
if 'User-agent: OAI-SearchBot\nAllow: /' not in (root / 'robots.txt').read_text():
    errors.append('Search crawler policy is missing')
if not (root / 'og.jpg').is_file():
    errors.append('Social sharing image missing')
if any((root / p).exists() for p in ['REVIEW-NOTES.md', 'tests', 'scripts', '.git', 'content']):
    errors.append('Source-only material leaked into public output')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} HTML pages; metadata, JSON-LD, local assets, image dimensions, cache versions, static content and sitemap.')
