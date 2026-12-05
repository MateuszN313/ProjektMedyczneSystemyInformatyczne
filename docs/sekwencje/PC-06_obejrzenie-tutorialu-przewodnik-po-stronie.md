# PC-06 Obejrzenie tutorialu (przewodnik po stronie)

**Opis przypadku:** Pacjent przechodzi interaktywny przewodnik pokazujący najważniejsze funkcje strony.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: pierwsze logowanie
    FE->>BE: GET /me/onboarding
    BE->>DB: status przewodnika
    DB-->>BE: nieukończony
    BE-->>FE: status
    FE-->>P: propozycja przewodnika

    alt pacjent pomija (2a)
        P->>FE: "Pomiń"
        FE->>BE: PUT /me/onboarding (pominięty)
        BE->>DB: zapisz status
    else pacjent rozpoczyna
        P->>FE: "Rozpocznij"
        loop kolejne kroki
            FE-->>P: podświetlony element i opis (lekarze, rezerwacja, historia, konto)
            P->>FE: "Dalej"
            Note over FE: krok niedostępny na telefonie jest pomijany (3a)
        end
        FE->>BE: PUT /me/onboarding (ukończony)
        BE->>DB: zapisz status
        BE-->>FE: 200 OK
        FE-->>P: przewodnik ukończony
    end

    Note over P,FE: Późniejsze uruchomienie (1a): menu "Pomoc", przewodnik startuje lokalnie bez zmiany statusu.
```
