# LK-10 Edycja własnego profilu

**Opis przypadku:** Lekarz zmienia zdjęcie, opis, doświadczenie i języki widoczne w swoim profilu publicznym.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    L->>FE: otwiera "Mój profil", "Edytuj"
    FE->>BE: GET /doctors/me/profile
    BE-->>FE: dane profilu
    FE-->>L: formularz edycji

    L->>FE: zmienia zdjęcie, opis, doświadczenie, języki
    L->>FE: "Zapisz"
    FE->>BE: PUT /doctors/me/profile
    BE->>BE: walidacja pól i pliku zdjęcia

    alt próba zmiany PWZ lub specjalizacji (3a)
        BE-->>FE: 403 Forbidden
        FE-->>L: pola edytuje tylko admin kliniki
    else zdjęcie w złym formacie lub rozmiarze (5a)
        BE-->>FE: 415 lub 413
        FE-->>L: odrzucenie pliku
    else dane poprawne
        BE->>DB: zapisz i opublikuj zmiany
        BE-->>FE: 200 OK
        FE-->>L: profil zaktualizowany
    end

    opt zmiana hasła lub danych kontaktowych (4a)
        L->>FE: ustawienia konta
        FE->>BE: PUT /me/password lub PUT /me
        BE->>DB: zapisz zmiany
    end
```
