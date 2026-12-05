# LK-08 Zalecenia i notatka po wizycie

**Opis przypadku:** Lekarz dodaje zalecenia dla pacjenta i prywatną notatkę po wizycie.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor P as Pacjent

    L->>FE: otwiera odbytą wizytę
    L->>FE: wpisuje zalecenia (widoczne dla pacjenta)
    L->>FE: wpisuje notatkę wewnętrzną (tylko personel)

    opt propozycja wizyty kontrolnej (2a)
        L->>FE: wybiera termin kontroli
    end

    L->>FE: "Zapisz"
    FE->>BE: POST /appointments/{id}/recommendations
    BE->>BE: walidacja, status wizyty "odbyta"

    alt puste pola (4a)
        BE-->>FE: 400
        FE-->>L: wpis nie zapisany
    else dane poprawne
        BE->>DB: zapisz zalecenia i notatkę (osobna widoczność)
        BE->>N: powiadomienie o nowych zaleceniach (bez treści medycznej)
        N->>P: e-mail i powiadomienie w aplikacji
        BE-->>FE: 201 Created
        FE-->>L: zapisano
    end
```
