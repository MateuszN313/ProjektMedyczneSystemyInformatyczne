# AK-06 Edycja grafików lekarzy

**Opis przypadku:** Admin kliniki ustala i zmienia dni oraz godziny przyjęć lekarzy.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor L as Lekarz

    AK->>FE: wybiera lekarza, otwiera grafik
    FE->>BE: GET /doctors/{id}/schedule
    BE->>DB: godziny pracy i wizyty
    BE-->>FE: kalendarz
    FE-->>AK: godziny pracy i wizyty

    AK->>FE: dodaje lub zmienia bloki godzin (np. pon. 8:00 do 14:00, cyklicznie)

    opt kopiowanie grafiku (3a)
        AK->>FE: "Kopiuj z poprzedniego tygodnia lub miesiąca"
    end

    AK->>FE: "Zapisz"
    FE->>BE: PUT /doctors/{id}/schedule
    BE->>BE: sprawdź nakładanie bloków
    BE->>DB: sprawdź kolizje z umówionymi wizytami

    alt bloki godzin nakładają się (5b)
        BE-->>FE: 400
        FE-->>AK: zapis odrzucony
    else kolizje z wizytami (5a)
        BE-->>FE: 409 z listą kolizji
        FE-->>AK: lista kolizji, wymagane przeniesienie lub odwołanie wizyt
    else brak problemów
        BE->>DB: zapisz grafik i przelicz wolne terminy
        BE->>N: powiadomienie o zmianie grafiku
        N->>L: e-mail służbowy i powiadomienie w aplikacji
        BE-->>FE: 200 OK
        FE-->>AK: grafik zapisany
    end
```
