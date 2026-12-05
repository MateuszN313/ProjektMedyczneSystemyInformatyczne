# Wszystkie diagramy sekwencji w jednym pliku

Ten sam zestaw co w osobnych plikach z tego folderu, zebrany razem (35 diagramów, po jednym na przypadek użycia).


# Admin główny

## AG-01 Dodanie / usunięcie kliniki

**Opis przypadku:** Admin główny rejestruje nową klinikę w systemie albo usuwa istniejącą wraz z jej danymi.

```mermaid
sequenceDiagram
    autonumber
    actor AG as Admin główny
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant M as System e-mail

    Note over AG,M: AG-01 Dodanie kliniki
    AG->>FE: "Dodaj klinikę", wypełnia formularz
    FE->>BE: POST /clinics (nazwa, NIP, adres, e-mail, telefon, plan)
    BE->>DB: sprawdź unikalność NIP i e-mail

    alt dane poprawne i unikalne
        BE->>DB: utwórz klinikę (status aktywna) i domyślną konfigurację
        BE-->>FE: 201 Created
        FE-->>AG: klinika dodana
    else błędne dane lub NIP istnieje (4a, 4b)
        BE-->>FE: 400 lub 409
        FE-->>AG: wskazane błędne pola
    end

    Note over AG,M: Usunięcie kliniki (alternatywa AG-01)
    AG->>FE: "Usuń klinikę"
    FE->>BE: GET /clinics/{id}/impact
    BE-->>FE: liczba lekarzy, wizyt, kart pacjentów
    FE-->>AG: ostrzeżenie i prośba o potwierdzenie
    AG->>FE: potwierdza
    FE->>BE: DELETE /clinics/{id}
    BE->>DB: archiwizuj dane i usuń klinikę
    BE->>M: powiadomienie admina kliniki
```

## AG-02 Tworzenie admina kliniki

**Opis przypadku:** Admin główny zakłada konto administratora przypisanego do konkretnej kliniki.

```mermaid
sequenceDiagram
    autonumber
    actor AG as Admin główny
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant M as System e-mail

    Note over AG,M: AG-02 Tworzenie admina kliniki
    AG->>FE: wybiera klinikę, "Dodaj administratora"
    FE->>BE: POST /clinics/{id}/admins (imię, nazwisko, e-mail, telefon)
    BE->>DB: sprawdź unikalność e-mail

    alt e-mail wolny
        BE->>DB: utwórz konto (rola admin kliniki) i token ustawienia hasła
        BE->>M: link do ustawienia hasła
        alt wysyłka udana
            M-->>BE: OK
            BE-->>FE: 201 Created
        else błąd wysyłki (6b)
            M-->>BE: błąd
            BE-->>FE: 201 z opcją ponownej wysyłki
        end
        FE-->>AG: konto utworzone
    else e-mail zajęty (5a)
        BE-->>FE: 409 Conflict
        FE-->>AG: komunikat
    end
```

## AG-03 Podgląd statystyk

**Opis przypadku:** Admin główny przegląda statystyki platformy i poszczególnych klinik.

```mermaid
sequenceDiagram
    autonumber
    actor AG as Admin główny
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    AG->>FE: otwiera zakładkę "Statystyki"
    FE->>BE: GET /stats/summary
    BE->>DB: agregaty (kliniki, lekarze, pacjenci, wizyty, przychody)
    DB-->>BE: dane zbiorcze
    BE-->>FE: statystyki
    FE-->>AG: dane zbiorcze, wykresy

    AG->>FE: wybiera okres i opcjonalnie klinikę
    FE->>BE: GET /stats?from=...&to=...&clinicId=...
    BE->>DB: agregaty dla filtrów

    alt brak danych w okresie (4b)
        BE-->>FE: pusty wynik
        FE-->>AG: komunikat "Brak danych"
    else są dane
        BE-->>FE: statystyki
        FE-->>AG: odświeżone wykresy i tabele
    end

    opt eksport raportu (4a)
        AG->>FE: "Eksportuj" (CSV lub PDF)
        FE->>BE: GET /stats/export?format=...
        BE-->>FE: plik raportu
        FE-->>AG: pobranie pliku
    end
```


# Admin kliniki

## AK-01 Dodanie / usunięcie lekarza

**Opis przypadku:** Admin kliniki zakłada konto lekarza w swojej placówce albo je usuwa.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant M as System e-mail
    participant N as Moduł powiadomień
    actor P as Pacjent

    Note over AK,P: Dodanie lekarza
    AK->>FE: "Lekarze", "Dodaj lekarza", wypełnia formularz
    FE->>BE: POST /doctors (imię, nazwisko, e-mail służbowy, PWZ, specjalizacje, usługi)
    BE->>DB: sprawdź unikalność e-mail i PWZ oraz limit lekarzy w planie

    alt e-mail lub PWZ istnieje (4a)
        BE-->>FE: 409 Conflict
        FE-->>AK: komunikat
    else limit lekarzy w planie osiągnięty (4b)
        BE-->>FE: 403 z informacją o zmianie planu
        FE-->>AK: komunikat
    else dane poprawne
        BE->>DB: utwórz konto (rola lekarz) i token aktywacyjny
        BE->>M: link aktywacyjny do lekarza
        BE-->>FE: 201 Created
        FE-->>AK: lekarz dodany
    end

    Note over AK,P: Usunięcie lekarza (1a, 1b)
    AK->>FE: wybiera lekarza, "Usuń"
    FE->>BE: GET /doctors/{id}/impact
    BE->>DB: liczba przyszłych wizyt
    BE-->>FE: liczba wizyt
    FE-->>AK: ostrzeżenie i prośba o potwierdzenie
    AK->>FE: potwierdza
    FE->>BE: DELETE /doctors/{id}
    BE->>DB: dezaktywuj konto, odwołaj przyszłe wizyty (jak w AK-04)
    BE->>N: powiadomienia
    N->>P: informacja o odwołanej wizycie i propozycja terminu
    BE-->>FE: 200 OK
    FE-->>AK: lekarz usunięty
```

## AK-02 Zmiana wyglądu i danych strony kliniki

**Opis przypadku:** Admin kliniki zmienia logo, tytuł, dane kliniki i informacje kontaktowe widoczne dla pacjentów.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    AK->>FE: otwiera "Ustawienia strony"
    FE->>BE: GET /clinic/settings
    BE->>DB: pobierz ustawienia
    DB-->>BE: logo, tytuł, kolory, opis, dane kontaktowe, godziny otwarcia
    BE-->>FE: ustawienia
    FE-->>AK: formularz z bieżącymi wartościami

    AK->>FE: zmienia dane i wgrywa nowe logo

    opt podgląd przed zapisem (4a)
        FE-->>AK: podgląd strony z wprowadzonymi zmianami
    end

    AK->>FE: "Zapisz"
    FE->>BE: PUT /clinic/settings (dane, logo)
    BE->>BE: walidacja formatu e-mail, telefonu, pliku logo

    alt plik logo ma zły format lub rozmiar (5a)
        BE-->>FE: 415 lub 413
        FE-->>AK: odrzucenie pliku
    else niepoprawny e-mail lub telefon (5b)
        BE-->>FE: 400 ze wskazanym polem
        FE-->>AK: komunikat przy polu
    else dane poprawne
        BE->>DB: zapisz ustawienia i opublikuj zmiany
        BE-->>FE: 200 OK
        FE-->>AK: zmiany opublikowane
    end

    opt przywrócenie ustawień domyślnych (4b)
        AK->>FE: "Przywróć domyślne"
        FE->>BE: POST /clinic/settings/reset
        BE->>DB: ustaw wartości domyślne
        BE-->>FE: 200 OK
    end
```

## AK-03 Rozwiązywanie problemów kont pacjentów i lekarzy

**Opis przypadku:** Admin kliniki obsługuje zgłoszenia dotyczące kont, np. blokadę, reset hasła, błędne dane.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant M as System e-mail
    actor U as Pacjent lub lekarz

    AK->>FE: otwiera listę zgłoszeń
    FE->>BE: GET /tickets
    BE-->>FE: zgłoszenia
    AK->>FE: wybiera zgłoszenie, wyszukuje konto
    FE->>BE: GET /users?query=... (tylko konta tej kliniki)
    BE->>DB: wyszukaj konto w klinice

    alt konto nie istnieje lub należy do innej kliniki (2a)
        BE-->>FE: pusty wynik
        FE-->>AK: brak danych konta
    else konto znalezione
        BE-->>FE: dane i status konta
        FE-->>AK: widok konta

        alt reset hasła
            AK->>FE: "Wyślij reset hasła"
            FE->>BE: POST /users/{id}/reset-password
            BE->>M: link resetujący do użytkownika
        else odblokowanie konta
            AK->>FE: "Odblokuj"
            FE->>BE: POST /users/{id}/unlock
            BE->>DB: zdejmij blokadę
        else poprawa danych
            AK->>FE: edytuje dane
            FE->>BE: PUT /users/{id}
            BE->>DB: zapisz zmiany
        else problem wymaga admina głównego (4a)
            AK->>FE: "Przekaż dalej"
            FE->>BE: POST /tickets/{id}/escalate
            BE->>DB: status "przekazane"
        end

        BE->>M: powiadomienie użytkownika o zmianie
        BE-->>FE: 200 OK
        AK->>FE: zamyka zgłoszenie
        FE->>BE: PATCH /tickets/{id} (status zamknięte)
        BE->>DB: zapisz status
    end

    Note over AK,U: Brak zgłoszenia (1a): admin wyszukuje konto ręcznie po prośbie telefonicznej, dalej jak wyżej.
```

## AK-04 Odwołanie wizyt lekarza

**Opis przypadku:** Admin kliniki odwołuje wizyty lekarza w danym okresie i powiadamia pacjentów.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor P as Pacjent

    AK->>FE: wybiera lekarza, "Nieobecność", zakres dat i powód
    FE->>BE: GET /doctors/{id}/appointments?from=...&to=...
    BE->>DB: wizyty w okresie
    DB-->>BE: lista wizyt
    BE-->>FE: lista wizyt
    FE-->>AK: wizyty do odwołania

    alt brak wizyt w okresie (3a)
        AK->>FE: zatwierdza blokadę terminów
        FE->>BE: POST /doctors/{id}/absences
        BE->>DB: zapisz nieobecność i zablokuj terminy
    else są wizyty
        AK->>FE: zatwierdza odwołanie
        FE->>BE: POST /doctors/{id}/absences (cancelAppointments = true)
        BE->>DB: transakcja: nieobecność, wizyty "odwołana", blokada terminów
        loop dla każdego pacjenta
            BE->>N: powiadomienie z propozycją nowego terminu
            N->>P: e-mail lub SMS
            opt błąd wysyłki (6a)
                N-->>BE: błąd
                BE->>DB: oznacz pacjenta "do kontaktu telefonicznego"
            end
        end
    end

    BE-->>FE: 200 OK z podsumowaniem
    FE-->>AK: liczba odwołanych wizyt i pacjentów do telefonu

    Note over BE: Wariant 4a: przeniesienie wybranych wizyt do innego lekarza tej samej specjalizacji. Zwolnione terminy są zablokowane, więc nie uruchamiają PC-12.
```

## AK-05 Zarządzanie specjalizacjami i usługami

**Opis przypadku:** Admin kliniki dodaje, edytuje i usuwa specjalizacje oraz usługi (nazwa, cena, czas trwania).

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    AK->>FE: otwiera "Usługi i specjalizacje"
    FE->>BE: GET /services
    BE-->>FE: lista usług i cennik
    FE-->>AK: lista

    Note over AK,DB: Dodanie usługi
    AK->>FE: "Dodaj usługę" (nazwa, specjalizacja, cena, czas trwania, opis)
    FE->>BE: POST /services
    BE->>DB: sprawdź unikalność nazwy

    alt usługa o tej nazwie istnieje (5a)
        BE-->>FE: 409 Conflict
        FE-->>AK: komunikat
    else nazwa wolna
        BE->>DB: zapisz usługę i dodaj do cennika
        BE-->>FE: 201 Created
        FE-->>AK: usługa dodana
    end

    Note over AK,DB: Edycja (2a)
    AK->>FE: zmienia cenę usługi
    FE->>BE: PUT /services/{id}
    BE->>DB: zapisz nową cenę (dotyczy tylko nowych rezerwacji)
    BE-->>FE: 200 OK

    Note over AK,DB: Usunięcie (2b, 2c)
    AK->>FE: "Usuń" usługę lub specjalizację
    FE->>BE: DELETE /services/{id}
    BE->>DB: sprawdź przyszłe rezerwacje

    alt są przyszłe rezerwacje (2c)
        BE->>DB: ukryj usługę dla nowych rezerwacji
        BE-->>FE: 409 z informacją o ukryciu
        FE-->>AK: usługa ukryta, nie usunięta
    else brak rezerwacji
        BE->>DB: usuń usługę
        BE-->>FE: 204 No Content
        FE-->>AK: usługa usunięta
    end
```

## AK-06 Edycja grafików lekarzy

**Opis przypadku:** Admin kliniki ustala i zmienia dni oraz godziny przyjęć lekarzy.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor L as Lekarz

    AK->>FE: wybiera lekarza, otwiera grafik
    FE->>BE: GET /doctors/{id}/schedule
    BE->>DB: godziny pracy i wizyty
    BE-->>FE: kalendarz
    FE-->>AK: godziny pracy i wizyty

    AK->>FE: dodaje lub zmienia bloki godzin (np. pon. 8:00 do 14:00, cyklicznie)

    opt kopiowanie grafiku (3a)
        AK->>FE: "Kopiuj z poprzedniego tygodnia lub miesiąca"
    end

    AK->>FE: "Zapisz"
    FE->>BE: PUT /doctors/{id}/schedule
    BE->>BE: sprawdź nakładanie bloków
    BE->>DB: sprawdź kolizje z umówionymi wizytami

    alt bloki godzin nakładają się (5b)
        BE-->>FE: 400
        FE-->>AK: zapis odrzucony
    else kolizje z wizytami (5a)
        BE-->>FE: 409 z listą kolizji
        FE-->>AK: lista kolizji, wymagane przeniesienie lub odwołanie wizyt
    else brak problemów
        BE->>DB: zapisz grafik i przelicz wolne terminy
        BE->>N: powiadomienie o zmianie grafiku
        N->>L: e-mail służbowy i powiadomienie w aplikacji
        BE-->>FE: 200 OK
        FE-->>AK: grafik zapisany
    end
```

## AK-07 Tworzenie formularza przed wizytą

**Opis przypadku:** Admin kliniki tworzy formularz, który pacjent wypełnia przed wizytą (np. wywiad, alergie, przyjmowane leki).

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    AK->>FE: "Formularze", "Nowy formularz"

    opt edycja lub kopia istniejącego (1a)
        FE->>BE: GET /forms/{id}
        BE-->>FE: definicja formularza
    end

    AK->>FE: podaje nazwę i dodaje pola (tekst, wybór, tak/nie, data), oznacza wymagane
    AK->>FE: przypisuje formularz do usług lub specjalizacji

    alt zapis jako szkic (4a)
        FE->>BE: POST /forms (status szkic)
        BE->>DB: zapisz szkic
        BE-->>FE: 201 Created
    else publikacja
        FE->>BE: POST /forms (status opublikowany)
        BE->>BE: walidacja (nazwa i co najmniej jedno pole)

        alt brak nazwy lub pól (4b)
            BE-->>FE: 400
            FE-->>AK: zapis zablokowany
        else formularz poprawny
            BE->>DB: zapisz formularz i przypisania do usług
            BE-->>FE: 201 Created
            FE-->>AK: formularz opublikowany
        end
    end

    Note over BE,DB: Od tej chwili system dołącza formularz do nowych rezerwacji wybranych usług.
```

## AK-08 Moderacja opinii

**Opis przypadku:** Admin kliniki przegląda opinie o lekarzach i ukrywa te, które naruszają regulamin.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor P as Autor opinii
    actor L as Lekarz zgłaszający

    AK->>FE: otwiera zakładkę "Opinie"
    FE->>BE: GET /reviews?status=reported
    BE->>DB: zgłoszone opinie
    BE-->>FE: lista opinii
    FE-->>AK: zgłoszone opinie

    opt opinię zgłosił lekarz (3a)
        FE-->>AK: treść zgłoszenia lekarza (powód i opis)
    end

    AK->>FE: czyta opinię

    alt opinia usunięta w międzyczasie (3b)
        FE->>BE: PATCH /reviews/{id}/hide
        BE-->>FE: 404 Not Found
        FE-->>AK: odświeżona lista
    else ukrycie opinii
        AK->>FE: "Ukryj" i wybiera powód (wulgaryzmy, dane osobowe, nieprawda, spam)
        FE->>BE: PATCH /reviews/{id}/hide (reason)
        BE->>DB: ukryj opinię i zapisz decyzję
        BE->>N: powiadomienia
        N->>P: informacja o ukryciu z powodem
        opt zgłoszenie od lekarza
            N->>L: informacja o decyzji
        end
        BE-->>FE: 200 OK
        FE-->>AK: opinia ukryta
    else odrzucenie zgłoszenia lekarza
        AK->>FE: "Odrzuć zgłoszenie" z uzasadnieniem
        FE->>BE: PATCH /reviews/{id}/report (rejected)
        BE->>DB: zapisz decyzję
        BE->>N: powiadomienie lekarza z uzasadnieniem
        BE-->>FE: 200 OK
    end
```


# Lekarz

## LK-01 Sprawdzenie swoich wizyt

**Opis przypadku:** Lekarz przegląda listę i kalendarz swoich umówionych wizyt.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    L->>FE: otwiera "Moje wizyty"
    FE->>BE: GET /doctors/me/appointments?view=day
    BE->>DB: wizyty lekarza na dziś
    DB-->>BE: wizyty

    alt brak wizyt w okresie (2a)
        BE-->>FE: pusta lista
        FE-->>L: komunikat "Brak wizyt"
    else są wizyty
        BE-->>FE: wizyty (godzina, pacjent, usługa, status)
        FE-->>L: lista wizyt
    end

    L->>FE: zmienia widok (tydzień, miesiąc) lub filtruje po statusie
    FE->>BE: GET /doctors/me/appointments?view=...&status=...
    BE->>DB: wizyty dla filtrów
    BE-->>FE: wizyty
    FE-->>L: odświeżona lista

    L->>FE: wybiera wizytę
    FE->>BE: GET /appointments/{id}
    BE->>DB: szczegóły wizyty
    BE-->>FE: szczegóły
    FE-->>L: szczegóły wizyty

    opt przejście dalej (4a)
        L->>FE: "Karta pacjenta" (LK-04) lub "Formularz przed wizytą" (LK-06)
    end
```

## LK-02 Wystawienie recepty

**Opis przypadku:** Lekarz wystawia pacjentowi e-receptę w ramach wizyty.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant P1 as P1 e-recepta (w projekcie: mock)
    participant N as Moduł powiadomień
    actor P as Pacjent

    L->>FE: otwiera wizytę, "Wystaw receptę", podaje leki i dawkowanie
    FE->>BE: POST /appointments/{id}/prescriptions
    BE->>DB: pobierz dane pacjenta i sprawdź wymagane pola

    alt brak wymaganych danych, np. PESEL (3a)
        BE-->>FE: 422 z listą brakujących pól
        FE-->>L: komunikat
    else dane kompletne
        BE->>P1: wystaw e-receptę
        alt P1 dostępny
            P1-->>BE: kod recepty
            BE->>DB: zapisz receptę w karcie pacjenta (wystawiona)
            BE->>N: kod recepty
            N->>P: SMS lub e-mail z kodem
            BE-->>FE: 201 Created
            FE-->>L: recepta wystawiona
        else P1 niedostępny (4a)
            BE->>DB: zapisz receptę (oczekująca)
            BE-->>FE: 202 Accepted
            FE-->>L: zapisano, wysyłka później
            Note over BE,P1: zadanie cykliczne ponawia wysyłkę
            BE->>P1: ponów wysyłkę
            P1-->>BE: kod recepty
            BE->>DB: status wystawiona
            BE->>N: kod recepty
            N->>P: SMS lub e-mail z kodem
        end
    end
```

## LK-03 Wypełnienie karty pacjenta

**Opis przypadku:** Lekarz uzupełnia dokumentację medyczną pacjenta: wywiad, badanie, rozpoznanie (ICD-10).

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    L->>FE: otwiera wizytę, "Karta pacjenta"
    FE-->>L: formularz wpisu do karty
    L->>FE: wpisuje wywiad, wyniki badania, rozpoznanie (ICD-10)

    opt załącznik, np. wynik badań w PDF (4b)
        L->>FE: dodaje plik
        FE->>BE: POST /appointments/{id}/attachments
        BE->>DB: zapisz załącznik
        BE-->>FE: 201 Created
    end

    alt zapis jako roboczy (4a)
        L->>FE: "Zapisz roboczo"
        FE->>BE: POST /appointments/{id}/record-entries (status roboczy)
        BE->>DB: zapisz wpis roboczy
        BE-->>FE: 201 Created
    else zapis końcowy
        L->>FE: "Zapisz"
        FE->>BE: POST /appointments/{id}/record-entries
        BE->>DB: zapisz wpis z datą i danymi lekarza

        alt błąd zapisu (5a)
            DB-->>BE: błąd
            BE-->>FE: 500
            FE-->>L: treść zachowana lokalnie, propozycja ponowienia
        else zapis udany
            BE-->>FE: 201 Created
            FE-->>L: wpis zapisany w karcie pacjenta
        end
    end
```

## LK-04 Sprawdzenie historii i karty pacjenta

**Opis przypadku:** Lekarz przegląda historię leczenia pacjenta: wcześniejsze wizyty, rozpoznania, recepty, skierowania.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    L->>FE: wybiera pacjenta z listy wizyt lub wyszukiwarki
    FE->>BE: GET /patients/{id}/record (JWT)
    BE->>BE: weryfikacja tokenu, roli "lekarz" i kliniki
    BE->>DB: czy istnieje wizyta lekarz i pacjent (obecna lub przeszła)?

    alt brak wizyty z tym pacjentem (2a)
        DB-->>BE: brak
        BE->>DB: log próby dostępu (odmowa)
        BE-->>FE: 403 Forbidden
        FE-->>L: brak dostępu
    else lekarz ma uprawnienia
        DB-->>BE: jest
        BE->>DB: dane, alergie, wizyty, recepty, skierowania
        BE->>DB: zapisz log dostępu (kto, kogo, kiedy)
        BE-->>FE: karta pacjenta
        FE-->>L: karta pacjenta
        opt filtrowanie po dacie lub typie wpisu (3a)
            L->>FE: filtr
            FE->>BE: GET /patients/{id}/record?from=...&type=...
            BE-->>FE: przefiltrowana historia
        end
    end
```

## LK-05 Ustalenie godzin pracy i nieobecności

**Opis przypadku:** Lekarz zaznacza dni i godziny pracy oraz zgłasza nieobecność.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor AK as Admin kliniki

    L->>FE: otwiera "Mój grafik"

    alt zmiana godzin pracy
        L->>FE: zaznacza dni i godziny, "Zapisz"
        FE->>BE: PUT /doctors/me/schedule
        BE->>DB: sprawdź kolizje z wizytami

        alt kolizje z umówionymi wizytami (4a)
            BE-->>FE: 409 z listą kolizji
            FE-->>L: zmiana niezapisana, wymagane rozwiązanie kolizji
        else klinika wymaga akceptacji (3a)
            BE->>DB: zapisz zmianę (oczekuje na zatwierdzenie)
            BE->>N: prośba o zatwierdzenie
            N->>AK: powiadomienie
            BE-->>FE: 202 Accepted
            FE-->>L: zmiana czeka na zatwierdzenie
        else brak kolizji
            BE->>DB: zapisz grafik i przelicz wolne terminy
            BE-->>FE: 200 OK
            FE-->>L: grafik zapisany
        end
    else zgłoszenie nieobecności (2a)
        L->>FE: "Zgłoś nieobecność" i zakres dat
        FE->>BE: POST /doctors/me/absence-requests
        BE->>DB: zapisz zgłoszenie
        BE->>N: powiadomienie admina kliniki
        N->>AK: nieobecność do obsługi (AK-04)
        BE-->>FE: 202 Accepted
        FE-->>L: zgłoszenie wysłane
    end
```

## LK-06 Podgląd formularza pacjenta

**Opis przypadku:** Lekarz czyta formularz wypełniony przez pacjenta przed wizytą.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    L->>FE: otwiera szczegóły wizyty
    L->>FE: "Formularz przed wizytą"
    FE->>BE: GET /appointments/{id}/intake-form
    BE->>BE: sprawdź, czy lekarz jest przypisany do wizyty
    BE->>DB: odpowiedzi pacjenta i status formularza

    alt pacjent nie wypełnił formularza (3b)
        DB-->>BE: status niewypełniony
        BE-->>FE: formularz bez odpowiedzi
        FE-->>L: status "Niewypełniony"
    else formularz wypełniony
        DB-->>BE: odpowiedzi
        BE-->>FE: odpowiedzi pacjenta
        FE-->>L: wyświetlenie odpowiedzi

        opt kopiowanie do karty pacjenta (3a)
            L->>FE: "Kopiuj do karty"
            FE->>BE: POST /appointments/{id}/record-entries (z odpowiedzi)
            BE->>DB: zapisz wpis w karcie (LK-03)
            BE-->>FE: 201 Created
        end
    end
```

## LK-07 Oznaczenie odbycia się wizyty

**Opis przypadku:** Lekarz oznacza, czy wizyta się odbyła, czy pacjent się nie stawił.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor P as Pacjent

    L->>FE: otwiera wizytę z listy
    L->>FE: wybiera "Oznacz jako odbytą" lub "Pacjent się nie stawił"
    FE->>BE: PATCH /appointments/{id}/status
    BE->>BE: sprawdź, czy termin wizyty już nadszedł

    alt termin jeszcze nie nadszedł (2b)
        BE-->>FE: 409 Conflict
        FE-->>L: akcja zablokowana
    else wizyta odbyta
        BE->>DB: status "odbyta", dodaj do historii pacjenta
        BE->>N: możliwość wystawienia opinii (PC-03)
        N->>P: powiadomienie z linkiem do opinii
        BE-->>FE: 200 OK
        FE-->>L: wizyta oznaczona jako odbyta
    else pacjent się nie stawił (2a)
        BE->>DB: status "nieobecność pacjenta", zapis w historii
        BE-->>FE: 200 OK
        FE-->>L: zapisano nieobecność pacjenta
    end
```

## LK-08 Zalecenia i notatka po wizycie

**Opis przypadku:** Lekarz dodaje zalecenia dla pacjenta i prywatną notatkę po wizycie.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor P as Pacjent

    L->>FE: otwiera odbytą wizytę
    L->>FE: wpisuje zalecenia (widoczne dla pacjenta)
    L->>FE: wpisuje notatkę wewnętrzną (tylko personel)

    opt propozycja wizyty kontrolnej (2a)
        L->>FE: wybiera termin kontroli
    end

    L->>FE: "Zapisz"
    FE->>BE: POST /appointments/{id}/recommendations
    BE->>BE: walidacja, status wizyty "odbyta"

    alt puste pola (4a)
        BE-->>FE: 400
        FE-->>L: wpis nie zapisany
    else dane poprawne
        BE->>DB: zapisz zalecenia i notatkę (osobna widoczność)
        BE->>N: powiadomienie o nowych zaleceniach (bez treści medycznej)
        N->>P: e-mail i powiadomienie w aplikacji
        BE-->>FE: 201 Created
        FE-->>L: zapisano
    end
```

## LK-09 Wystawienie skierowania

**Opis przypadku:** Lekarz wystawia pacjentowi skierowanie na badania lub do specjalisty, jeśli jest konieczne.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant P1 as P1 e-skierowanie (w projekcie: mock)
    participant N as Moduł powiadomień
    actor P as Pacjent

    L->>FE: w wizycie "Wystaw skierowanie"
    L->>FE: wybiera typ (badanie, specjalista, szpital), podaje rozpoznanie i uzasadnienie
    FE->>BE: POST /appointments/{id}/referrals
    BE->>P1: wystaw e-skierowanie

    alt P1 dostępny
        P1-->>BE: kod skierowania
        BE->>DB: zapisz skierowanie w karcie pacjenta
        BE->>N: kod skierowania
        N->>P: SMS lub e-mail z kodem
        BE-->>FE: 201 Created
        FE-->>L: skierowanie wystawione

        opt skierowanie do specjalisty w tej samej klinice (5a)
            BE->>DB: wolne terminy specjalisty
            BE->>N: propozycja terminów
            N->>P: link do rezerwacji (PC-02)
        end
    else P1 niedostępny (4a)
        BE->>DB: zapisz skierowanie (oczekujące)
        BE-->>FE: 202 Accepted
        FE-->>L: zapisano, wysyłka później
        Note over BE,P1: zadanie cykliczne ponawia wysyłkę, po sukcesie powiadomienie pacjenta z kodem
    end
```

## LK-10 Edycja własnego profilu

**Opis przypadku:** Lekarz zmienia zdjęcie, opis, doświadczenie i języki widoczne w swoim profilu publicznym.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    L->>FE: otwiera "Mój profil", "Edytuj"
    FE->>BE: GET /doctors/me/profile
    BE-->>FE: dane profilu
    FE-->>L: formularz edycji

    L->>FE: zmienia zdjęcie, opis, doświadczenie, języki
    L->>FE: "Zapisz"
    FE->>BE: PUT /doctors/me/profile
    BE->>BE: walidacja pól i pliku zdjęcia

    alt próba zmiany PWZ lub specjalizacji (3a)
        BE-->>FE: 403 Forbidden
        FE-->>L: pola edytuje tylko admin kliniki
    else zdjęcie w złym formacie lub rozmiarze (5a)
        BE-->>FE: 415 lub 413
        FE-->>L: odrzucenie pliku
    else dane poprawne
        BE->>DB: zapisz i opublikuj zmiany
        BE-->>FE: 200 OK
        FE-->>L: profil zaktualizowany
    end

    opt zmiana hasła lub danych kontaktowych (4a)
        L->>FE: ustawienia konta
        FE->>BE: PUT /me/password lub PUT /me
        BE->>DB: zapisz zmiany
    end
```

## LK-11 Zgłoszenie opinii o sobie

**Opis przypadku:** Lekarz zgłasza opinię o sobie, która jego zdaniem narusza regulamin. Decyzję podejmuje admin kliniki (AK-08). Przypadek jest w diagramach, ale jeszcze nie w dokumencie przypadków użycia.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor AK as Admin kliniki

    L->>FE: otwiera "Moje opinie"
    FE->>BE: GET /doctors/me/reviews
    BE->>DB: opinie o lekarzu (bez danych autora)

    alt brak opinii (2a)
        BE-->>FE: pusta lista
        FE-->>L: komunikat "Brak opinii"
    else są opinie
        BE-->>FE: opinie
        FE-->>L: lista opinii
    end

    L->>FE: wybiera opinię, "Zgłoś", podaje powód i opis
    FE->>BE: POST /reviews/{id}/reports

    alt opinia ukryta lub usunięta (3a)
        BE-->>FE: 404 Not Found
        FE-->>L: odświeżona lista
    else lekarz już zgłosił tę opinię (5b)
        BE-->>FE: 409 Conflict
        FE-->>L: status istniejącego zgłoszenia
    else zgłoszenie poprawne
        BE->>DB: zapisz zgłoszenie (oczekujące), opinia nadal widoczna
        BE->>N: powiadomienie admina kliniki
        N->>AK: nowe zgłoszenie do moderacji (AK-08)
        BE-->>FE: 201 Created
        FE-->>L: status "oczekujące"
    end

    opt wycofanie zgłoszenia (5a)
        L->>FE: "Wycofaj zgłoszenie"
        FE->>BE: DELETE /reviews/{id}/reports
        BE->>DB: usuń zgłoszenie
    end

    Note over L,AK: Po decyzji admina (AK-08) lekarz dostaje powiadomienie o wyniku, a przy odrzuceniu także uzasadnienie.
```


# Pacjent

## PC-01 Rejestracja / logowanie

**Opis przypadku:** Pacjent zakłada konto w systemie lub loguje się na istniejące.

```mermaid
sequenceDiagram
    autonumber
    actor Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant M as System e-mail

    Note over Pacjent,M: Rejestracja
    Pacjent->>FE: formularz (dane, PESEL, zgody RODO)
    FE->>BE: POST /auth/register
    BE->>DB: sprawdź unikalność e-mail i PESEL

    alt dane poprawne i unikalne
        BE->>DB: zapisz konto (nieaktywne) i token aktywacyjny
        BE->>M: link aktywacyjny
        BE-->>FE: 201 Created
        FE-->>Pacjent: informacja "Sprawdź e-mail"
        Pacjent->>FE: klika link aktywacyjny
        FE->>BE: POST /auth/activate (token)
        BE->>DB: aktywuj konto
        BE-->>FE: JWT
        FE-->>Pacjent: zalogowany
    else e-mail lub PESEL istnieje (4a), hasło niepoprawne (4b)
        BE-->>FE: 409 lub 400 z opisem błędu
        FE-->>Pacjent: komunikat i propozycja logowania
    end

    Note over Pacjent,M: Logowanie
    Pacjent->>FE: e-mail i hasło
    FE->>BE: POST /auth/login
    BE->>DB: pobierz konto i licznik błędnych prób

    alt hasło poprawne i konto aktywne
        BE-->>FE: JWT
        FE-->>Pacjent: panel pacjenta
    else błędne dane
        BE->>DB: zwiększ licznik prób
        BE-->>FE: 401
        FE-->>Pacjent: komunikat o błędnych danych
    else wiele błędnych prób (1c)
        BE-->>FE: 423 Locked (blokada czasowa)
        FE-->>Pacjent: konto czasowo zablokowane
    end

    Note over Pacjent,M: Reset hasła (1b)
    Pacjent->>FE: "Nie pamiętam hasła"
    FE->>BE: POST /auth/forgot-password
    BE->>M: link resetujący
```

## PC-02 Umówienie wizyty

**Opis przypadku:** Pacjent wybiera usługę, lekarza i wolny termin, a następnie rezerwuje wizytę.

```mermaid
sequenceDiagram
    autonumber
    actor Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień (e-mail, SMS)

    Pacjent->>FE: wybiera specjalizację lub usługę
    FE->>BE: GET /doctors?serviceId=...
    BE->>DB: lekarze, grafiki, umówione wizyty
    DB-->>BE: dane
    BE-->>FE: lekarze i wolne terminy (PC-08)
    FE-->>Pacjent: lista lekarzy i terminów

    Pacjent->>FE: wybiera lekarza i termin
    FE-->>Pacjent: podsumowanie (lekarz, data, usługa, cena)
    Pacjent->>FE: potwierdza rezerwację
    FE->>BE: POST /appointments (doctorId, serviceId, start)
    BE->>DB: sprawdź termin i zapisz wizytę (transakcja)

    alt termin wolny
        DB-->>BE: zapisano (status umówiona)
        BE->>N: potwierdzenie (e-mail i SMS)
        BE-->>FE: 201 Created
        FE-->>Pacjent: potwierdzenie i przypomnienie o formularzu (PC-09)
    else termin zajęty w międzyczasie (5a)
        DB-->>BE: konflikt (unikalność lekarz + start)
        BE->>DB: najbliższe wolne terminy
        BE-->>FE: 409 Conflict z propozycjami
        FE-->>Pacjent: informacja i najbliższe terminy
    end

    Note over FE,BE: Brak wolnych terminów (2a): propozycja innego lekarza lub zapis na listę oczekujących (PC-12). Niezalogowany pacjent (1b): przekierowanie do PC-01.
```

## PC-03 Dodanie opinii o lekarzu

**Opis przypadku:** Pacjent wystawia ocenę i opinię lekarzowi po odbytej wizycie.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: "Historia wizyt", "Dodaj opinię" przy odbytej wizycie
    Note over P,FE: Wejście alternatywne (1a): link z e-maila po wizycie
    FE->>BE: GET /appointments/{id}/review
    BE->>DB: czy wizyta odbyta i czy opinia już istnieje

    alt pacjent już ocenił tę wizytę (1b)
        BE-->>FE: istniejąca opinia
        FE-->>P: tylko edycja opinii
    else można ocenić
        BE-->>FE: formularz
        FE-->>P: formularz (ocena 1 do 5, treść, opcja anonimowości)
        P->>FE: wypełnia i zatwierdza
        FE->>BE: POST /reviews (appointmentId, rating, text, anonymous)
        BE->>BE: walidacja długości i zakazanych słów

        alt treść za krótka lub zakazane słowa (3a)
            BE-->>FE: 400
            FE-->>P: blokada wysłania
        else opinia poprawna
            BE->>DB: zapisz opinię i skieruj do moderacji (AK-08)
            BE-->>FE: 201 Created
            FE-->>P: opinia przyjęta
        end
    end

    opt późniejsza edycja lub usunięcie (4a)
        P->>FE: edytuje lub usuwa opinię
        FE->>BE: PUT lub DELETE /reviews/{id}
        BE->>DB: zapisz zmianę
    end
```

## PC-04 Przeglądanie lekarzy i ich opinii

**Opis przypadku:** Pacjent przegląda listę lekarzy, ich profile, opinie i godziny pracy.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: otwiera zakładkę "Lekarze"
    FE->>BE: GET /doctors
    BE->>DB: lekarze, specjalizacje, średnie ocen
    BE-->>FE: lista lekarzy
    FE-->>P: zdjęcie, specjalizacja, średnia ocena

    P->>FE: filtruje po specjalizacji, ocenie lub dostępności
    FE->>BE: GET /doctors?specialization=...&rating=...&availability=...
    BE->>DB: lekarze dla filtrów

    alt brak lekarzy dla filtrów (3a)
        BE-->>FE: pusta lista
        FE-->>P: komunikat i propozycja zmiany filtrów
    else są wyniki
        BE-->>FE: przefiltrowana lista
        FE-->>P: lista lekarzy
    end

    P->>FE: wybiera lekarza
    FE->>BE: GET /doctors/{id}
    BE->>DB: profil, usługi z cenami, godziny pracy, opublikowane opinie
    BE-->>FE: profil lekarza
    FE-->>P: opis, usługi, godziny pracy, opinie

    opt przejście do rezerwacji (5a)
        P->>FE: "Umów wizytę" (PC-02)
    end
```

## PC-05 Korzystanie z asystenta AI

**Opis przypadku:** Pacjent zadaje pytania ogólnodostępnemu asystentowi AI, np. o usługi, wybór specjalisty czy obsługę strony.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant AI as Serwis AI (FastAPI)
    participant LLM as Model językowy (usługa zewnętrzna)

    P->>FE: otwiera okno asystenta AI
    FE-->>P: powitanie i informacja, że asystent nie zastępuje porady lekarskiej
    P->>FE: wpisuje pytanie
    FE->>BE: POST /assistant/messages
    BE->>BE: reguły sygnałów alarmowych

    alt pytanie opisuje stan nagły (4a)
        BE-->>FE: alert
        FE-->>P: kierowanie pod numer 112
    else pytanie o objawy i wybór specjalisty (4c)
        BE-->>FE: przejście do PC-13
        FE-->>P: asystent doboru specjalisty
    else pytanie ogólne
        BE->>DB: dane kliniki (usługi, ceny, lekarze, godziny)
        BE->>AI: POST /chat (pytanie, kontekst kliniki)
        AI->>LLM: prompt systemowy i pytanie
        LLM-->>AI: odpowiedź
        AI-->>BE: odpowiedź i proponowana akcja
        BE-->>FE: odpowiedź
        FE-->>P: odpowiedź i przycisk akcji (np. "Umów wizytę u kardiologa")

        opt pacjent klika akcję (5a)
            P->>FE: klika proponowaną akcję
            FE-->>P: przejście do rezerwacji (PC-02)
        end
    end

    Note over BE,FE: Serwis AI niedostępny (4b): BE zwraca 503, FE pokazuje komunikat i dane kontaktowe kliniki.
```

## PC-06 Obejrzenie tutorialu (przewodnik po stronie)

**Opis przypadku:** Pacjent przechodzi interaktywny przewodnik pokazujący najważniejsze funkcje strony.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: pierwsze logowanie
    FE->>BE: GET /me/onboarding
    BE->>DB: status przewodnika
    DB-->>BE: nieukończony
    BE-->>FE: status
    FE-->>P: propozycja przewodnika

    alt pacjent pomija (2a)
        P->>FE: "Pomiń"
        FE->>BE: PUT /me/onboarding (pominięty)
        BE->>DB: zapisz status
    else pacjent rozpoczyna
        P->>FE: "Rozpocznij"
        loop kolejne kroki
            FE-->>P: podświetlony element i opis (lekarze, rezerwacja, historia, konto)
            P->>FE: "Dalej"
            Note over FE: krok niedostępny na telefonie jest pomijany (3a)
        end
        FE->>BE: PUT /me/onboarding (ukończony)
        BE->>DB: zapisz status
        BE-->>FE: 200 OK
        FE-->>P: przewodnik ukończony
    end

    Note over P,FE: Późniejsze uruchomienie (1a): menu "Pomoc", przewodnik startuje lokalnie bez zmiany statusu.
```

## PC-07 Odwołanie / przełożenie wizyty

**Opis przypadku:** Pacjent odwołuje umówioną wizytę albo zmienia jej termin.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień

    Note over P,N: PC-07 Odwołanie wizyty
    P->>FE: "Moje wizyty", "Odwołaj"
    FE->>BE: DELETE /appointments/{id}
    BE->>BE: sprawdź czas do wizyty

    alt mniej niż 24 godziny (2b)
        BE-->>FE: 403 z numerem telefonu kliniki
        FE-->>P: zmiana online niemożliwa
    else co najmniej 24 godziny
        BE->>DB: status "odwołana", zwolnij termin
        BE->>N: powiadomienie lekarza
        BE-->>FE: 200 OK
        FE-->>P: wizyta odwołana
    end

    Note over P,N: Przełożenie wizyty
    P->>FE: "Moje wizyty", "Przełóż"
    FE->>BE: GET /availability?doctorId=...&from=... (PC-08)
    BE->>DB: wolne terminy lekarza
    BE-->>FE: wolne terminy
    FE-->>P: kalendarz wolnych terminów
    P->>FE: wybiera nowy termin
    FE->>BE: PUT /appointments/{id}/reschedule (newStart)
    BE->>BE: sprawdź czas do wizyty

    alt mniej niż 24 godziny (2b)
        BE-->>FE: 403 z numerem telefonu kliniki
        FE-->>P: zmiana online niemożliwa
    else nowy termin zajęty w międzyczasie
        BE->>DB: sprawdź termin
        DB-->>BE: konflikt
        BE-->>FE: 409 Conflict z propozycjami
        FE-->>P: informacja i najbliższe terminy
    else zmiana możliwa
        BE->>DB: transakcja: zajmij nowy termin, zwolnij stary
        BE->>N: powiadomienie lekarza i potwierdzenie dla pacjenta
        BE-->>FE: 200 OK
        FE-->>P: wizyta przełożona
        Note over BE,DB: Zwolniony stary termin uruchamia obsługę listy oczekujących (PC-12)
    end
```

## PC-08 Sprawdzenie wolnych terminów

**Opis przypadku:** Pacjent przegląda wolne terminy lekarzy w kalendarzu.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: otwiera "Wolne terminy"
    P->>FE: wybiera specjalizację lub usługę, opcjonalnie lekarza i zakres dat
    FE->>BE: GET /availability?serviceId=...&doctorId=...&from=...&to=...
    BE->>DB: grafiki, umówione wizyty, nieobecności
    DB-->>BE: dane
    BE->>BE: wolne terminy = grafik minus wizyty minus nieobecności

    alt brak wolnych terminów w zakresie (4b)
        BE->>DB: pierwszy wolny termin poza zakresem
        BE-->>FE: pusty zakres i najbliższy termin
        FE-->>P: informacja i pierwszy wolny termin
    else są wolne terminy
        BE-->>FE: terminy od najbliższego
        FE-->>P: kalendarz z wolnymi terminami
    end

    opt wybór terminu (4a)
        P->>FE: klika termin
        FE-->>P: przejście do rezerwacji (PC-02)
    end
```

## PC-09 Wypełnienie formularza przed wizytą

**Opis przypadku:** Pacjent wypełnia formularz przygotowany przez klinikę przed wizytą.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: otwiera wizytę lub link z przypomnienia
    FE->>BE: GET /appointments/{id}/intake-form
    BE->>DB: definicja formularza i zapisane odpowiedzi

    alt wizyta już się odbyła (1a)
        BE-->>FE: formularz tylko do odczytu
        FE-->>P: odpowiedzi bez możliwości edycji
    else formularz otwarty
        BE-->>FE: formularz
        FE-->>P: formularz (także wersja robocza)
        P->>FE: wypełnia pola

        alt zapis wersji roboczej (4a)
            P->>FE: "Zapisz roboczo"
            FE->>BE: PUT /appointments/{id}/intake-form (draft)
            BE->>DB: zapisz wersję roboczą
        else wysłanie
            P->>FE: "Wyślij"
            FE->>BE: POST /appointments/{id}/intake-form
            BE->>BE: sprawdź pola wymagane

            alt brak pól wymaganych (5a)
                BE-->>FE: 400 z listą pól
                FE-->>P: wskazane brakujące pola
            else komplet danych
                BE->>DB: zapisz odpowiedzi przy wizycie, status "wypełniony"
                BE-->>FE: 200 OK
                FE-->>P: formularz wysłany
            end
        end
    end

    Note over P,DB: Poprawa odpowiedzi przed wizytą (4b): ponowne otwarcie formularza i wysłanie nadpisuje poprzednie odpowiedzi. Odpowiedzi widzi lekarz (LK-06).
```

## PC-10 Historia wizyt

**Opis przypadku:** Pacjent przegląda swoje przeszłe i przyszłe wizyty wraz z zaleceniami, receptami i skierowaniami.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: otwiera "Historia wizyt"
    FE->>BE: GET /me/appointments
    BE->>DB: przeszłe i przyszłe wizyty pacjenta

    alt brak wizyt (2a)
        BE-->>FE: pusta lista
        FE-->>P: komunikat i przycisk "Umów wizytę"
    else są wizyty
        BE-->>FE: wizyty (data, lekarz, usługa, status)
        FE-->>P: lista wizyt
        P->>FE: wybiera wizytę
        FE->>BE: GET /me/appointments/{id}
        BE->>DB: zalecenia, kody recept i skierowań (bez notatki wewnętrznej)
        BE-->>FE: szczegóły
        FE-->>P: szczegóły wizyty

        opt pobranie podsumowania (4a)
            P->>FE: "Pobierz PDF"
            FE->>BE: GET /me/appointments/{id}/summary.pdf
            BE-->>FE: plik PDF
        end

        opt dalsze akcje (4b)
            P->>FE: "Dodaj opinię" (PC-03) lub "Umów wizytę kontrolną" (PC-02)
        end
    end
```

## PC-11 Zarządzanie kontem

**Opis przypadku:** Pacjent zmienia swoje dane, hasło, zgody i ustawienia powiadomień albo usuwa konto.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant M as System e-mail
    participant S as Bramka SMS

    P->>FE: otwiera "Moje konto"
    FE->>BE: GET /me
    BE-->>FE: dane i ustawienia
    FE-->>P: dane konta

    alt zmiana danych lub powiadomień
        P->>FE: zmienia telefon, adres lub ustawienia powiadomień, "Zapisz"
        FE->>BE: PUT /me i PUT /me/notification-preferences
        BE->>BE: walidacja (powiadomień obowiązkowych nie można wyłączyć)
        BE->>DB: zapisz zmiany
        BE-->>FE: 200 OK
        opt zmiana numeru telefonu
            BE->>S: kod weryfikacyjny SMS
            P->>FE: wpisuje kod
            FE->>BE: POST /me/phone/verify
        end
    else zmiana hasła (3a)
        P->>FE: podaje obecne i nowe hasło
        FE->>BE: PUT /me/password
        alt błędne obecne hasło (5a)
            BE-->>FE: 403
            FE-->>P: hasło niezmienione
        else hasło poprawne
            BE->>DB: zapisz nowy hash hasła
            BE-->>FE: 200 OK
        end
    else zmiana e-maila (3b)
        P->>FE: podaje nowy e-mail
        FE->>BE: POST /me/email-change
        BE->>M: link potwierdzający na nowy adres
        P->>FE: klika link
        FE->>BE: POST /me/email-change/confirm
        BE->>DB: zapisz nowy e-mail
    else usunięcie konta (3c)
        P->>FE: "Usuń konto" i potwierdza hasłem
        FE->>BE: DELETE /me
        BE->>DB: sprawdź przyszłe wizyty

        alt są przyszłe wizyty (3d)
            BE-->>FE: 409 Conflict
            FE-->>P: wymagane odwołanie wizyt
        else brak przyszłych wizyt
            BE->>DB: usuń dane osobowe, zachowaj dokumentację medyczną wymaganą prawem
            BE-->>FE: 200 OK
            FE-->>P: konto usunięte
        end
    end
```

## PC-12 Zapis na listę oczekujących i obsługa zwolnionego terminu

**Opis przypadku:** Pacjent zapisuje się na powiadomienie o wolnym terminie u wybranego lekarza lub w danej specjalizacji. Gdy termin się zwolni, system proponuje go pacjentowi. Pacjent, który ma już umówioną późniejszą wizytę, może ją przenieść na wcześniejszy termin.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    actor PW as Pacjent z listy oczekujących
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień

    Note over P,N: Część A - zapis na listę oczekujących
    P->>FE: "Powiadom mnie o wolnym terminie" (brak terminu w PC-02 lub PC-08)
    opt pacjent ma już umówioną wizytę (1a)
        P->>FE: "Powiadom o wcześniejszym terminie" (wpis powiązany z wizytą)
    end
    FE-->>P: formularz (usługa lub specjalizacja, lekarz lub dowolny, zakres dat, pory dnia, kanały)
    P->>FE: zatwierdza formularz
    FE->>BE: POST /waitlist
    BE->>DB: sprawdź duplikaty i limit wpisów

    alt duplikat lub przekroczony limit wpisów (4a)
        BE-->>FE: 409 Conflict
        FE-->>P: informacja, wpis niezapisany
    else wpis poprawny
        BE->>DB: zapisz wpis (status aktywny)
        BE-->>FE: 201 Created
        FE-->>P: potwierdzenie
    end

    opt zarządzanie wpisami (1b)
        P->>FE: "Moje oczekiwania", usuwa wpis
        FE->>BE: DELETE /waitlist/{id}
        BE->>DB: usuń wpis
    end

    Note over P,N: Część B - obsługa zwolnionego terminu
    Note over BE,DB: Termin zwalnia się po odwołaniu wizyty (PC-07) lub dodaniu godzin w grafiku (AK-06, LK-05)
    BE->>DB: znajdź aktywne wpisy pasujące do terminu (kolejność zapisu)

    alt brak pasujących wpisów (6a)
        BE->>DB: termin wraca do puli wolnych
    else termin koliduje z inną wizytą pacjenta lub jest za blisko (6b)
        BE->>BE: pomiń wpis, sprawdź kolejny
    else jest pasujący wpis
        BE->>DB: blokada terminu dla pacjenta (np. 30 minut)
        BE->>N: propozycja z linkiem "Zarezerwuj"
        N->>PW: SMS, e-mail, powiadomienie w aplikacji
        opt błąd wysyłki SMS (7a)
            N-->>BE: błąd
            BE->>N: wyślij e-mailem i w aplikacji
        end

        alt pacjent potwierdza w czasie blokady
            PW->>FE: otwiera link i potwierdza
            FE->>BE: POST /waitlist/offers/{id}/accept
            BE->>DB: transakcja: nowa wizyta, wpis zrealizowany
            opt wpis powiązany z wcześniejszą wizytą (9a)
                BE->>DB: odwołaj starą wizytę i zwolnij jej termin
                BE->>BE: ponownie obsłuż zwolniony termin
            end
            BE->>N: potwierdzenie jak w PC-02
            BE-->>FE: 200 OK
        else odrzuca lub brak odpowiedzi (8a, 8b)
            BE->>DB: zdejmij blokadę, wpis pozostaje aktywny
            BE->>BE: propozycja dla kolejnej osoby
        else termin zajęty po wygaśnięciu blokady (8c)
            BE-->>FE: 409 Conflict
            FE-->>PW: informacja, wpis nadal aktywny
        end
    end

    Note over BE,DB: Wpis wygasa automatycznie po upływie zakresu dat (4b), pacjent dostaje informację.
```

## PC-13 Dobór specjalisty na podstawie objawów

**Opis przypadku:** Pacjent opisuje dolegliwości własnymi słowami. Asystent AI sugeruje, do jakiej specjalizacji z oferty kliniki warto się zapisać, ocenia pilność i kieruje do rezerwacji. Asystent nie stawia diagnozy.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant AI as Serwis AI (FastAPI)
    participant LLM as Model językowy (usługa zewnętrzna)
    participant DB as PostgreSQL

    P->>FE: "Pomóż mi wybrać specjalistę"
    FE-->>P: informacja: to nie jest diagnoza, prośba o akceptację
    P->>FE: akceptuje i opisuje objawy
    FE->>BE: POST /assistant/symptoms (opis)
    BE->>BE: reguły sygnałów alarmowych

    alt sygnały stanu nagłego (4a)
        BE-->>FE: alert
        FE-->>P: komunikat o numerze 112
    else brak sygnałów alarmowych
        BE->>DB: specjalizacje i usługi kliniki
        BE->>AI: POST /analyze (opis, specjalizacje kliniki)
        Note right of BE: bez danych osobowych pacjenta
        AI->>LLM: prompt systemowy i opis
        LLM-->>AI: odpowiedź JSON

        alt potrzebne doprecyzowanie (maksymalnie 3 pytania)
            AI-->>BE: pytanie doprecyzowujące
            BE-->>FE: pytanie
            FE-->>P: pytanie
            P->>FE: odpowiedź
            Note over FE,AI: powtarzane do 3 razy, potem wyjątek 5a
        else wynik gotowy
            AI-->>BE: specjalizacje, pilność, uzasadnienie
            BE->>BE: walidacja (znane ID specjalizacji, dozwolone wartości)
            BE->>DB: lekarze i najbliższe wolne terminy (PC-08)
            BE-->>FE: sugestia, lekarze i terminy
            FE-->>P: wynik i przycisk "Umów wizytę"
            P->>FE: "Umów wizytę"
            FE-->>P: przejście do PC-02
        end
    end

    Note over BE,FE: Serwis AI niedostępny (7b): BE zwraca 503, FE pokazuje komunikat i ręczny wybór specjalizacji.
```
