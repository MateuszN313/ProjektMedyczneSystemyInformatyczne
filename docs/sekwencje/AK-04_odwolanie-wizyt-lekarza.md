# AK-04 Odwołanie wizyt lekarza

**Opis przypadku:** Admin kliniki odwołuje wizyty lekarza w danym okresie i powiadamia pacjentów.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor P as Pacjent

    AK->>FE: wybiera lekarza, "Nieobecność", zakres dat i powód
    FE->>BE: GET /doctors/{id}/appointments?from=...&to=...
    BE->>DB: wizyty w okresie
    DB-->>BE: lista wizyt
    BE-->>FE: lista wizyt
    FE-->>AK: wizyty do odwołania

    alt brak wizyt w okresie (3a)
        AK->>FE: zatwierdza blokadę terminów
        FE->>BE: POST /doctors/{id}/absences
        BE->>DB: zapisz nieobecność i zablokuj terminy
    else są wizyty
        AK->>FE: zatwierdza odwołanie
        FE->>BE: POST /doctors/{id}/absences (cancelAppointments = true)
        BE->>DB: transakcja: nieobecność, wizyty "odwołana", blokada terminów
        loop dla każdego pacjenta
            BE->>N: powiadomienie z propozycją nowego terminu
            N->>P: e-mail lub SMS
            opt błąd wysyłki (6a)
                N-->>BE: błąd
                BE->>DB: oznacz pacjenta "do kontaktu telefonicznego"
            end
        end
    end

    BE-->>FE: 200 OK z podsumowaniem
    FE-->>AK: liczba odwołanych wizyt i pacjentów do telefonu

    Note over BE: Wariant 4a: przeniesienie wybranych wizyt do innego lekarza tej samej specjalizacji. Zwolnione terminy są zablokowane, więc nie uruchamiają PC-12.
```
