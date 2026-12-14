<?php
declare(strict_types=1);

$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
$allowedOrigins = ['https://artefekt.pl', 'https://jakubskrzypiec.github.io'];
if (in_array($origin, $allowedOrigins, true)) {
    header('Access-Control-Allow-Origin: ' . $origin);
    header('Vary: Origin');
}
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

function respond(int $status, string $message): void
{
    http_response_code($status);
    if (strpos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['success' => $status === 200, 'message' => $message], JSON_UNESCAPED_UNICODE);
    } else {
        header('Content-Type: text/plain; charset=utf-8');
        echo $message;
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    respond(405, 'Formularz jest dostępny na https://artefekt.pl/kontakt.html');
}
if ($origin !== '' && !in_array($origin, $allowedOrigins, true)) {
    respond(403, 'Wyślij formularz bezpośrednio ze strony Artefekt.');
}
if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 32768) {
    respond(413, 'Wiadomość jest za długa.');
}

function field(string $name, int $maxBytes): string
{
    $value = $_POST[$name] ?? '';
    if (!is_string($value) || strlen($value) > $maxBytes || strpos($value, "\0") !== false || !preg_match('//u', $value)) {
        respond(422, 'Sprawdź dane w formularzu i spróbuj ponownie.');
    }
    return trim($value);
}

if (field('_honey', 400) !== '') {
    respond(422, 'Sprawdź dane w formularzu i spróbuj ponownie.');
}
$name = field('name', 400);
$email = field('email', 254);
$type = field('type', 200);
$message = field('message', 12000);
$phone = field('phone', 100);
$location = field('location', 400);
$size = field('size', 100);
if ($name === '' || $type === '' || $message === '' ||
    !filter_var($email, FILTER_VALIDATE_EMAIL) || field('consent', 10) !== 'on') {
    respond(422, 'Uzupełnij wymagane pola, sprawdź adres e-mail i zaznacz zgodę na kontakt.');
}

// Keep a fixed number of rate-limit slots. The files contain timestamps only.
$address = $_SERVER['REMOTE_ADDR'] ?? '';
$slot = substr(hash('sha256', $address), 0, 3);
$limit = @fopen(sys_get_temp_dir() . '/artefekt-contact-' . $slot, 'c+');
if ($limit !== false) {
    if (flock($limit, LOCK_EX)) {
        $lastAttempt = (int) stream_get_contents($limit);
        $now = time();
        if ($lastAttempt > $now - 15) {
            fclose($limit);
            respond(429, 'Odczekaj chwilę przed kolejną próbą wysłania.');
        }
        ftruncate($limit, 0);
        rewind($limit);
        fwrite($limit, (string) $now);
    }
    fclose($limit);
}

$studio = 'studio@artefekt.pl';
$body = implode("\n", [
    'Imię i nazwisko: ' . $name,
    'E-mail: ' . $email,
    'Telefon: ' . $phone,
    'Rodzaj inwestycji: ' . $type,
    'Lokalizacja: ' . $location,
    'Metraż: ' . $size,
    '',
    'Treść zgłoszenia:',
    $message,
]);

// Encode the body to preserve UTF-8 and safe line lengths during delivery.
$headers = [
    'From' => 'Artefekt <' . $studio . '>',
    'Reply-To' => $email,
    'MIME-Version' => '1.0',
    'Content-Type' => 'text/plain; charset=UTF-8',
    'Content-Transfer-Encoding' => 'base64',
];
if (!function_exists('mail') || !@mail($studio, 'Zapytanie ze strony Artefekt', chunk_split(base64_encode($body)), $headers)) {
    error_log('Artefekt contact form: Netart mail handoff failed.');
    respond(503, 'Nie udało się przekazać wiadomości do poczty.');
}
respond(200, 'Dziękujemy, wiadomość została przyjęta do wysyłki. Odpowiadamy w ciągu 2 dni roboczych.');
