# LK-07 Oznaczenie odbycia się wizyty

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
