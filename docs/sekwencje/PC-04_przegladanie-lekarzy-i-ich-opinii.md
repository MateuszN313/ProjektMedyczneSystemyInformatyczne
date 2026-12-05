# PC-04 Przeglądanie lekarzy i ich opinii

**Opis przypadku:** Pacjent przegląda listę lekarzy, ich profile, opinie i godziny pracy.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: otwiera zakładkę "Lekarze"
    FE->>BE: GET /doctors
    BE->>DB: lekarze, specjalizacje, średnie ocen
    BE-->>FE: lista lekarzy
    FE-->>P: zdjęcie, specjalizacja, średnia ocena

    P->>FE: filtruje po specjalizacji, ocenie lub dostępności
    FE->>BE: GET /doctors?specialization=...&rating=...&availability=...
    BE->>DB: lekarze dla filtrów

    alt brak lekarzy dla filtrów (3a)
        BE-->>FE: pusta lista
        FE-->>P: komunikat i propozycja zmiany filtrów
    else są wyniki
        BE-->>FE: przefiltrowana lista
        FE-->>P: lista lekarzy
    end

    P->>FE: wybiera lekarza
    FE->>BE: GET /doctors/{id}
    BE->>DB: profil, usługi z cenami, godziny pracy, opublikowane opinie
    BE-->>FE: profil lekarza
    FE-->>P: opis, usługi, godziny pracy, opinie

    opt przejście do rezerwacji (5a)
        P->>FE: "Umów wizytę" (PC-02)
    end
```
