# AG-03 Podgląd statystyk

**Opis przypadku:** Admin główny przegląda statystyki platformy i poszczególnych klinik.

```mermaid
sequenceDiagram
    autonumber
    actor AG as Admin główny
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL

    AG->>FE: otwiera zakładkę "Statystyki"
    FE->>BE: GET /stats/summary
    BE->>DB: agregaty (kliniki, lekarze, pacjenci, wizyty, przychody)
    DB-->>BE: dane zbiorcze
    BE-->>FE: statystyki
    FE-->>AG: dane zbiorcze, wykresy

    AG->>FE: wybiera okres i opcjonalnie klinikę
    FE->>BE: GET /stats?from=...&to=...&clinicId=...
    BE->>DB: agregaty dla filtrów

    alt brak danych w okresie (4b)
        BE-->>FE: pusty wynik
        FE-->>AG: komunikat "Brak danych"
    else są dane
        BE-->>FE: statystyki
        FE-->>AG: odświeżone wykresy i tabele
    end

    opt eksport raportu (4a)
        AG->>FE: "Eksportuj" (CSV lub PDF)
        FE->>BE: GET /stats/export?format=...
        BE-->>FE: plik raportu
        FE-->>AG: pobranie pliku
    end
```
