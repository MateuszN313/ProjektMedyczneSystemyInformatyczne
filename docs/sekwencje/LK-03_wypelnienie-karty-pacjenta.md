# LK-03 Wypełnienie karty pacjenta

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
