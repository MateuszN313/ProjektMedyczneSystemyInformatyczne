# AG-01 Dodanie / usunięcie kliniki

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
