# PC-02 Umówienie wizyty

**Opis przypadku:** Pacjent wybiera usługę, lekarza i wolny termin, a następnie rezerwuje wizytę.

```mermaid
sequenceDiagram
    autonumber
    actor Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień (e-mail, SMS)

    Pacjent->>FE: wybiera specjalizację lub usługę
    FE->>BE: GET /doctors?serviceId=...
    BE->>DB: lekarze, grafiki, umówione wizyty
    DB-->>BE: dane
    BE-->>FE: lekarze i wolne terminy (PC-08)
    FE-->>Pacjent: lista lekarzy i terminów

    Pacjent->>FE: wybiera lekarza i termin
    FE-->>Pacjent: podsumowanie (lekarz, data, usługa, cena)
    Pacjent->>FE: potwierdza rezerwację
    FE->>BE: POST /appointments (doctorId, serviceId, start)
    BE->>DB: sprawdź termin i zapisz wizytę (transakcja)

    alt termin wolny
        DB-->>BE: zapisano (status umówiona)
        BE->>N: potwierdzenie (e-mail i SMS)
        BE-->>FE: 201 Created
        FE-->>Pacjent: potwierdzenie i przypomnienie o formularzu (PC-09)
    else termin zajęty w międzyczasie (5a)
        DB-->>BE: konflikt (unikalność lekarz + start)
        BE->>DB: najbliższe wolne terminy
        BE-->>FE: 409 Conflict z propozycjami
        FE-->>Pacjent: informacja i najbliższe terminy
    end

    Note over FE,BE: Brak wolnych terminów (2a): propozycja innego lekarza lub zapis na listę oczekujących (PC-12). Niezalogowany pacjent (1b): przekierowanie do PC-01.
```
