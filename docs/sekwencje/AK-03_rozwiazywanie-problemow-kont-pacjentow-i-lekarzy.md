# AK-03 Rozwiązywanie problemów kont pacjentów i lekarzy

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
