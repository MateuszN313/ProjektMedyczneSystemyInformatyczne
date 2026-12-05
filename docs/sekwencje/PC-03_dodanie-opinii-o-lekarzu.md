# PC-03 Dodanie opinii o lekarzu

**Opis przypadku:** Pacjent wystawia ocenę i opinię lekarzowi po odbytej wizycie.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: "Historia wizyt", "Dodaj opinię" przy odbytej wizycie
    Note over P,FE: Wejście alternatywne (1a): link z e-maila po wizycie
    FE->>BE: GET /appointments/{id}/review
    BE->>DB: czy wizyta odbyta i czy opinia już istnieje

    alt pacjent już ocenił tę wizytę (1b)
        BE-->>FE: istniejąca opinia
        FE-->>P: tylko edycja opinii
    else można ocenić
        BE-->>FE: formularz
        FE-->>P: formularz (ocena 1 do 5, treść, opcja anonimowości)
        P->>FE: wypełnia i zatwierdza
        FE->>BE: POST /reviews (appointmentId, rating, text, anonymous)
        BE->>BE: walidacja długości i zakazanych słów

        alt treść za krótka lub zakazane słowa (3a)
            BE-->>FE: 400
            FE-->>P: blokada wysłania
        else opinia poprawna
            BE->>DB: zapisz opinię i skieruj do moderacji (AK-08)
            BE-->>FE: 201 Created
            FE-->>P: opinia przyjęta
        end
    end

    opt późniejsza edycja lub usunięcie (4a)
        P->>FE: edytuje lub usuwa opinię
        FE->>BE: PUT lub DELETE /reviews/{id}
        BE->>DB: zapisz zmianę
    end
```
