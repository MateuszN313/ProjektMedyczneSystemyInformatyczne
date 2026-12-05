# PC-12 Zapis na listę oczekujących i obsługa zwolnionego terminu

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
