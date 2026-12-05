# LK-02 Wystawienie recepty

**Opis przypadku:** Lekarz wystawia pacjentowi e-receptę w ramach wizyty.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant P1 as P1 e-recepta (w projekcie: mock)
    participant N as Moduł powiadomień
    actor P as Pacjent

    L->>FE: otwiera wizytę, "Wystaw receptę", podaje leki i dawkowanie
    FE->>BE: POST /appointments/{id}/prescriptions
    BE->>DB: pobierz dane pacjenta i sprawdź wymagane pola

    alt brak wymaganych danych, np. PESEL (3a)
        BE-->>FE: 422 z listą brakujących pól
        FE-->>L: komunikat
    else dane kompletne
        BE->>P1: wystaw e-receptę
        alt P1 dostępny
            P1-->>BE: kod recepty
            BE->>DB: zapisz receptę w karcie pacjenta (wystawiona)
            BE->>N: kod recepty
            N->>P: SMS lub e-mail z kodem
            BE-->>FE: 201 Created
            FE-->>L: recepta wystawiona
        else P1 niedostępny (4a)
            BE->>DB: zapisz receptę (oczekująca)
            BE-->>FE: 202 Accepted
            FE-->>L: zapisano, wysyłka później
            Note over BE,P1: zadanie cykliczne ponawia wysyłkę
            BE->>P1: ponów wysyłkę
            P1-->>BE: kod recepty
            BE->>DB: status wystawiona
            BE->>N: kod recepty
            N->>P: SMS lub e-mail z kodem
        end
    end
```
