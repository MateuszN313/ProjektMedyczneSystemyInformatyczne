# LK-11 Zgłoszenie opinii o sobie

**Opis przypadku:** Lekarz zgłasza opinię o sobie, która jego zdaniem narusza regulamin. Decyzję podejmuje admin kliniki (AK-08). Przypadek jest w diagramach, ale jeszcze nie w dokumencie przypadków użycia.

```mermaid
sequenceDiagram
    autonumber
    actor L as Lekarz
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant N as Moduł powiadomień
    actor AK as Admin kliniki

    L->>FE: otwiera "Moje opinie"
    FE->>BE: GET /doctors/me/reviews
    BE->>DB: opinie o lekarzu (bez danych autora)

    alt brak opinii (2a)
        BE-->>FE: pusta lista
        FE-->>L: komunikat "Brak opinii"
    else są opinie
        BE-->>FE: opinie
        FE-->>L: lista opinii
    end

    L->>FE: wybiera opinię, "Zgłoś", podaje powód i opis
    FE->>BE: POST /reviews/{id}/reports

    alt opinia ukryta lub usunięta (3a)
        BE-->>FE: 404 Not Found
        FE-->>L: odświeżona lista
    else lekarz już zgłosił tę opinię (5b)
        BE-->>FE: 409 Conflict
        FE-->>L: status istniejącego zgłoszenia
    else zgłoszenie poprawne
        BE->>DB: zapisz zgłoszenie (oczekujące), opinia nadal widoczna
        BE->>N: powiadomienie admina kliniki
        N->>AK: nowe zgłoszenie do moderacji (AK-08)
        BE-->>FE: 201 Created
        FE-->>L: status "oczekujące"
    end

    opt wycofanie zgłoszenia (5a)
        L->>FE: "Wycofaj zgłoszenie"
        FE->>BE: DELETE /reviews/{id}/reports
        BE->>DB: usuń zgłoszenie
    end

    Note over L,AK: Po decyzji admina (AK-08) lekarz dostaje powiadomienie o wyniku, a przy odrzuceniu także uzasadnienie.
```
