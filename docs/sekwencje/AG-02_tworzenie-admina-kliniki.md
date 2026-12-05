# AG-02 Tworzenie admina kliniki

**Opis przypadku:** Admin główny zakłada konto administratora przypisanego do konkretnej kliniki.

```mermaid
sequenceDiagram
    autonumber
    actor AG as Admin główny
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant M as System e-mail

    Note over AG,M: AG-02 Tworzenie admina kliniki
    AG->>FE: wybiera klinikę, "Dodaj administratora"
    FE->>BE: POST /clinics/{id}/admins (imię, nazwisko, e-mail, telefon)
    BE->>DB: sprawdź unikalność e-mail

    alt e-mail wolny
        BE->>DB: utwórz konto (rola admin kliniki) i token ustawienia hasła
        BE->>M: link do ustawienia hasła
        alt wysyłka udana
            M-->>BE: OK
            BE-->>FE: 201 Created
        else błąd wysyłki (6b)
            M-->>BE: błąd
            BE-->>FE: 201 z opcją ponownej wysyłki
        end
        FE-->>AG: konto utworzone
    else e-mail zajęty (5a)
        BE-->>FE: 409 Conflict
        FE-->>AG: komunikat
    end
```
