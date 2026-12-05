# AK-01 Dodanie / usunięcie lekarza

**Opis przypadku:** Admin kliniki zakłada konto lekarza w swojej placówce albo je usuwa.

```mermaid
sequenceDiagram
    autonumber
    actor AK as Admin kliniki
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant M as System e-mail
    participant N as Moduł powiadomień
    actor P as Pacjent

    Note over AK,P: Dodanie lekarza
    AK->>FE: "Lekarze", "Dodaj lekarza", wypełnia formularz
    FE->>BE: POST /doctors (imię, nazwisko, e-mail służbowy, PWZ, specjalizacje, usługi)
    BE->>DB: sprawdź unikalność e-mail i PWZ oraz limit lekarzy w planie

    alt e-mail lub PWZ istnieje (4a)
        BE-->>FE: 409 Conflict
        FE-->>AK: komunikat
    else limit lekarzy w planie osiągnięty (4b)
        BE-->>FE: 403 z informacją o zmianie planu
        FE-->>AK: komunikat
    else dane poprawne
        BE->>DB: utwórz konto (rola lekarz) i token aktywacyjny
        BE->>M: link aktywacyjny do lekarza
        BE-->>FE: 201 Created
        FE-->>AK: lekarz dodany
    end

    Note over AK,P: Usunięcie lekarza (1a, 1b)
    AK->>FE: wybiera lekarza, "Usuń"
    FE->>BE: GET /doctors/{id}/impact
    BE->>DB: liczba przyszłych wizyt
    BE-->>FE: liczba wizyt
    FE-->>AK: ostrzeżenie i prośba o potwierdzenie
    AK->>FE: potwierdza
    FE->>BE: DELETE /doctors/{id}
    BE->>DB: dezaktywuj konto, odwołaj przyszłe wizyty (jak w AK-04)
    BE->>N: powiadomienia
    N->>P: informacja o odwołanej wizycie i propozycja terminu
    BE-->>FE: 200 OK
    FE-->>AK: lekarz usunięty
```
