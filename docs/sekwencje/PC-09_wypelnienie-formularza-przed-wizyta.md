# PC-09 Wypełnienie formularza przed wizytą

**Opis przypadku:** Pacjent wypełnia formularz przygotowany przez klinikę przed wizytą.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    P->>FE: otwiera wizytę lub link z przypomnienia
    FE->>BE: GET /appointments/{id}/intake-form
    BE->>DB: definicja formularza i zapisane odpowiedzi

    alt wizyta już się odbyła (1a)
        BE-->>FE: formularz tylko do odczytu
        FE-->>P: odpowiedzi bez możliwości edycji
    else formularz otwarty
        BE-->>FE: formularz
        FE-->>P: formularz (także wersja robocza)
        P->>FE: wypełnia pola

        alt zapis wersji roboczej (4a)
            P->>FE: "Zapisz roboczo"
            FE->>BE: PUT /appointments/{id}/intake-form (draft)
            BE->>DB: zapisz wersję roboczą
        else wysłanie
            P->>FE: "Wyślij"
            FE->>BE: POST /appointments/{id}/intake-form
            BE->>BE: sprawdź pola wymagane

            alt brak pól wymaganych (5a)
                BE-->>FE: 400 z listą pól
                FE-->>P: wskazane brakujące pola
            else komplet danych
                BE->>DB: zapisz odpowiedzi przy wizycie, status "wypełniony"
                BE-->>FE: 200 OK
                FE-->>P: formularz wysłany
            end
        end
    end

    Note over P,DB: Poprawa odpowiedzi przed wizytą (4b): ponowne otwarcie formularza i wysłanie nadpisuje poprzednie odpowiedzi. Odpowiedzi widzi lekarz (LK-06).
```
