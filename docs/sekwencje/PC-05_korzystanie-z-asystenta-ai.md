# PC-05 Korzystanie z asystenta AI

**Opis przypadku:** Pacjent zadaje pytania ogólnodostępnemu asystentowi AI, np. o usługi, wybór specjalisty czy obsługę strony.

```mermaid
sequenceDiagram
    autonumber
    actor P as Pacjent
    participant FE as Frontend (React)
    participant BE as Backend (Spring Boot)
    participant DB as PostgreSQL
    participant AI as Serwis AI (FastAPI)
    participant LLM as Model językowy (usługa zewnętrzna)

    P->>FE: otwiera okno asystenta AI
    FE-->>P: powitanie i informacja, że asystent nie zastępuje porady lekarskiej
    P->>FE: wpisuje pytanie
    FE->>BE: POST /assistant/messages
    BE->>BE: reguły sygnałów alarmowych

    alt pytanie opisuje stan nagły (4a)
        BE-->>FE: alert
        FE-->>P: kierowanie pod numer 112
    else pytanie o objawy i wybór specjalisty (4c)
        BE-->>FE: przejście do PC-13
        FE-->>P: asystent doboru specjalisty
    else pytanie ogólne
        BE->>DB: dane kliniki (usługi, ceny, lekarze, godziny)
        BE->>AI: POST /chat (pytanie, kontekst kliniki)
        AI->>LLM: prompt systemowy i pytanie
        LLM-->>AI: odpowiedź
        AI-->>BE: odpowiedź i proponowana akcja
        BE-->>FE: odpowiedź
        FE-->>P: odpowiedź i przycisk akcji (np. "Umów wizytę u kardiologa")

        opt pacjent klika akcję (5a)
            P->>FE: klika proponowaną akcję
            FE-->>P: przejście do rezerwacji (PC-02)
        end
    end

    Note over BE,FE: Serwis AI niedostępny (4b): BE zwraca 503, FE pokazuje komunikat i dane kontaktowe kliniki.
```
