# AK-05 Zarządzanie specjalizacjami i usługami

**Opis przypadku:** Admin kliniki dodaje, edytuje i usuwa specjalizacje oraz usługi (nazwa, cena, czas trwania).

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    AK->>FE: otwiera "Usługi i specjalizacje"
    FE->>BE: GET /services
    BE-->>FE: lista usług i cennik
    FE-->>AK: lista

    Note over AK,DB: Dodanie usługi
    AK->>FE: "Dodaj usługę" (nazwa, specjalizacja, cena, czas trwania, opis)
    FE->>BE: POST /services
    BE->>DB: sprawdź unikalność nazwy

    alt usługa o tej nazwie istnieje (5a)
        BE-->>FE: 409 Conflict
        FE-->>AK: komunikat
    else nazwa wolna
        BE->>DB: zapisz usługę i dodaj do cennika
        BE-->>FE: 201 Created
        FE-->>AK: usługa dodana
    end

    Note over AK,DB: Edycja (2a)
    AK->>FE: zmienia cenę usługi
    FE->>BE: PUT /services/{id}
    BE->>DB: zapisz nową cenę (dotyczy tylko nowych rezerwacji)
    BE-->>FE: 200 OK

    Note over AK,DB: Usunięcie (2b, 2c)
    AK->>FE: "Usuń" usługę lub specjalizację
    FE->>BE: DELETE /services/{id}
    BE->>DB: sprawdź przyszłe rezerwacje

    alt są przyszłe rezerwacje (2c)
        BE->>DB: ukryj usługę dla nowych rezerwacji
        BE-->>FE: 409 z informacją o ukryciu
        FE-->>AK: usługa ukryta, nie usunięta
    else brak rezerwacji
        BE->>DB: usuń usługę
        BE-->>FE: 204 No Content
        FE-->>AK: usługa usunięta
    end
```
