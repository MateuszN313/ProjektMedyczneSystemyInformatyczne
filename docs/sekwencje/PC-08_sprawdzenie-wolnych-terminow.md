# PC-08 Sprawdzenie wolnych terminów

**Opis przypadku:** Pacjent przegląda wolne terminy lekarzy w kalendarzu.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: otwiera "Wolne terminy"
    P->>FE: wybiera specjalizację lub usługę, opcjonalnie lekarza i zakres dat
    FE->>BE: GET /availability?serviceId=...&doctorId=...&from=...&to=...
    BE->>DB: grafiki, umówione wizyty, nieobecności
    DB-->>BE: dane
    BE->>BE: wolne terminy = grafik minus wizyty minus nieobecności

    alt brak wolnych terminów w zakresie (4b)
        BE->>DB: pierwszy wolny termin poza zakresem
        BE-->>FE: pusty zakres i najbliższy termin
        FE-->>P: informacja i pierwszy wolny termin
    else są wolne terminy
        BE-->>FE: terminy od najbliższego
        FE-->>P: kalendarz z wolnymi terminami
    end

    opt wybór terminu (4a)
        P->>FE: klika termin
        FE-->>P: przejście do rezerwacji (PC-02)
    end
```
