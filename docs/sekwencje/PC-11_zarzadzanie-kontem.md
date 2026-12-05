# PC-11 Zarządzanie kontem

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
