# LK-09 Wystawienie skierowania

**Opis przypadku:** Lekarz wystawia pacjentowi skierowanie na badania lub do specjalisty, jeśli jest konieczne.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant P1 as P1 e-skierowanie (w projekcie: mock)
    participant N as Moduł powiadomień
    actor P as Pacjent

    L->>FE: w wizycie "Wystaw skierowanie"
    L->>FE: wybiera typ (badanie, specjalista, szpital), podaje rozpoznanie i uzasadnienie
    FE->>BE: POST /appointments/{id}/referrals
    BE->>P1: wystaw e-skierowanie

    alt P1 dostępny
        P1-->>BE: kod skierowania
        BE->>DB: zapisz skierowanie w karcie pacjenta
        BE->>N: kod skierowania
        N->>P: SMS lub e-mail z kodem
        BE-->>FE: 201 Created
        FE-->>L: skierowanie wystawione

        opt skierowanie do specjalisty w tej samej klinice (5a)
            BE->>DB: wolne terminy specjalisty
            BE->>N: propozycja terminów
            N->>P: link do rezerwacji (PC-02)
        end
    else P1 niedostępny (4a)
        BE->>DB: zapisz skierowanie (oczekujące)
        BE-->>FE: 202 Accepted
        FE-->>L: zapisano, wysyłka później
        Note over BE,P1: zadanie cykliczne ponawia wysyłkę, po sukcesie powiadomienie pacjenta z kodem
    end
```
