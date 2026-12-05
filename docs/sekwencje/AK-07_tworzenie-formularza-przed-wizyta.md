# AK-07 Tworzenie formularza przed wizytą

**Opis przypadku:** Admin kliniki tworzy formularz, który pacjent wypełnia przed wizytą (np. wywiad, alergie, przyjmowane leki).

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    AK->>FE: "Formularze", "Nowy formularz"

    opt edycja lub kopia istniejącego (1a)
        FE->>BE: GET /forms/{id}
        BE-->>FE: definicja formularza
    end

    AK->>FE: podaje nazwę i dodaje pola (tekst, wybór, tak/nie, data), oznacza wymagane
    AK->>FE: przypisuje formularz do usług lub specjalizacji

    alt zapis jako szkic (4a)
        FE->>BE: POST /forms (status szkic)
        BE->>DB: zapisz szkic
        BE-->>FE: 201 Created
    else publikacja
        FE->>BE: POST /forms (status opublikowany)
        BE->>BE: walidacja (nazwa i co najmniej jedno pole)

        alt brak nazwy lub pól (4b)
            BE-->>FE: 400
            FE-->>AK: zapis zablokowany
        else formularz poprawny
            BE->>DB: zapisz formularz i przypisania do usług
            BE-->>FE: 201 Created
            FE-->>AK: formularz opublikowany
        end
    end

    Note over BE,DB: Od tej chwili system dołącza formularz do nowych rezerwacji wybranych usług.
```
