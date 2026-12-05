# PC-13 Dobór specjalisty na podstawie objawów

**Opis przypadku:** Pacjent opisuje dolegliwości własnymi słowami. Asystent AI sugeruje, do jakiej specjalizacji z oferty kliniki warto się zapisać, ocenia pilność i kieruje do rezerwacji. Asystent nie stawia diagnozy.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant AI as Serwis AI (FastAPI)
    participant LLM as Model językowy (usługa zewnętrzna)
    participant DB as PostgreSQL

    P->>FE: "Pomóż mi wybrać specjalistę"
    FE-->>P: informacja: to nie jest diagnoza, prośba o akceptację
    P->>FE: akceptuje i opisuje objawy
    FE->>BE: POST /assistant/symptoms (opis)
    BE->>BE: reguły sygnałów alarmowych

    alt sygnały stanu nagłego (4a)
        BE-->>FE: alert
        FE-->>P: komunikat o numerze 112
    else brak sygnałów alarmowych
        BE->>DB: specjalizacje i usługi kliniki
        BE->>AI: POST /analyze (opis, specjalizacje kliniki)
        Note right of BE: bez danych osobowych pacjenta
        AI->>LLM: prompt systemowy i opis
        LLM-->>AI: odpowiedź JSON

        alt potrzebne doprecyzowanie (maksymalnie 3 pytania)
            AI-->>BE: pytanie doprecyzowujące
            BE-->>FE: pytanie
            FE-->>P: pytanie
            P->>FE: odpowiedź
            Note over FE,AI: powtarzane do 3 razy, potem wyjątek 5a
        else wynik gotowy
            AI-->>BE: specjalizacje, pilność, uzasadnienie
            BE->>BE: walidacja (znane ID specjalizacji, dozwolone wartości)
            BE->>DB: lekarze i najbliższe wolne terminy (PC-08)
            BE-->>FE: sugestia, lekarze i terminy
            FE-->>P: wynik i przycisk "Umów wizytę"
            P->>FE: "Umów wizytę"
            FE-->>P: przejście do PC-02
        end
    end

    Note over BE,FE: Serwis AI niedostępny (7b): BE zwraca 503, FE pokazuje komunikat i ręczny wybór specjalizacji.
```
