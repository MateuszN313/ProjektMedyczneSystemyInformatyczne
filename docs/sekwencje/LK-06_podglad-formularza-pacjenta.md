# LK-06 Podgląd formularza pacjenta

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
