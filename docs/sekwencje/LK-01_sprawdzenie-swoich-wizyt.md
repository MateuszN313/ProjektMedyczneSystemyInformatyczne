# LK-01 Sprawdzenie swoich wizyt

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
