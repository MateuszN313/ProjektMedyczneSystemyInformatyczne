# PC-10 Historia wizyt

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
