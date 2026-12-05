# LK-05 Ustalenie godzin pracy i nieobecności

**Opis przypadku:** Lekarz zaznacza dni i godziny pracy oraz zgłasza nieobecność.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor AK as Admin kliniki

    L->>FE: otwiera "Mój grafik"

    alt zmiana godzin pracy
        L->>FE: zaznacza dni i godziny, "Zapisz"
        FE->>BE: PUT /doctors/me/schedule
        BE->>DB: sprawdź kolizje z wizytami

        alt kolizje z umówionymi wizytami (4a)
            BE-->>FE: 409 z listą kolizji
            FE-->>L: zmiana niezapisana, wymagane rozwiązanie kolizji
        else klinika wymaga akceptacji (3a)
            BE->>DB: zapisz zmianę (oczekuje na zatwierdzenie)
            BE->>N: prośba o zatwierdzenie
            N->>AK: powiadomienie
            BE-->>FE: 202 Accepted
            FE-->>L: zmiana czeka na zatwierdzenie
        else brak kolizji
            BE->>DB: zapisz grafik i przelicz wolne terminy
            BE-->>FE: 200 OK
            FE-->>L: grafik zapisany
        end
    else zgłoszenie nieobecności (2a)
        L->>FE: "Zgłoś nieobecność" i zakres dat
        FE->>BE: POST /doctors/me/absence-requests
        BE->>DB: zapisz zgłoszenie
        BE->>N: powiadomienie admina kliniki
        N->>AK: nieobecność do obsługi (AK-04)
        BE-->>FE: 202 Accepted
        FE-->>L: zgłoszenie wysłane
    end
```
