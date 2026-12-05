# PC-07 Odwołanie / przełożenie wizyty

**Opis przypadku:** Pacjent odwołuje umówioną wizytę albo zmienia jej termin.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień

    Note over P,N: PC-07 Odwołanie wizyty
    P->>FE: "Moje wizyty", "Odwołaj"
    FE->>BE: DELETE /appointments/{id}
    BE->>BE: sprawdź czas do wizyty

    alt mniej niż 24 godziny (2b)
        BE-->>FE: 403 z numerem telefonu kliniki
        FE-->>P: zmiana online niemożliwa
    else co najmniej 24 godziny
        BE->>DB: status "odwołana", zwolnij termin
        BE->>N: powiadomienie lekarza
        BE-->>FE: 200 OK
        FE-->>P: wizyta odwołana
    end

    Note over P,N: Przełożenie wizyty
    P->>FE: "Moje wizyty", "Przełóż"
    FE->>BE: GET /availability?doctorId=...&from=... (PC-08)
    BE->>DB: wolne terminy lekarza
    BE-->>FE: wolne terminy
    FE-->>P: kalendarz wolnych terminów
    P->>FE: wybiera nowy termin
    FE->>BE: PUT /appointments/{id}/reschedule (newStart)
    BE->>BE: sprawdź czas do wizyty

    alt mniej niż 24 godziny (2b)
        BE-->>FE: 403 z numerem telefonu kliniki
        FE-->>P: zmiana online niemożliwa
    else nowy termin zajęty w międzyczasie
        BE->>DB: sprawdź termin
        DB-->>BE: konflikt
        BE-->>FE: 409 Conflict z propozycjami
        FE-->>P: informacja i najbliższe terminy
    else zmiana możliwa
        BE->>DB: transakcja: zajmij nowy termin, zwolnij stary
        BE->>N: powiadomienie lekarza i potwierdzenie dla pacjenta
        BE-->>FE: 200 OK
        FE-->>P: wizyta przełożona
        Note over BE,DB: Zwolniony stary termin uruchamia obsługę listy oczekujących (PC-12)
    end
```
