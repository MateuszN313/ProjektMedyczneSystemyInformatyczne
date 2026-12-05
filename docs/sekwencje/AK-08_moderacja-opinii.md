# AK-08 Moderacja opinii

**Opis przypadku:** Admin kliniki przegląda opinie o lekarzach i ukrywa te, które naruszają regulamin.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor P as Autor opinii
    actor L as Lekarz zgłaszający

    AK->>FE: otwiera zakładkę "Opinie"
    FE->>BE: GET /reviews?status=reported
    BE->>DB: zgłoszone opinie
    BE-->>FE: lista opinii
    FE-->>AK: zgłoszone opinie

    opt opinię zgłosił lekarz (3a)
        FE-->>AK: treść zgłoszenia lekarza (powód i opis)
    end

    AK->>FE: czyta opinię

    alt opinia usunięta w międzyczasie (3b)
        FE->>BE: PATCH /reviews/{id}/hide
        BE-->>FE: 404 Not Found
        FE-->>AK: odświeżona lista
    else ukrycie opinii
        AK->>FE: "Ukryj" i wybiera powód (wulgaryzmy, dane osobowe, nieprawda, spam)
        FE->>BE: PATCH /reviews/{id}/hide (reason)
        BE->>DB: ukryj opinię i zapisz decyzję
        BE->>N: powiadomienia
        N->>P: informacja o ukryciu z powodem
        opt zgłoszenie od lekarza
            N->>L: informacja o decyzji
        end
        BE-->>FE: 200 OK
        FE-->>AK: opinia ukryta
    else odrzucenie zgłoszenia lekarza
        AK->>FE: "Odrzuć zgłoszenie" z uzasadnieniem
        FE->>BE: PATCH /reviews/{id}/report (rejected)
        BE->>DB: zapisz decyzję
        BE->>N: powiadomienie lekarza z uzasadnieniem
        BE-->>FE: 200 OK
    end
```
