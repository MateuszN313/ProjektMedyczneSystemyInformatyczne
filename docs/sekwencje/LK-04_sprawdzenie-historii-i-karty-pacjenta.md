# LK-04 Sprawdzenie historii i karty pacjenta

**Opis przypadku:** Lekarz przegląda historię leczenia pacjenta: wcześniejsze wizyty, rozpoznania, recepty, skierowania.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    L->>FE: wybiera pacjenta z listy wizyt lub wyszukiwarki
    FE->>BE: GET /patients/{id}/record (JWT)
    BE->>BE: weryfikacja tokenu, roli "lekarz" i kliniki
    BE->>DB: czy istnieje wizyta lekarz i pacjent (obecna lub przeszła)?

    alt brak wizyty z tym pacjentem (2a)
        DB-->>BE: brak
        BE->>DB: log próby dostępu (odmowa)
        BE-->>FE: 403 Forbidden
        FE-->>L: brak dostępu
    else lekarz ma uprawnienia
        DB-->>BE: jest
        BE->>DB: dane, alergie, wizyty, recepty, skierowania
        BE->>DB: zapisz log dostępu (kto, kogo, kiedy)
        BE-->>FE: karta pacjenta
        FE-->>L: karta pacjenta
        opt filtrowanie po dacie lub typie wpisu (3a)
            L->>FE: filtr
            FE->>BE: GET /patients/{id}/record?from=...&type=...
            BE-->>FE: przefiltrowana historia
        end
    end
```
