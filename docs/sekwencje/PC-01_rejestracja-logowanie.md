# PC-01 Rejestracja / logowanie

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
