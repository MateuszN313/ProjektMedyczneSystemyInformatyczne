# Diagramy – system rezerwacji wizyt w klinikach

Zawartość folderu:

```
diagramy/
├── README.md                      (ten plik)
├── przypadki-uzycia/
│   ├── png-uml-klasyczne/         diagramy PNG: ludziki, białe elipsy (do sprawozdania)
│   ├── png-kolorowe/              diagramy PNG: wersja kolorowa
│   └── plantuml/                  źródła .puml (do własnego eksportu)
├── sekwencje-png/                 35 diagramów sekwencji jako PNG
├── sekwencje/                     35 plików .md, po jednym diagramie na przypadek (Mermaid)
├── sekwencje-plantuml/            8 diagramów sekwencji w PlantUML (wersja alternatywna)
└── linki-plantuml.md              linki, które renderują diagramy PlantUML na serwerze
```

## Jak to oglądać

- **Sekwencje (`sekwencje/*.md`)**: po wrzuceniu do repozytorium GitHub wyświetla je automatycznie (Mermaid), bez eksportu.
- **Przypadki użycia**: pliki PNG otwierają się normalnie. Źródła `.puml` można wyeksportować ponownie na plantuml.com lub w VS Code (rozszerzenie PlantUML).

## Diagramy przypadków użycia

| Diagram | Klasyczny UML (PNG) | Kolorowy (PNG) | Źródło |
|---|---|---|---|
| Przegląd ogólny | [PNG](przypadki-uzycia/png-uml-klasyczne/00-przeglad.png) | [PNG](przypadki-uzycia/png-kolorowe/00-przeglad.png) | [.puml](przypadki-uzycia/plantuml/00-przeglad.puml) |
| Admin główny | [PNG](przypadki-uzycia/png-uml-klasyczne/01-admin-glowny.png) | [PNG](przypadki-uzycia/png-kolorowe/01-admin-glowny.png) | [.puml](przypadki-uzycia/plantuml/01-admin-glowny.puml) |
| Admin kliniki | [PNG](przypadki-uzycia/png-uml-klasyczne/02-admin-kliniki.png) | [PNG](przypadki-uzycia/png-kolorowe/02-admin-kliniki.png) | [.puml](przypadki-uzycia/plantuml/02-admin-kliniki.puml) |
| Lekarz | [PNG](przypadki-uzycia/png-uml-klasyczne/03-lekarz.png) | [PNG](przypadki-uzycia/png-kolorowe/03-lekarz.png) | [.puml](przypadki-uzycia/plantuml/03-lekarz.puml) |
| Pacjent | [PNG](przypadki-uzycia/png-uml-klasyczne/04-pacjent.png) | [PNG](przypadki-uzycia/png-kolorowe/04-pacjent.png) | [.puml](przypadki-uzycia/plantuml/04-pacjent.puml) |

## Diagramy sekwencji (po jednym na przypadek użycia)

Wszystkie w jednym pliku: [sekwencje/_wszystkie-w-jednym-pliku.md](sekwencje/_wszystkie-w-jednym-pliku.md)


### Admin główny

- [AG-01 Dodanie / usunięcie kliniki](sekwencje/AG-01_dodanie-usuniecie-kliniki.md)
- [AG-02 Tworzenie admina kliniki](sekwencje/AG-02_tworzenie-admina-kliniki.md)
- [AG-03 Podgląd statystyk](sekwencje/AG-03_podglad-statystyk.md)

### Admin kliniki

- [AK-01 Dodanie / usunięcie lekarza](sekwencje/AK-01_dodanie-usuniecie-lekarza.md)
- [AK-02 Zmiana wyglądu i danych strony kliniki](sekwencje/AK-02_zmiana-wygladu-i-danych-strony-kliniki.md)
- [AK-03 Rozwiązywanie problemów kont pacjentów i lekarzy](sekwencje/AK-03_rozwiazywanie-problemow-kont-pacjentow-i-lekarzy.md)
- [AK-04 Odwołanie wizyt lekarza](sekwencje/AK-04_odwolanie-wizyt-lekarza.md)
- [AK-05 Zarządzanie specjalizacjami i usługami](sekwencje/AK-05_zarzadzanie-specjalizacjami-i-uslugami.md)
- [AK-06 Edycja grafików lekarzy](sekwencje/AK-06_edycja-grafikow-lekarzy.md)
- [AK-07 Tworzenie formularza przed wizytą](sekwencje/AK-07_tworzenie-formularza-przed-wizyta.md)
- [AK-08 Moderacja opinii](sekwencje/AK-08_moderacja-opinii.md)

### Lekarz

- [LK-01 Sprawdzenie swoich wizyt](sekwencje/LK-01_sprawdzenie-swoich-wizyt.md)
- [LK-02 Wystawienie recepty](sekwencje/LK-02_wystawienie-recepty.md)
- [LK-03 Wypełnienie karty pacjenta](sekwencje/LK-03_wypelnienie-karty-pacjenta.md)
- [LK-04 Sprawdzenie historii i karty pacjenta](sekwencje/LK-04_sprawdzenie-historii-i-karty-pacjenta.md)
- [LK-05 Ustalenie godzin pracy i nieobecności](sekwencje/LK-05_ustalenie-godzin-pracy-i-nieobecnosci.md)
- [LK-06 Podgląd formularza pacjenta](sekwencje/LK-06_podglad-formularza-pacjenta.md)
- [LK-07 Oznaczenie odbycia się wizyty](sekwencje/LK-07_oznaczenie-odbycia-sie-wizyty.md)
- [LK-08 Zalecenia i notatka po wizycie](sekwencje/LK-08_zalecenia-i-notatka-po-wizycie.md)
- [LK-09 Wystawienie skierowania](sekwencje/LK-09_wystawienie-skierowania.md)
- [LK-10 Edycja własnego profilu](sekwencje/LK-10_edycja-wlasnego-profilu.md)
- [LK-11 Zgłoszenie opinii o sobie](sekwencje/LK-11_zgloszenie-opinii-o-sobie.md)

### Pacjent

- [PC-01 Rejestracja / logowanie](sekwencje/PC-01_rejestracja-logowanie.md)
- [PC-02 Umówienie wizyty](sekwencje/PC-02_umowienie-wizyty.md)
- [PC-03 Dodanie opinii o lekarzu](sekwencje/PC-03_dodanie-opinii-o-lekarzu.md)
- [PC-04 Przeglądanie lekarzy i ich opinii](sekwencje/PC-04_przegladanie-lekarzy-i-ich-opinii.md)
- [PC-05 Korzystanie z asystenta AI](sekwencje/PC-05_korzystanie-z-asystenta-ai.md)
- [PC-06 Obejrzenie tutorialu (przewodnik po stronie)](sekwencje/PC-06_obejrzenie-tutorialu-przewodnik-po-stronie.md)
- [PC-07 Odwołanie / przełożenie wizyty](sekwencje/PC-07_odwolanie-przelozenie-wizyty.md)
- [PC-08 Sprawdzenie wolnych terminów](sekwencje/PC-08_sprawdzenie-wolnych-terminow.md)
- [PC-09 Wypełnienie formularza przed wizytą](sekwencje/PC-09_wypelnienie-formularza-przed-wizyta.md)
- [PC-10 Historia wizyt](sekwencje/PC-10_historia-wizyt.md)
- [PC-11 Zarządzanie kontem](sekwencje/PC-11_zarzadzanie-kontem.md)
- [PC-12 Zapis na listę oczekujących i obsługa zwolnionego terminu](sekwencje/PC-12_zapis-na-liste-oczekujacych-i-obsluga-zwolnionego-terminu.md)
- [PC-13 Dobór specjalisty na podstawie objawów](sekwencje/PC-13_dobor-specjalisty-na-podstawie-objawow.md)

## Uwagi

- Nazwy endpointów REST w diagramach są robocze, ujednolicimy je w specyfikacji OpenAPI.
- Numery w nawiasach (np. „5a”) odpowiadają krokom wyjątków z dokumentu przypadków użycia.
- Przypadek **LK-11** (zgłoszenie opinii przez lekarza) ma diagram, ale nie jest jeszcze w dokumencie przypadków użycia.


## Diagramy sekwencji jako PNG

Wersje graficzne (PNG) wszystkich 35 diagramów sekwencji, widoczne bezpośrednio na GitHubie.

| Diagram | Obraz | Źródło |
|---|---|---|
| AG-01 Dodanie / usunięcie kliniki | [PNG](sekwencje-png/AG-01_dodanie-usuniecie-kliniki.png) | [Mermaid](sekwencje/AG-01_dodanie-usuniecie-kliniki.md) |
| AG-02 Tworzenie admina kliniki | [PNG](sekwencje-png/AG-02_tworzenie-admina-kliniki.png) | [Mermaid](sekwencje/AG-02_tworzenie-admina-kliniki.md) |
| AG-03 Podgląd statystyk | [PNG](sekwencje-png/AG-03_podglad-statystyk.png) | [Mermaid](sekwencje/AG-03_podglad-statystyk.md) |
| AK-01 Dodanie / usunięcie lekarza | [PNG](sekwencje-png/AK-01_dodanie-usuniecie-lekarza.png) | [Mermaid](sekwencje/AK-01_dodanie-usuniecie-lekarza.md) |
| AK-02 Zmiana wyglądu i danych strony kliniki | [PNG](sekwencje-png/AK-02_zmiana-wygladu-i-danych-strony-kliniki.png) | [Mermaid](sekwencje/AK-02_zmiana-wygladu-i-danych-strony-kliniki.md) |
| AK-03 Rozwiązywanie problemów kont pacjentów i lekarzy | [PNG](sekwencje-png/AK-03_rozwiazywanie-problemow-kont-pacjentow-i-lekarzy.png) | [Mermaid](sekwencje/AK-03_rozwiazywanie-problemow-kont-pacjentow-i-lekarzy.md) |
| AK-04 Odwołanie wizyt lekarza | [PNG](sekwencje-png/AK-04_odwolanie-wizyt-lekarza.png) | [Mermaid](sekwencje/AK-04_odwolanie-wizyt-lekarza.md) |
| AK-05 Zarządzanie specjalizacjami i usługami | [PNG](sekwencje-png/AK-05_zarzadzanie-specjalizacjami-i-uslugami.png) | [Mermaid](sekwencje/AK-05_zarzadzanie-specjalizacjami-i-uslugami.md) |
| AK-06 Edycja grafików lekarzy | [PNG](sekwencje-png/AK-06_edycja-grafikow-lekarzy.png) | [Mermaid](sekwencje/AK-06_edycja-grafikow-lekarzy.md) |
| AK-07 Tworzenie formularza przed wizytą | [PNG](sekwencje-png/AK-07_tworzenie-formularza-przed-wizyta.png) | [Mermaid](sekwencje/AK-07_tworzenie-formularza-przed-wizyta.md) |
| AK-08 Moderacja opinii | [PNG](sekwencje-png/AK-08_moderacja-opinii.png) | [Mermaid](sekwencje/AK-08_moderacja-opinii.md) |
| LK-01 Sprawdzenie swoich wizyt | [PNG](sekwencje-png/LK-01_sprawdzenie-swoich-wizyt.png) | [Mermaid](sekwencje/LK-01_sprawdzenie-swoich-wizyt.md) |
| LK-02 Wystawienie recepty | [PNG](sekwencje-png/LK-02_wystawienie-recepty.png) | [Mermaid](sekwencje/LK-02_wystawienie-recepty.md) |
| LK-03 Wypełnienie karty pacjenta | [PNG](sekwencje-png/LK-03_wypelnienie-karty-pacjenta.png) | [Mermaid](sekwencje/LK-03_wypelnienie-karty-pacjenta.md) |
| LK-04 Sprawdzenie historii i karty pacjenta | [PNG](sekwencje-png/LK-04_sprawdzenie-historii-i-karty-pacjenta.png) | [Mermaid](sekwencje/LK-04_sprawdzenie-historii-i-karty-pacjenta.md) |
| LK-05 Ustalenie godzin pracy i nieobecności | [PNG](sekwencje-png/LK-05_ustalenie-godzin-pracy-i-nieobecnosci.png) | [Mermaid](sekwencje/LK-05_ustalenie-godzin-pracy-i-nieobecnosci.md) |
| LK-06 Podgląd formularza pacjenta | [PNG](sekwencje-png/LK-06_podglad-formularza-pacjenta.png) | [Mermaid](sekwencje/LK-06_podglad-formularza-pacjenta.md) |
| LK-07 Oznaczenie odbycia się wizyty | [PNG](sekwencje-png/LK-07_oznaczenie-odbycia-sie-wizyty.png) | [Mermaid](sekwencje/LK-07_oznaczenie-odbycia-sie-wizyty.md) |
| LK-08 Zalecenia i notatka po wizycie | [PNG](sekwencje-png/LK-08_zalecenia-i-notatka-po-wizycie.png) | [Mermaid](sekwencje/LK-08_zalecenia-i-notatka-po-wizycie.md) |
| LK-09 Wystawienie skierowania | [PNG](sekwencje-png/LK-09_wystawienie-skierowania.png) | [Mermaid](sekwencje/LK-09_wystawienie-skierowania.md) |
| LK-10 Edycja własnego profilu | [PNG](sekwencje-png/LK-10_edycja-wlasnego-profilu.png) | [Mermaid](sekwencje/LK-10_edycja-wlasnego-profilu.md) |
| LK-11 Zgłoszenie opinii o sobie | [PNG](sekwencje-png/LK-11_zgloszenie-opinii-o-sobie.png) | [Mermaid](sekwencje/LK-11_zgloszenie-opinii-o-sobie.md) |
| PC-01 Rejestracja / logowanie | [PNG](sekwencje-png/PC-01_rejestracja-logowanie.png) | [Mermaid](sekwencje/PC-01_rejestracja-logowanie.md) |
| PC-02 Umówienie wizyty | [PNG](sekwencje-png/PC-02_umowienie-wizyty.png) | [Mermaid](sekwencje/PC-02_umowienie-wizyty.md) |
| PC-03 Dodanie opinii o lekarzu | [PNG](sekwencje-png/PC-03_dodanie-opinii-o-lekarzu.png) | [Mermaid](sekwencje/PC-03_dodanie-opinii-o-lekarzu.md) |
| PC-04 Przeglądanie lekarzy i ich opinii | [PNG](sekwencje-png/PC-04_przegladanie-lekarzy-i-ich-opinii.png) | [Mermaid](sekwencje/PC-04_przegladanie-lekarzy-i-ich-opinii.md) |
| PC-05 Korzystanie z asystenta AI | [PNG](sekwencje-png/PC-05_korzystanie-z-asystenta-ai.png) | [Mermaid](sekwencje/PC-05_korzystanie-z-asystenta-ai.md) |
| PC-06 Obejrzenie tutorialu (przewodnik po stronie) | [PNG](sekwencje-png/PC-06_obejrzenie-tutorialu-przewodnik-po-stronie.png) | [Mermaid](sekwencje/PC-06_obejrzenie-tutorialu-przewodnik-po-stronie.md) |
| PC-07 Odwołanie / przełożenie wizyty | [PNG](sekwencje-png/PC-07_odwolanie-przelozenie-wizyty.png) | [Mermaid](sekwencje/PC-07_odwolanie-przelozenie-wizyty.md) |
| PC-08 Sprawdzenie wolnych terminów | [PNG](sekwencje-png/PC-08_sprawdzenie-wolnych-terminow.png) | [Mermaid](sekwencje/PC-08_sprawdzenie-wolnych-terminow.md) |
| PC-09 Wypełnienie formularza przed wizytą | [PNG](sekwencje-png/PC-09_wypelnienie-formularza-przed-wizyta.png) | [Mermaid](sekwencje/PC-09_wypelnienie-formularza-przed-wizyta.md) |
| PC-10 Historia wizyt | [PNG](sekwencje-png/PC-10_historia-wizyt.png) | [Mermaid](sekwencje/PC-10_historia-wizyt.md) |
| PC-11 Zarządzanie kontem | [PNG](sekwencje-png/PC-11_zarzadzanie-kontem.png) | [Mermaid](sekwencje/PC-11_zarzadzanie-kontem.md) |
| PC-12 Zapis na listę oczekujących i obsługa zwolnionego terminu | [PNG](sekwencje-png/PC-12_zapis-na-liste-oczekujacych-i-obsluga-zwolnionego-terminu.png) | [Mermaid](sekwencje/PC-12_zapis-na-liste-oczekujacych-i-obsluga-zwolnionego-terminu.md) |
| PC-13 Dobór specjalisty na podstawie objawów | [PNG](sekwencje-png/PC-13_dobor-specjalisty-na-podstawie-objawow.png) | [Mermaid](sekwencje/PC-13_dobor-specjalisty-na-podstawie-objawow.md) |
