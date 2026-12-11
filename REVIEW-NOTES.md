# Poprawki z paczki showroom / listopad 2026

Gałąź `poprawki/showroom-pdf` zawiera zmiany z 48-stronicowej notatki oraz materiały z paczki. Nie zmienia publikowanej gałęzi `main`.

## Wprowadzone zmiany

- Strona główna: nowa kolejność sekcji, podtytuł hero, cytaty klientów, nazwy kategorii, showroom, widoczne opisy usług, zdjęcie procesu, FAQ przed kontaktem, adres i mapa.
- Nawigacja: przycięte logo, większe napisy, przycisk „Umów spotkanie”, pełnoekranowe menu mobilne po przewinięciu, kontakt w menu, obsługa klawiatury.
- O nas i oferta: tekst zespołu, biblioteka próbek, zakres i cena konsultacji, poprawki wizualizacji, czas i wycena, zdjęcia 10 i 11.
- Projekty: 39 zdjęć realizacji, nowa kolejność i nazwy kategorii, 12 zdjęć na start oraz „Pokaż więcej”, zdjęcie zespołu w sekcji Podejście. Powiększenie pozwala przeglądać całą aktywną kategorię.
- Blog: usunięte trzy stare teksty; osiem pełnych artykułów autorek z PDF-ów, ilustracje, zdjęcia kart, autorki, data z materiałów (16 listopada 2026), dane strukturalne i mapa strony.
- Formularze: FormSubmit AJAX, walidacja, blokada ponownego wysłania w trakcie żądania, komunikaty sukcesu i błędu, zachowanie danych przy błędzie, pole przeciw spamowi, wynajem w typie inwestycji.
- YouTube ukryty. Link do polityki w stopkach i formularzach. Zgodnie z późniejszą korektą mapa Google jest widoczna od razu, jako osadzona ramka w obu sekcjach kontaktu.

## Do uzupełnienia przed publikacją na main

1. **FormSubmit:** właściciel `studio@artefekt.pl` musi aktywować formularz przez link z wiadomości FormSubmit po pierwszym zgłoszeniu. Następnie należy sprawdzić odbiór testowego zgłoszenia z docelowej domeny. Sam komunikat przyjęcia przez API nie potwierdza doręczenia do skrzynki. Testy kodu nie wysyłają e-maili do właścicielek.
2. **Polityka prywatności:** w paczce zapowiedziano osobną treść, której jeszcze nie dostarczono. Podstrona ma jawny stan „w przygotowaniu” i `noindex`; nie stanowi gotowej polityki. Należy ją zastąpić tekstem od właścicielek, uwzględniającym wybraną usługę formularzy.
3. **Dane firmy:** pełna nazwa rejestrowa i NIP czekają na materiały od właścicielek. W stopce są znane dane studia oraz komentarz oznaczający miejsce uzupełnienia.

## Utrzymanie i podgląd

- FAQ edytuj w `content/faq.json`, następnie uruchom `python scripts/sync-faq.py`. Obie strony mają również statyczną wersję FAQ, widoczną bez JavaScriptu.
- Karty bloga są statyczne w `artykuly.html`. Metadane źródłowe: `blog-data.js`; przy dodawaniu wpisu aktualizuj kartę, dane JSON-LD i sitemapę.
- Galerie: `projects-data.js`; pierwsza kategoria zawiera 22 realizacje, pozostałe to wizualizacje.
- Podgląd lokalny: `python -m http.server 8765`, następnie `http://127.0.0.1:8765/`.
- Publikacja GitHub Pages nadal działa wyłącznie dla `main`. Push na `main` uruchamia testy, budowanie `dist/` i publikację.

## Weryfikacja

- Siedem testów obsługi formularza: `node --test tests/contact.test.cjs`. Obejmują poprawne przyjęcie, odrzucenie, błąd HTTP, brak sieci, nieprawidłową odpowiedź, blokadę podwójnego żądania i walidację/pole przeciw spamowi. Usługa pocztowa jest w testach zastąpiona atrapą.
- Kontrola składni wszystkich plików JavaScript i `git diff --check`.
- Kontrola wszystkich lokalnych odnośników, obrazów i skryptów, unikalności identyfikatorów HTML, danych strukturalnych, ośmiu nowych wpisów, kolejności kategorii i zgodności FAQ z plikiem źródłowym.
- Podgląd w przeglądarce przy szerokości 1440, 390 i 320 px: menu po przewinięciu, widoczność początku artykułu, brak poziomego przepełnienia głównych podstron, filtrowanie i dokładanie zdjęć (12 → 24), powiększenie (24/39 → 25/39), ponowne filtrowanie.
- Pierwotnie sprawdzono mechanizm zgody na mapy; późniejsza korekta zastępuje go bezpośrednio widoczną mapą Google.

## Późniejsze korekty użytkownika

- Tytuł Martyny: mgr inż. architekt.
- Usunięte trzy zdjęcia pod opisem showroomu na stronie O nas.
- Mapa Google widoczna od razu w obu sekcjach kontaktu, bez przycisku ładowania.

## Korekty z 30 listopada 2026

- Środkowy slajd: łazienka z wanną i zielonym akcentem (`bath-091`). Pozostałe dwa slajdy bez zmian.
- Sypialnia w wyróżnionych projektach: `bed-026`; dotychczasowe ujęcie nadal dostępne na końcu kategorii.
- Realizacje: 19 różnych ujęć oraz tylko trzy zdjęcia apartamentu (kuchnia 01, sypialnia 10, łazienka 14); portrety 18–20 usunięte z galerii. Zdjęcie 20 wykorzystane w sekcji Podejście jako znalezione w paczce wspólne ujęcie z balkonu.
- Wszystkie: zdjęcia przeplatane pomiędzy kategoriami; Realizacje także wymieszane.
- Konsultacje: wspólne zdjęcie w showroomie (`about-003`), nowa nazwa, opis i lista. Pozostałe opisy i listy oferty według najnowszych uwag.
- Partnerzy showroomu: imiona i nazwy firm, bez nazwisk.
- Śródtytuły artykułów zmniejszone do 20–23 px; główne tytuły bez zmian.
- Rozbudowa formularza wstrzymana. Obecna obsługa pozostaje do otrzymania docelowego URL przekierowania.


## Przygotowanie do publikacji — 30 listopada 2026

- Zachowano wygląd i układ, w tym zatwierdzony kadr konsultacji. Sprawdzono 15 podstron przy 320, 390 i 1440 px; bez poziomego przewijania. To emulacja rozmiaru ekranu w przeglądarce, nie test fizycznego iPhone/Androida.
- Galerie mają responsywne miniatury 400/800 px; pełne zdjęcia pozostają w powiększeniu. Warianty 800 px zajmują łącznie ok. 56% mniej niż oryginały. Statyczne obrazy mają rozmiary, `decoding` oraz warianty odpowiednie do ekranu.
- Montserrat z polskimi znakami jest hostowany lokalnie; licencja w `media/fonts/OFL.txt`. Logo zachowuje przezroczystość PNG i przełączanie jasnego/ciemnego wariantu.
- Poprawiono kolejność fokusu menu, nieaktywność tła przy modalach, odnośnik pomijania nawigacji, opisy bieżącej strony i czytelność pól formularza na telefonie.
- Blog i galeria mają statyczne treści; portfolio bez JS udostępnia komplet 199 zdjęć. Usunięto nieużywany kod starego bloga, ukrytego popupu i zbędne style.
- Unikalne tytuły/opisy, canonical, Open Graph, Twitter, JSON-LD firmy, usług, FAQ i artykułów, sitemap.xml, robots.txt, llms.txt oraz strona 404. Kanoniczny adres docelowy pozostaje `https://artefekt.pl` — GitHub Pages jest podglądem.
- OAI-SearchBot dopuszczony w robots.txt. llms.txt to pomocniczy opis; żadne z tych ustawień nie gwarantuje obecności ani pozycji w odpowiedziach AI.
- Publikacja obejmuje tylko `dist/`, bez notatek, testów i źródeł redakcyjnych. Build odświeża wersje CSS/JS według zawartości, co zapobiega widzeniu starego kodu po aktualizacji.

### Lokalna kontrola i publikacja

1. `node --test tests/contact.test.cjs` oraz `node --check` dla skryptów.
2. `python scripts/build-site.py`
3. `python scripts/check-site.py --directory dist`
4. `python -m http.server 8765 --directory dist` — podgląd gotowej paczki.
5. Push na `main` uruchamia te same kontrole i GitHub Pages.

### Do potwierdzenia przy uruchomieniu docelowej domeny

- Dostęp do hostingu/domeny i publikacja zawartości `dist/` na `artefekt.pl`; potem zgłoszenie sitemap.xml w Search Console i Bing Webmaster Tools. Nie zmieniano DNS ani aktualnego hostingu.
- Odbiór i aktywacja FormSubmit przez właściciela `studio@artefekt.pl`. Siedem testów sprawdza zachowanie formularza z atrapą API; nie potwierdzają dostarczenia realnego e-maila. Nie wysyłano testowych wiadomości do klientek.
- Podany przez klientki NIP Alicji `889 228 95 50` ma niezgodną sumę kontrolną. W polityce pozostawiono dokładnie przekazane dane; nie dopisywano ich do schema ani innych sekcji. Potrzebne potwierdzenie poprawnego numeru.
- Docelowy link zastępujący formularz nadal nie został dostarczony; bieżący formularz zachowano zgodnie z ustaleniami.

## Publikacja na artefekt.pl — 11 grudnia 2026

- Nowa witryna opublikowana na istniejącym hostingu Netart. Domena wskazuje teraz `/websites/artefekt-2026-12-11`; poprzedni katalog `/websites/wp_1` oraz baza WordPressa pozostały nienaruszone. Powrót: w CloudHosting Panel → Domeny → artefekt.pl zmienić wyłącznie katalog docelowy na `/websites/wp_1`.
- Kopia plików starej witryny: `outputs/backup-2026-12-11/artefekt-stara-strona-pliki.zip` poza repozytorium. 13 053 pliki, archiwum 129 433 625 B, SHA-256 `4dbbe52e2e8687cf1660b8eb9332db48693db2f655eea683d38de20d2f42f92b`. Zgodność SHA i CRC wszystkich wpisów sprawdzona. To archiwum plików, bez osobnego eksportu bazy danych; baza pozostaje na serwerze bez zmian.
- Kopia utworzona jednorazowym skryptem o stałych ścieżkach; skrypt usunął się po wykonaniu, potwierdzono HTTP 404. Archiwum serwerowe jest poza katalogiem udostępnianym przez WWW.
- Dodano `.htaccess`: HTTPS, domena bez www, własne 404 i przekierowania dawnych adresów WordPressa do właściwych nowych podstron. Build dołącza ten plik do paczki hostingowej; GitHub Pages go nie interpretuje.
- Polityka wskazuje Netart jako hosting domeny, a GitHub Pages jako osobny podgląd.
- Sprawdzono zgodność 764 publicznych plików przez HTTPS na docelowej domenie (SHA-256, z normalizacją końców linii tekstu), bez braków i różnic. Potwierdzono przekierowania HTTP/www/starych podstron oraz kod 404. Na szerokości 390 px działa otwieranie i zamykanie menu, brak poziomego przepełnienia i błędnych załadowanych obrazów.
- Ustawienia poczty i DNS pozostały bez zmian. Dostarczenie wiadomości FormSubmit nadal wymaga rzeczywistego testu i ewentualnej aktywacji przez właścicielki; nie wysyłano testowych wiadomości bez akceptacji użytkownika.
