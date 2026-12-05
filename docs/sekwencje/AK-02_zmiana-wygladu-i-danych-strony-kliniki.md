# AK-02 Zmiana wyglądu i danych strony kliniki

**Opis przypadku:** Admin kliniki zmienia logo, tytuł, dane kliniki i informacje kontaktowe widoczne dla pacjentów.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    AK->>FE: otwiera "Ustawienia strony"
    FE->>BE: GET /clinic/settings
    BE->>DB: pobierz ustawienia
    DB-->>BE: logo, tytuł, kolory, opis, dane kontaktowe, godziny otwarcia
    BE-->>FE: ustawienia
    FE-->>AK: formularz z bieżącymi wartościami

    AK->>FE: zmienia dane i wgrywa nowe logo

    opt podgląd przed zapisem (4a)
        FE-->>AK: podgląd strony z wprowadzonymi zmianami
    end

    AK->>FE: "Zapisz"
    FE->>BE: PUT /clinic/settings (dane, logo)
    BE->>BE: walidacja formatu e-mail, telefonu, pliku logo

    alt plik logo ma zły format lub rozmiar (5a)
        BE-->>FE: 415 lub 413
        FE-->>AK: odrzucenie pliku
    else niepoprawny e-mail lub telefon (5b)
        BE-->>FE: 400 ze wskazanym polem
        FE-->>AK: komunikat przy polu
    else dane poprawne
        BE->>DB: zapisz ustawienia i opublikuj zmiany
        BE-->>FE: 200 OK
        FE-->>AK: zmiany opublikowane
    end

    opt przywrócenie ustawień domyślnych (4b)
        AK->>FE: "Przywróć domyślne"
        FE->>BE: POST /clinic/settings/reset
        BE->>DB: ustaw wartości domyślne
        BE-->>FE: 200 OK
    end
```
