# Przypadki użycia – system rezerwacji wizyt w klinikach

## 1. Admin główny aplikacji

Admin główny zarządza całą platformą: klinikami, ich administratorami i dostępem do usługi.

### Przypadek AG-01

**Identyfikator:** AG-01

**Nazwa:** Dodanie / usunięcie kliniki

**Opis:** Admin główny rejestruje nową klinikę w systemie albo usuwa istniejącą wraz z jej danymi.

**Stan początkowy:** Admin główny jest zalogowany i znajduje się w panelu zarządzania klinikami.

**Stan końcowy:** Klinika jest dodana do systemu (status „aktywna”) albo usunięta z listy klinik.

**Aktorzy pierwszoplanowi:** Admin główny aplikacji

**Aktorzy drugoplanowi:** System, admin kliniki (powiadamiany o usunięciu)

**Podstawowy przebieg zdarzeń:**

1. Admin główny wybiera opcję „Dodaj klinikę”.
2. System wyświetla formularz z danymi kliniki (nazwa, NIP, adres, e-mail, telefon, plan abonamentowy).
3. Admin główny wypełnia formularz i zatwierdza.
4. System waliduje dane i sprawdza unikalność NIP oraz adresu e-mail.
5. System tworzy klinikę i jej domyślną konfigurację (strona, specjalizacje).
6. System wyświetla komunikat o dodaniu kliniki.

**Alternatywny przebieg zdarzeń:**

- 1a. Admin główny wybiera istniejącą klinikę i opcję „Usuń klinikę”.
- 1b. System wyświetla ostrzeżenie o skutkach (utrata kont lekarzy, wizyt, kart pacjentów) i prosi o potwierdzenie.
- 1c. Admin główny potwierdza, system archiwizuje dane i usuwa klinikę, a następnie powiadamia admina kliniki.

**Wyjątki:**

- 4a. Niepoprawne lub brakujące dane – system wskazuje błędne pola i nie zapisuje kliniki.
- 4b. Klinika o podanym NIP już istnieje – system blokuje dodanie.
- 1c. Klinika ma zaplanowane wizyty – system wymaga ich odwołania lub wymusza dodatkowe potwierdzenie.

### Przypadek AG-02

**Identyfikator:** AG-02

**Nazwa:** Tworzenie admina kliniki

**Opis:** Admin główny zakłada konto administratora przypisanego do konkretnej kliniki.

**Stan początkowy:** Admin główny jest zalogowany, klinika istnieje w systemie.

**Stan końcowy:** Konto admina kliniki jest utworzone, a na jego e-mail wysłano link aktywacyjny.

**Aktorzy pierwszoplanowi:** Admin główny aplikacji

**Aktorzy drugoplanowi:** System, system e-mail, admin kliniki

**Podstawowy przebieg zdarzeń:**

1. Admin główny wybiera klinikę z listy.
2. Admin główny wybiera opcję „Dodaj administratora”.
3. System wyświetla formularz (imię, nazwisko, e-mail, telefon).
4. Admin główny wypełnia formularz i zatwierdza.
5. System tworzy konto z rolą „admin kliniki” i przypisuje je do kliniki.
6. System wysyła e-mail z linkiem do ustawienia hasła.

**Alternatywny przebieg zdarzeń:**

- 2a. Admin główny edytuje lub dezaktywuje istniejącego admina kliniki.
- 6a. Link wygasł – admin główny wysyła go ponownie.

**Wyjątki:**

- 5a. Adres e-mail jest już zajęty – system wyświetla komunikat i nie tworzy konta.
- 6b. Błąd wysyłki e-maila – system zapisuje konto i pokazuje opcję ponownej wysyłki.

### Przypadek AG-03

**Identyfikator:** AG-03

**Nazwa:** Podgląd statystyk

**Opis:** Admin główny przegląda statystyki platformy i poszczególnych klinik.

**Stan początkowy:** Admin główny jest zalogowany.

**Stan końcowy:** Admin główny widzi statystyki dla wybranego okresu i filtrów.

**Aktorzy pierwszoplanowi:** Admin główny aplikacji

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. Admin główny otwiera zakładkę „Statystyki”.
2. System wyświetla dane zbiorcze: liczba klinik, lekarzy, pacjentów, wizyt, przychody z abonamentów.
3. Admin główny wybiera okres i ewentualnie konkretną klinikę.
4. System odświeża wykresy i tabele.

**Alternatywny przebieg zdarzeń:**

- 4a. Admin główny eksportuje raport do pliku CSV lub PDF.

**Wyjątki:**

- 4b. Brak danych dla wybranego okresu – system wyświetla komunikat „Brak danych”.

## 2. Admin kliniki

Admin kliniki zarządza jedną placówką: personelem, ofertą, grafikami, wyglądem strony i opiniami.

### Przypadek AK-01

**Identyfikator:** AK-01

**Nazwa:** Dodanie / usunięcie lekarza

**Opis:** Admin kliniki zakłada konto lekarza w swojej placówce albo je usuwa.

**Stan początkowy:** Admin kliniki jest zalogowany, klinika jest aktywna.

**Stan końcowy:** Lekarz ma konto przypisane do kliniki i specjalizacji albo jego konto jest dezaktywowane.

**Aktorzy pierwszoplanowi:** Admin kliniki

**Aktorzy drugoplanowi:** System, system e-mail, lekarz

**Podstawowy przebieg zdarzeń:**

1. Admin kliniki otwiera zakładkę „Lekarze” i wybiera „Dodaj lekarza”.
2. System wyświetla formularz (imię, nazwisko, e-mail, numer PWZ, specjalizacje, usługi).
3. Admin kliniki wypełnia formularz i zatwierdza.
4. System waliduje dane i tworzy konto z rolą „lekarz”.
5. System wysyła lekarzowi link aktywacyjny.

**Alternatywny przebieg zdarzeń:**

- 1a. Admin kliniki wybiera lekarza i opcję „Usuń”; system pokazuje liczbę przyszłych wizyt i prosi o potwierdzenie.
- 1b. Po potwierdzeniu system dezaktywuje konto, odwołuje przyszłe wizyty i powiadamia pacjentów (AK-04).

**Wyjątki:**

- 4a. E-mail lub numer PWZ już istnieje w systemie – system blokuje zapis.
- 4b. Limit lekarzy w planie abonamentowym został osiągnięty – system informuje o konieczności zmiany planu.

### Przypadek AK-02

**Identyfikator:** AK-02

**Nazwa:** Zmiana wyglądu i danych strony kliniki

**Opis:** Admin kliniki zmienia logo, tytuł, dane kliniki i informacje kontaktowe widoczne dla pacjentów.

**Stan początkowy:** Admin kliniki jest zalogowany.

**Stan końcowy:** Strona kliniki wyświetla nowe dane i wygląd.

**Aktorzy pierwszoplanowi:** Admin kliniki

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. Admin kliniki otwiera zakładkę „Ustawienia strony”.
2. System wyświetla bieżące ustawienia: logo, tytuł, kolory, opis, adres, telefon, e-mail, godziny otwarcia.
3. Admin kliniki wprowadza zmiany i wgrywa nowe logo.
4. Admin kliniki klika „Zapisz”.
5. System waliduje dane i publikuje zmiany.

**Alternatywny przebieg zdarzeń:**

- 4a. Admin kliniki używa „Podglądu” przed zapisem.
- 4b. Admin kliniki przywraca ustawienia domyślne.

**Wyjątki:**

- 5a. Plik logo ma zły format lub jest za duży – system odrzuca plik.
- 5b. Niepoprawny format e-maila lub telefonu – system wskazuje błędne pole.

### Przypadek AK-03

**Identyfikator:** AK-03

**Nazwa:** Rozwiązywanie problemów kont pacjentów i lekarzy

**Opis:** Admin kliniki obsługuje zgłoszenia dotyczące kont, np. blokadę, reset hasła, błędne dane.

**Stan początkowy:** Admin kliniki jest zalogowany, istnieje zgłoszenie problemu z kontem.

**Stan końcowy:** Problem jest rozwiązany, a zgłoszenie ma status „zamknięte”.

**Aktorzy pierwszoplanowi:** Admin kliniki

**Aktorzy drugoplanowi:** Pacjent, lekarz, system e-mail

**Podstawowy przebieg zdarzeń:**

1. Admin kliniki otwiera listę zgłoszeń.
2. Admin kliniki wybiera zgłoszenie i wyszukuje konto użytkownika.
3. System wyświetla dane konta i jego status.
4. Admin kliniki wykonuje akcję: wysyła reset hasła, odblokowuje konto lub poprawia dane.
5. System zapisuje zmianę i powiadamia użytkownika.
6. Admin kliniki zamyka zgłoszenie.

**Alternatywny przebieg zdarzeń:**

- 1a. Brak zgłoszenia – admin kliniki wyszukuje konto ręcznie po telefonicznej prośbie.
- 4a. Problem wymaga admina głównego – admin kliniki przekazuje zgłoszenie dalej.

**Wyjątki:**

- 2a. Konto nie istnieje lub należy do innej kliniki – system nie pokazuje danych.

### Przypadek AK-04

**Identyfikator:** AK-04

**Nazwa:** Odwołanie wizyt lekarza

**Opis:** Admin kliniki odwołuje wizyty lekarza w danym okresie i powiadamia pacjentów.

**Stan początkowy:** Admin kliniki jest zalogowany, lekarz ma umówione wizyty w okresie nieobecności.

**Stan końcowy:** Wizyty mają status „odwołana”, termin jest zablokowany w grafiku, pacjenci dostali powiadomienie.

**Aktorzy pierwszoplanowi:** Admin kliniki

**Aktorzy drugoplanowi:** Lekarz, pacjenci, system powiadomień

**Podstawowy przebieg zdarzeń:**

1. Admin kliniki wybiera lekarza i opcję „Nieobecność”.
2. Admin kliniki podaje zakres dat i powód (L4, urlop, inny).
3. System wyświetla listę wizyt w tym okresie.
4. Admin kliniki zatwierdza odwołanie.
5. System odwołuje wizyty i blokuje terminy.
6. System wysyła pacjentom powiadomienie z propozycją nowego terminu lub innego lekarza.

**Alternatywny przebieg zdarzeń:**

- 4a. Admin kliniki przenosi wybrane wizyty do innego lekarza tej samej specjalizacji.

**Wyjątki:**

- 3a. Brak wizyt w okresie – system tylko blokuje terminy.
- 6a. Błąd wysyłki powiadomienia – system oznacza pacjentów do kontaktu telefonicznego.

### Przypadek AK-05

**Identyfikator:** AK-05

**Nazwa:** Zarządzanie specjalizacjami i usługami

**Opis:** Admin kliniki dodaje, edytuje i usuwa specjalizacje oraz usługi (nazwa, cena, czas trwania).

**Stan początkowy:** Admin kliniki jest zalogowany.

**Stan końcowy:** Cennik i lista usług są zaktualizowane i widoczne dla pacjentów.

**Aktorzy pierwszoplanowi:** Admin kliniki

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. Admin kliniki otwiera zakładkę „Usługi i specjalizacje”.
2. Admin kliniki wybiera „Dodaj usługę”.
3. System wyświetla formularz (nazwa, specjalizacja, cena, czas trwania, opis).
4. Admin kliniki wypełnia formularz i zatwierdza.
5. System zapisuje usługę i dodaje ją do cennika.

**Alternatywny przebieg zdarzeń:**

- 2a. Admin kliniki edytuje istniejącą usługę; nowa cena dotyczy tylko nowych rezerwacji.
- 2b. Admin kliniki usuwa usługę lub specjalizację.

**Wyjątki:**

- 5a. Usługa o tej nazwie już istnieje – system blokuje zapis.
- 2c. Usługa ma przyszłe rezerwacje – system nie pozwala jej usunąć, tylko ukryć dla nowych rezerwacji.

### Przypadek AK-06

**Identyfikator:** AK-06

**Nazwa:** Edycja grafików lekarzy

**Opis:** Admin kliniki ustala i zmienia dni oraz godziny przyjęć lekarzy.

**Stan początkowy:** Admin kliniki jest zalogowany, lekarz istnieje w klinice.

**Stan końcowy:** Grafik lekarza jest zapisany, a wolne terminy dla pacjentów są przeliczone.

**Aktorzy pierwszoplanowi:** Admin kliniki

**Aktorzy drugoplanowi:** Lekarz, system

**Podstawowy przebieg zdarzeń:**

1. Admin kliniki wybiera lekarza i otwiera jego grafik.
2. System wyświetla kalendarz z bieżącymi godzinami pracy i wizytami.
3. Admin kliniki dodaje lub zmienia bloki godzin (np. pon. 8:00–14:00, cyklicznie).
4. Admin kliniki zapisuje zmiany.
5. System sprawdza kolizje i aktualizuje wolne terminy.
6. System powiadamia lekarza o zmianie grafiku.

**Alternatywny przebieg zdarzeń:**

- 3a. Admin kliniki kopiuje grafik z poprzedniego tygodnia lub miesiąca.

**Wyjątki:**

- 5a. Zmiana koliduje z umówionymi wizytami – system pokazuje kolizje i wymaga ich przeniesienia lub odwołania.
- 5b. Bloki godzin nakładają się – system odrzuca zapis.

### Przypadek AK-07

**Identyfikator:** AK-07

**Nazwa:** Tworzenie formularza przed wizytą

**Opis:** Admin kliniki tworzy formularz, który pacjent wypełnia przed wizytą (np. wywiad, alergie, przyjmowane leki).

**Stan początkowy:** Admin kliniki jest zalogowany.

**Stan końcowy:** Formularz jest zapisany i przypisany do usług lub specjalizacji.

**Aktorzy pierwszoplanowi:** Admin kliniki

**Aktorzy drugoplanowi:** System, pacjent, lekarz

**Podstawowy przebieg zdarzeń:**

1. Admin kliniki otwiera zakładkę „Formularze” i wybiera „Nowy formularz”.
2. Admin kliniki podaje nazwę i dodaje pola (tekst, wybór, tak/nie, data), oznaczając pola wymagane.
3. Admin kliniki przypisuje formularz do usług lub specjalizacji.
4. Admin kliniki zapisuje i publikuje formularz.
5. System dołącza formularz do nowych rezerwacji wybranych usług.

**Alternatywny przebieg zdarzeń:**

- 1a. Admin kliniki edytuje lub kopiuje istniejący formularz.
- 4a. Admin kliniki zapisuje formularz jako szkic bez publikacji.

**Wyjątki:**

- 4b. Formularz nie ma żadnego pola lub nazwy – system blokuje zapis.

### Przypadek AK-08

**Identyfikator:** AK-08

**Nazwa:** Moderacja opinii

**Opis:** Admin kliniki przegląda opinie o lekarzach i ukrywa te, które naruszają regulamin.

**Stan początkowy:** Admin kliniki jest zalogowany, istnieją zgłoszone opinie.

**Stan końcowy:** Opinia jest ukryta z podanym powodem.

**Aktorzy pierwszoplanowi:** Admin kliniki

**Aktorzy drugoplanowi:** Pacjent (autor opinii), lekarz

**Podstawowy przebieg zdarzeń:**

1. Admin kliniki otwiera zakładkę „Opinie”.
2. System wyświetla zgłoszone opinie.
3. Admin kliniki czyta opinię i wybiera „Ukryj”.
4. Przy ukryciu admin kliniki wybiera powód (wulgaryzmy, dane osobowe, nieprawda, spam).
5. System zapisuje decyzję i powiadamia autora.

**Alternatywny przebieg zdarzeń:**

- 3a. Lekarz zgłosił opinię – admin kliniki widzi treść zgłoszenia.

**Wyjątki:**

- 3b. Opinia została w międzyczasie usunięta przez autora – system odświeża listę.

## 3. Lekarz

Lekarz obsługuje swoje wizyty, dokumentację medyczną pacjentów i własną dostępność.

### Przypadek LK-01

**Identyfikator:** LK-01

**Nazwa:** Sprawdzenie swoich wizyt

**Opis:** Lekarz przegląda listę i kalendarz swoich umówionych wizyt.

**Stan początkowy:** Lekarz jest zalogowany.

**Stan końcowy:** Lekarz widzi wizyty w wybranym okresie ze statusami.

**Aktorzy pierwszoplanowi:** Lekarz

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. Lekarz otwiera zakładkę „Moje wizyty”.
2. System wyświetla wizyty na dziś (godzina, pacjent, usługa, status).
3. Lekarz zmienia widok na tydzień lub miesiąc albo filtruje po statusie.
4. Lekarz wybiera wizytę, a system pokazuje jej szczegóły.

**Alternatywny przebieg zdarzeń:**

- 4a. Z poziomu wizyty lekarz przechodzi do karty pacjenta (LK-04) lub formularza (LK-06).

**Wyjątki:**

- 2a. Brak wizyt w okresie – system wyświetla komunikat „Brak wizyt”.

### Przypadek LK-02

**Identyfikator:** LK-02

**Nazwa:** Wystawienie recepty

**Opis:** Lekarz wystawia pacjentowi e-receptę w ramach wizyty.

**Stan początkowy:** Lekarz jest zalogowany, wizyta trwa lub się odbyła.

**Stan końcowy:** Recepta jest zapisana w karcie pacjenta, a pacjent otrzymał kod recepty.

**Aktorzy pierwszoplanowi:** Lekarz

**Aktorzy drugoplanowi:** Pacjent, system P1 / e-recepta, system powiadomień

**Podstawowy przebieg zdarzeń:**

1. Lekarz otwiera wizytę i wybiera „Wystaw receptę”.
2. Lekarz wyszukuje lek i podaje dawkowanie, ilość i odpłatność.
3. Lekarz zatwierdza receptę.
4. System wysyła receptę do systemu e-recepty i otrzymuje kod.
5. System zapisuje receptę w karcie pacjenta i wysyła pacjentowi kod SMS-em lub e-mailem.

**Alternatywny przebieg zdarzeń:**

- 2a. Lekarz dodaje kilka leków na jednej recepcie.
- 2b. Lekarz kopiuje receptę z poprzedniej wizyty (kontynuacja leczenia).

**Wyjątki:**

- 4a. System e-recepty jest niedostępny – recepta zostaje zapisana jako oczekująca i wysłana później.
- 3a. Brak wymaganych danych (np. PESEL pacjenta) – system blokuje wystawienie.

### Przypadek LK-03

**Identyfikator:** LK-03

**Nazwa:** Wypełnienie karty pacjenta

**Opis:** Lekarz uzupełnia dokumentację medyczną pacjenta: wywiad, badanie, rozpoznanie (ICD-10).

**Stan początkowy:** Lekarz jest zalogowany, pacjent ma wizytę u tego lekarza.

**Stan końcowy:** Wpis jest zapisany w karcie pacjenta i powiązany z wizytą.

**Aktorzy pierwszoplanowi:** Lekarz

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. Lekarz otwiera wizytę i wybiera „Karta pacjenta”.
2. System wyświetla formularz wpisu do karty.
3. Lekarz wpisuje wywiad, wyniki badania i rozpoznanie.
4. Lekarz zapisuje wpis.
5. System zapisuje wpis z datą i danymi lekarza.

**Alternatywny przebieg zdarzeń:**

- 4a. Lekarz zapisuje wpis jako roboczy i kończy go później.
- 4b. Lekarz dodaje załącznik (np. wynik badań w PDF).

**Wyjątki:**

- 5a. Błąd zapisu – system zachowuje treść lokalnie i proponuje ponowienie.

### Przypadek LK-04

**Identyfikator:** LK-04

**Nazwa:** Sprawdzenie historii i karty pacjenta

**Opis:** Lekarz przegląda historię leczenia pacjenta: wcześniejsze wizyty, rozpoznania, recepty, skierowania.

**Stan początkowy:** Lekarz jest zalogowany, pacjent ma wizytę u tego lekarza (obecną lub przeszłą).

**Stan końcowy:** Lekarz widzi historię pacjenta, a dostęp jest zapisany w logu.

**Aktorzy pierwszoplanowi:** Lekarz

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. Lekarz wybiera pacjenta z listy wizyt lub wyszukiwarki.
2. System sprawdza uprawnienia lekarza do danych pacjenta.
3. System wyświetla kartę pacjenta: dane, alergie, historię wizyt, recepty, skierowania.
4. Lekarz otwiera wybrany wpis.
5. System zapisuje fakt dostępu w logu.

**Alternatywny przebieg zdarzeń:**

- 3a. Lekarz filtruje historię po dacie lub typie wpisu.

**Wyjątki:**

- 2a. Lekarz nie ma uprawnień (brak wizyty z pacjentem) – system odmawia dostępu.

### Przypadek LK-05

**Identyfikator:** LK-05

**Nazwa:** Ustalenie godzin pracy i nieobecności

**Opis:** Lekarz zaznacza dni i godziny pracy oraz zgłasza nieobecność.

**Stan początkowy:** Lekarz jest zalogowany.

**Stan końcowy:** Dostępność lekarza jest zapisana, a wolne terminy dla pacjentów przeliczone.

**Aktorzy pierwszoplanowi:** Lekarz

**Aktorzy drugoplanowi:** Admin kliniki, system

**Podstawowy przebieg zdarzeń:**

1. Lekarz otwiera zakładkę „Mój grafik”.
2. Lekarz zaznacza dni i godziny pracy w kalendarzu.
3. Lekarz zapisuje zmiany.
4. System sprawdza kolizje z wizytami i aktualizuje wolne terminy.

**Alternatywny przebieg zdarzeń:**

- 2a. Lekarz wybiera „Zgłoś nieobecność” i podaje zakres dat; system powiadamia admina kliniki, który obsługuje wizyty (AK-04).
- 3a. Klinika wymaga akceptacji – zmiana czeka na zatwierdzenie przez admina kliniki.

**Wyjątki:**

- 4a. Zmiana koliduje z umówionymi wizytami – system pokazuje kolizje i nie zapisuje zmiany bez ich rozwiązania.

### Przypadek LK-06

**Identyfikator:** LK-06

**Nazwa:** Podgląd formularza pacjenta

**Opis:** Lekarz czyta formularz wypełniony przez pacjenta przed wizytą.

**Stan początkowy:** Lekarz jest zalogowany, wizyta ma przypisany formularz.

**Stan końcowy:** Lekarz zapoznał się z odpowiedziami pacjenta.

**Aktorzy pierwszoplanowi:** Lekarz

**Aktorzy drugoplanowi:** Pacjent, system

**Podstawowy przebieg zdarzeń:**

1. Lekarz otwiera szczegóły wizyty.
2. Lekarz wybiera „Formularz przed wizytą”.
3. System wyświetla odpowiedzi pacjenta.

**Alternatywny przebieg zdarzeń:**

- 3a. Lekarz kopiuje odpowiedzi do karty pacjenta (LK-03).

**Wyjątki:**

- 3b. Pacjent nie wypełnił formularza – system wyświetla status „Niewypełniony”.

### Przypadek LK-07

**Identyfikator:** LK-07

**Nazwa:** Oznaczenie odbycia się wizyty

**Opis:** Lekarz oznacza, czy wizyta się odbyła, czy pacjent się nie stawił.

**Stan początkowy:** Lekarz jest zalogowany, termin wizyty już nadszedł.

**Stan końcowy:** Wizyta ma status „odbyta” lub „nieobecność pacjenta”.

**Aktorzy pierwszoplanowi:** Lekarz

**Aktorzy drugoplanowi:** Pacjent, system

**Podstawowy przebieg zdarzeń:**

1. Lekarz otwiera wizytę z listy.
2. Lekarz wybiera „Oznacz jako odbytą”.
3. System zmienia status wizyty i dodaje ją do historii pacjenta.
4. System umożliwia pacjentowi wystawienie opinii (PC-03).

**Alternatywny przebieg zdarzeń:**

- 2a. Lekarz wybiera „Pacjent się nie stawił”; system zapisuje nieobecność w historii pacjenta.

**Wyjątki:**

- 2b. Próba oznaczenia wizyty przed jej terminem – system blokuje akcję.

### Przypadek LK-08

**Identyfikator:** LK-08

**Nazwa:** Zalecenia i notatka po wizycie

**Opis:** Lekarz dodaje zalecenia dla pacjenta i prywatną notatkę po wizycie.

**Stan początkowy:** Lekarz jest zalogowany, wizyta ma status „odbyta”.

**Stan końcowy:** Zalecenia są widoczne dla pacjenta, a notatka tylko dla personelu medycznego.

**Aktorzy pierwszoplanowi:** Lekarz

**Aktorzy drugoplanowi:** Pacjent, system powiadomień

**Podstawowy przebieg zdarzeń:**

1. Lekarz otwiera odbytą wizytę.
2. Lekarz wpisuje zalecenia (np. leki, dieta, kolejna wizyta kontrolna).
3. Lekarz wpisuje notatkę wewnętrzną.
4. Lekarz zapisuje.
5. System zapisuje dane i powiadamia pacjenta o nowych zaleceniach.

**Alternatywny przebieg zdarzeń:**

- 2a. Lekarz proponuje termin wizyty kontrolnej, który pacjent może zarezerwować jednym kliknięciem.

**Wyjątki:**

- 4a. Puste pola – system nie zapisuje pustego wpisu.

### Przypadek LK-09

**Identyfikator:** LK-09

**Nazwa:** Wystawienie skierowania

**Opis:** Lekarz wystawia pacjentowi skierowanie na badania lub do specjalisty, jeśli jest konieczne.

**Stan początkowy:** Lekarz jest zalogowany, wizyta trwa lub się odbyła.

**Stan końcowy:** Skierowanie jest zapisane w karcie pacjenta, a pacjent otrzymał jego kod.

**Aktorzy pierwszoplanowi:** Lekarz

**Aktorzy drugoplanowi:** Pacjent, system P1 / e-skierowanie

**Podstawowy przebieg zdarzeń:**

1. Lekarz wybiera w wizycie „Wystaw skierowanie”.
2. Lekarz wybiera typ (badanie, specjalista, szpital) i podaje rozpoznanie oraz uzasadnienie.
3. Lekarz zatwierdza skierowanie.
4. System wysyła e-skierowanie i otrzymuje kod.
5. System zapisuje skierowanie w karcie pacjenta i przesyła pacjentowi kod.

**Alternatywny przebieg zdarzeń:**

- 5a. Skierowanie do specjalisty w tej samej klinice – system proponuje pacjentowi wolne terminy.

**Wyjątki:**

- 4a. System e-skierowania jest niedostępny – skierowanie zostaje zapisane jako oczekujące.

### Przypadek LK-10

**Identyfikator:** LK-10

**Nazwa:** Edycja własnego profilu

**Opis:** Lekarz zmienia zdjęcie, opis, doświadczenie i języki widoczne w swoim profilu publicznym.

**Stan początkowy:** Lekarz jest zalogowany.

**Stan końcowy:** Profil lekarza wyświetla nowe dane.

**Aktorzy pierwszoplanowi:** Lekarz

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. Lekarz otwiera „Mój profil”.
2. Lekarz wybiera „Edytuj”.
3. Lekarz zmienia zdjęcie, opis lub inne pola.
4. Lekarz zapisuje zmiany.
5. System waliduje i publikuje zmiany.

**Alternatywny przebieg zdarzeń:**

- 4a. Lekarz zmienia hasło lub dane kontaktowe w ustawieniach konta.

**Wyjątki:**

- 5a. Zdjęcie ma zły format lub rozmiar – system odrzuca plik.
- 3a. Lekarz próbuje zmienić numer PWZ lub specjalizację – te pola edytuje tylko admin kliniki.

## 4. Pacjent

Pacjent korzysta z publicznej strony kliniki i swojego konta, aby znaleźć lekarza, umówić wizytę i zarządzać swoimi danymi.

### Przypadek PC-01

**Identyfikator:** PC-01

**Nazwa:** Rejestracja / logowanie

**Opis:** Pacjent zakłada konto w systemie lub loguje się na istniejące.

**Stan początkowy:** Pacjent jest na stronie kliniki i nie jest zalogowany.

**Stan końcowy:** Pacjent ma aktywne konto i jest zalogowany.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** System, system e-mail

**Podstawowy przebieg zdarzeń:**

1. Pacjent wybiera „Zarejestruj się”.
2. System wyświetla formularz (imię, nazwisko, PESEL, e-mail, telefon, hasło, zgody RODO).
3. Pacjent wypełnia formularz i akceptuje regulamin.
4. System waliduje dane i tworzy nieaktywne konto.
5. System wysyła e-mail z linkiem aktywacyjnym.
6. Pacjent klika link, a system aktywuje konto i loguje pacjenta.

**Alternatywny przebieg zdarzeń:**

- 1a. Pacjent ma konto – wybiera „Zaloguj się”, podaje e-mail i hasło, system go loguje.
- 1b. Pacjent nie pamięta hasła – wybiera „Nie pamiętam hasła” i otrzymuje link resetujący.

**Wyjątki:**

- 4a. E-mail lub PESEL już istnieje – system proponuje logowanie.
- 4b. Hasło nie spełnia wymagań – system pokazuje wymagania.
- 1c. Kilka błędnych logowań z rzędu – system czasowo blokuje konto.

### Przypadek PC-02

**Identyfikator:** PC-02

**Nazwa:** Umówienie wizyty

**Opis:** Pacjent wybiera usługę, lekarza i wolny termin, a następnie rezerwuje wizytę.

**Stan początkowy:** Pacjent jest zalogowany, klinika jest aktywna.

**Stan końcowy:** Wizyta ma status „umówiona”, termin jest zajęty, pacjent dostał potwierdzenie.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** Lekarz, system powiadomień

**Podstawowy przebieg zdarzeń:**

1. Pacjent wybiera specjalizację lub usługę.
2. System pokazuje lekarzy i ich wolne terminy (PC-08).
3. Pacjent wybiera lekarza i termin.
4. System wyświetla podsumowanie (lekarz, data, usługa, cena).
5. Pacjent potwierdza rezerwację.
6. System rezerwuje termin i wysyła potwierdzenie z przypomnieniem o formularzu (PC-09).

**Alternatywny przebieg zdarzeń:**

- 1a. Pacjent zaczyna od profilu konkretnego lekarza (PC-04).
- 1b. Pacjent nie jest zalogowany – system przekierowuje do logowania (PC-01) i wraca do rezerwacji.

**Wyjątki:**

- 5a. Termin został zajęty w międzyczasie – system informuje i proponuje najbliższe wolne terminy.
- 2a. Brak wolnych terminów – system proponuje innego lekarza lub zapis na listę oczekujących.

### Przypadek PC-03

**Identyfikator:** PC-03

**Nazwa:** Dodanie opinii o lekarzu

**Opis:** Pacjent wystawia ocenę i opinię lekarzowi po odbytej wizycie.

**Stan początkowy:** Pacjent jest zalogowany i ma odbytą wizytę u tego lekarza bez wystawionej opinii.

**Stan końcowy:** Opinia czeka na moderację (AK-08) lub jest opublikowana.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** Admin kliniki, lekarz

**Podstawowy przebieg zdarzeń:**

1. Pacjent otwiera historię wizyt i wybiera „Dodaj opinię” przy odbytej wizycie.
2. System wyświetla formularz (ocena 1–5, treść, opcja anonimowości).
3. Pacjent wypełnia formularz i zatwierdza.
4. System zapisuje opinię i przekazuje ją do moderacji.

**Alternatywny przebieg zdarzeń:**

- 1a. Pacjent klika link z e-maila wysłanego po wizycie.
- 4a. Pacjent edytuje lub usuwa swoją opinię później.

**Wyjątki:**

- 1b. Pacjent już ocenił tę wizytę – system pozwala tylko na edycję.
- 3a. Treść jest za krótka lub zawiera zakazane słowa – system blokuje wysłanie.

### Przypadek PC-04

**Identyfikator:** PC-04

**Nazwa:** Przeglądanie lekarzy i ich opinii

**Opis:** Pacjent przegląda listę lekarzy, ich profile, opinie i godziny pracy.

**Stan początkowy:** Pacjent jest na stronie kliniki (zalogowany lub nie).

**Stan końcowy:** Pacjent widzi profil wybranego lekarza.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. Pacjent otwiera zakładkę „Lekarze”.
2. System wyświetla listę lekarzy ze zdjęciem, specjalizacją i średnią oceną.
3. Pacjent filtruje po specjalizacji, ocenie lub dostępności.
4. Pacjent wybiera lekarza.
5. System pokazuje profil: opis, usługi z cenami, godziny pracy, opinie.

**Alternatywny przebieg zdarzeń:**

- 5a. Pacjent przechodzi z profilu do rezerwacji (PC-02).

**Wyjątki:**

- 3a. Brak lekarzy dla filtrów – system wyświetla komunikat i proponuje zmianę filtrów.

### Przypadek PC-05

**Identyfikator:** PC-05

**Nazwa:** Korzystanie z asystenta AI

**Opis:** Pacjent zadaje pytania ogólnodostępnemu asystentowi AI, np. o usługi, wybór specjalisty czy obsługę strony.

**Stan początkowy:** Pacjent jest na stronie kliniki (zalogowany lub nie).

**Stan końcowy:** Pacjent otrzymał odpowiedź lub został skierowany do odpowiedniej funkcji.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** Asystent AI (usługa zewnętrzna), system

**Podstawowy przebieg zdarzeń:**

1. Pacjent otwiera okno asystenta AI.
2. System wyświetla powitanie i informację, że asystent nie zastępuje porady lekarskiej.
3. Pacjent wpisuje pytanie.
4. Asystent odpowiada na podstawie danych kliniki (usługi, ceny, lekarze, godziny).
5. Asystent proponuje akcję, np. „Umów wizytę u kardiologa”.

**Alternatywny przebieg zdarzeń:**

- 4c. Pytanie opisuje objawy – asystent przechodzi do przypadku PC-13.
- 5a. Pacjent klika proponowaną akcję i przechodzi do rezerwacji (PC-02).

**Wyjątki:**

- 4a. Pytanie opisuje stan nagły – asystent kieruje pod numer alarmowy 112.
- 4b. Usługa AI jest niedostępna – system wyświetla komunikat i dane kontaktowe kliniki.

### Przypadek PC-06

**Identyfikator:** PC-06

**Nazwa:** Obejrzenie tutorialu (przewodnik po stronie)

**Opis:** Pacjent przechodzi interaktywny przewodnik pokazujący najważniejsze funkcje strony.

**Stan początkowy:** Pacjent jest na stronie kliniki.

**Stan końcowy:** Pacjent ukończył lub pominął przewodnik, a system zapamiętał ten fakt.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. System proponuje przewodnik przy pierwszym logowaniu.
2. Pacjent wybiera „Rozpocznij”.
3. System podświetla kolejne elementy strony z opisem (wyszukiwanie lekarza, rezerwacja, historia, konto).
4. Pacjent przechodzi kroki przyciskiem „Dalej”.
5. System oznacza przewodnik jako ukończony.

**Alternatywny przebieg zdarzeń:**

- 2a. Pacjent wybiera „Pomiń”.
- 1a. Pacjent uruchamia przewodnik później z menu „Pomoc”.

**Wyjątki:**

- 3a. Element strony nie jest dostępny (np. na telefonie) – system pomija dany krok.

### Przypadek PC-07

**Identyfikator:** PC-07

**Nazwa:** Odwołanie / przełożenie wizyty

**Opis:** Pacjent odwołuje umówioną wizytę albo zmienia jej termin.

**Stan początkowy:** Pacjent jest zalogowany i ma wizytę o statusie „umówiona”.

**Stan końcowy:** Wizyta jest odwołana lub ma nowy termin, a stary termin jest zwolniony.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** Lekarz, system powiadomień

**Podstawowy przebieg zdarzeń:**

1. Pacjent otwiera „Moje wizyty” i wybiera wizytę.
2. Pacjent wybiera „Odwołaj”.
3. System prosi o potwierdzenie i opcjonalny powód.
4. Pacjent potwierdza.
5. System odwołuje wizytę, zwalnia termin i powiadamia lekarza.

**Alternatywny przebieg zdarzeń:**

- 2a. Pacjent wybiera „Przełóż”; system pokazuje wolne terminy tego lekarza, pacjent wybiera nowy, a system przenosi wizytę.

**Wyjątki:**

- 2b. Do wizyty zostało mniej niż 24 godziny – system blokuje zmianę online i podaje telefon kliniki.
- 2c. Brak wolnych terminów przy przełożeniu – system proponuje innego lekarza.

### Przypadek PC-08

**Identyfikator:** PC-08

**Nazwa:** Sprawdzenie wolnych terminów

**Opis:** Pacjent przegląda wolne terminy lekarzy w kalendarzu.

**Stan początkowy:** Pacjent jest na stronie kliniki (zalogowany lub nie).

**Stan końcowy:** Pacjent widzi wolne terminy dla wybranych kryteriów.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. Pacjent otwiera „Wolne terminy”.
2. Pacjent wybiera specjalizację lub usługę, opcjonalnie lekarza i zakres dat.
3. System wylicza wolne terminy na podstawie grafików i umówionych wizyt.
4. System wyświetla terminy w kalendarzu, od najbliższego.

**Alternatywny przebieg zdarzeń:**

- 4a. Pacjent klika termin i przechodzi do rezerwacji (PC-02).

**Wyjątki:**

- 4b. Brak wolnych terminów w zakresie – system pokazuje pierwszy wolny termin poza nim.

### Przypadek PC-09

**Identyfikator:** PC-09

**Nazwa:** Wypełnienie formularza przed wizytą

**Opis:** Pacjent wypełnia formularz przygotowany przez klinikę przed wizytą.

**Stan początkowy:** Pacjent jest zalogowany i ma umówioną wizytę z przypisanym formularzem.

**Stan końcowy:** Formularz ma status „wypełniony” i jest widoczny dla lekarza (LK-06).

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** Lekarz, system

**Podstawowy przebieg zdarzeń:**

1. Pacjent otwiera wizytę lub link z przypomnienia.
2. System wyświetla formularz.
3. Pacjent wypełnia pola.
4. Pacjent wysyła formularz.
5. System waliduje i zapisuje odpowiedzi przy wizycie.

**Alternatywny przebieg zdarzeń:**

- 4a. Pacjent zapisuje wersję roboczą i kończy później.
- 4b. Pacjent poprawia odpowiedzi przed wizytą.

**Wyjątki:**

- 5a. Nie wypełniono pól wymaganych – system wskazuje brakujące pola.
- 1a. Wizyta już się odbyła – formularz jest tylko do odczytu.

### Przypadek PC-10

**Identyfikator:** PC-10

**Nazwa:** Historia wizyt

**Opis:** Pacjent przegląda swoje przeszłe i przyszłe wizyty wraz z zaleceniami, receptami i skierowaniami.

**Stan początkowy:** Pacjent jest zalogowany.

**Stan końcowy:** Pacjent widzi listę wizyt i szczegóły wybranej wizyty.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** System

**Podstawowy przebieg zdarzeń:**

1. Pacjent otwiera „Historia wizyt”.
2. System wyświetla wizyty (data, lekarz, usługa, status).
3. Pacjent wybiera wizytę.
4. System pokazuje szczegóły: zalecenia, kody recept i skierowań.

**Alternatywny przebieg zdarzeń:**

- 4a. Pacjent pobiera podsumowanie wizyty jako PDF.
- 4b. Pacjent dodaje opinię (PC-03) lub umawia wizytę kontrolną (PC-02).

**Wyjątki:**

- 2a. Brak wizyt – system wyświetla komunikat i przycisk „Umów wizytę”.

### Przypadek PC-11

**Identyfikator:** PC-11

**Nazwa:** Zarządzanie kontem

**Opis:** Pacjent zmienia swoje dane, hasło, zgody i ustawienia powiadomień albo usuwa konto.

**Stan początkowy:** Pacjent jest zalogowany.

**Stan końcowy:** Zmiany w koncie są zapisane albo konto jest usunięte.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** System, system e-mail

**Podstawowy przebieg zdarzeń:**

1. Pacjent otwiera „Moje konto”.
2. System wyświetla dane i ustawienia.
3. Pacjent zmienia dane (telefon, adres, e-mail) lub ustawienia powiadomień.
4. Pacjent zapisuje zmiany.
5. System waliduje i zapisuje zmiany.

**Alternatywny przebieg zdarzeń:**

- 3a. Pacjent zmienia hasło, podając obecne i nowe.
- 3b. Pacjent zmienia e-mail – system wysyła link potwierdzający na nowy adres.
- 3c. Pacjent wybiera „Usuń konto” – system prosi o potwierdzenie hasłem i usuwa dane osobowe, zachowując dokumentację medyczną wymaganą prawem.

**Wyjątki:**

- 5a. Błędne obecne hasło – system nie zmienia hasła.
- 3d. Pacjent ma przyszłe wizyty przy usuwaniu konta – system wymaga ich odwołania.

### Przypadek PC-12

**Identyfikator:** PC-12

**Nazwa:** Zapis na listę oczekujących i obsługa zwolnionego terminu

**Opis:** Pacjent zapisuje się na powiadomienie o wolnym terminie u wybranego lekarza lub w danej specjalizacji. Gdy termin się zwolni, system proponuje go pacjentowi. Pacjent, który ma już umówioną późniejszą wizytę, może ją przenieść na wcześniejszy termin.

**Stan początkowy:** Pacjent jest zalogowany. Brakuje odpowiedniego wolnego terminu (PC-02, wyjątek 2a) albo pacjent ma umówioną wizytę i chce wcześniejszą.

**Stan końcowy:** Pacjent ma aktywny wpis na liście oczekujących. Po zwolnieniu się terminu ma umówioną wizytę w nowym terminie (stary termin zwolniony), a wpis ma status „zrealizowany”.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** System, system powiadomień, lekarz (informowany o nowej wizycie), pacjent zwalniający termin

**Podstawowy przebieg zdarzeń:**

*Część A – zapis*

1. Pacjent, nie znajdując terminu (PC-02 / PC-08), wybiera „Powiadom mnie o wolnym terminie”.
2. System wyświetla formularz: usługa lub specjalizacja, lekarz (lub „dowolny”), zakres dat, preferowane pory dnia, kanały powiadomień.
3. Pacjent zatwierdza formularz.
4. System zapisuje wpis ze statusem „aktywny” i wyświetla potwierdzenie.

*Część B – obsługa zwolnionego terminu*

5. Termin zwalnia się (odwołanie wizyty w PC-07 albo dodanie godzin w grafiku w AK-06 / LK-05).
6. System wyszukuje aktywne wpisy pasujące do terminu i wybiera pierwszy według kolejności zapisu.
7. System tymczasowo blokuje termin dla tego pacjenta (domyślnie 30 minut, ustawienie kliniki) i wysyła powiadomienie z linkiem „Zarezerwuj”.
8. Pacjent otwiera link i potwierdza rezerwację.
9. System zmienia status wizyty na „umówiona”, wpis na „zrealizowany” i wysyła potwierdzenie jak w PC-02 (krok 6).

**Alternatywny przebieg zdarzeń:**

- 1a. Pacjent ma już umówioną wizytę i wybiera „Powiadom o wcześniejszym terminie”. Wpis jest powiązany z tą wizytą.
- 1b. Pacjent w „Moje oczekiwania” przegląda i usuwa swoje wpisy.
- 6a. Brak pasujących wpisów – termin wraca do puli wolnych (PC-08).
- 8a. Pacjent odrzuca propozycję – system proponuje termin kolejnej osobie, a wpis pacjenta pozostaje aktywny.
- 8b. Pacjent nie odpowiada w czasie blokady – propozycja wygasa, termin przechodzi do kolejnej osoby, wpis pozostaje aktywny.
- 9a. Dla wpisu powiązanego z wizytą system w jednej transakcji rezerwuje nowy termin i zwalnia stary. Zwolniony termin uruchamia obsługę od kroku 6 (kolejny pacjent).

**Wyjątki:**

- 4a. Pacjent ma już wpis o tych samych kryteriach lub przekroczył limit wpisów (np. 5) – system informuje i nie zapisuje.
- 4b. Wpis wygasa automatycznie po upływie wybranego zakresu dat, a pacjent dostaje o tym informację.
- 6b. Termin koliduje z inną wizytą pacjenta albo jest bliższy niż minimalny próg rezerwacji online – system pomija ten wpis.
- 7a. Błąd wysyłki SMS – system wysyła propozycję e-mailem i w aplikacji.
- 8c. Blokada terminu wygasła i termin zajął ktoś inny – system informuje pacjenta, wpis pozostaje aktywny.

### Przypadek PC-13

**Identyfikator:** PC-13

**Nazwa:** Dobór specjalisty na podstawie objawów

**Opis:** Pacjent opisuje dolegliwości własnymi słowami. Asystent AI sugeruje, do jakiej specjalizacji z oferty kliniki warto się zapisać, ocenia pilność i kieruje do rezerwacji. Asystent nie stawia diagnozy.

**Stan początkowy:** Pacjent jest w oknie asystenta AI (zalogowany lub nie).

**Stan końcowy:** Pacjent otrzymał sugestię (specjalizacje, pilność, dostępni lekarze) albo został skierowany pod numer 112 lub do kontaktu z kliniką.

**Aktorzy pierwszoplanowi:** Pacjent

**Aktorzy drugoplanowi:** Serwis AI, system (backend), model językowy (usługa zewnętrzna)

**Podstawowy przebieg zdarzeń:**

1. Pacjent opisuje objawy w czacie lub wybiera „Pomóż mi wybrać specjalistę”.
2. System wyświetla informację, że sugestia nie jest diagnozą ani poradą lekarską, i prosi o akceptację.
3. Pacjent akceptuje i opisuje objawy.
4. System sprawdza treść pod kątem sygnałów alarmowych (reguły).
5. Serwis AI analizuje opis i w razie potrzeby zadaje do 3 pytań doprecyzowujących (czas trwania, nasilenie, wiek).
6. Pacjent odpowiada.
7. Serwis AI zwraca wynik: 1–3 specjalizacje z listy kliniki, poziom pilności i krótkie uzasadnienie.
8. System sprawdza, czy zwrócone specjalizacje istnieją w klinice, i dołącza lekarzy z najbliższymi wolnymi terminami (PC-08).
9. Pacjent wybiera „Umów wizytę” i przechodzi do PC-02 z wybraną specjalizacją.

**Alternatywny przebieg zdarzeń:**

- 7a. Wynik jest niepewny – asystent sugeruje lekarza rodzinnego lub internistę, jeśli klinika taką specjalizację ma.
- 9a. Pacjent zgadza się dołączyć opis objawów do formularza przed wizytą (PC-09) – wymaga osobnej zgody.
- 9b. Pacjent nie jest zalogowany – system przekierowuje do PC-01, a potem wraca do rezerwacji.

**Wyjątki:**

- 3a. Wiadomość jest nie na temat lub próbuje obejść zasady asystenta – asystent odmawia i wraca do tematu.
- 4a. Wykryto sygnały stanu nagłego – asystent przerywa i wyświetla komunikat o numerze 112, bez sugerowania specjalizacji.
- 5a. Opis nadal jest zbyt ogólny po 3 pytaniach – asystent kieruje do kontaktu z kliniką lub do lekarza rodzinnego.
- 7b. Serwis AI jest niedostępny – system wyświetla komunikat i umożliwia ręczny wybór specjalizacji.
- 8a. Klinika nie ma pasującej specjalizacji – system informuje i podaje dane kontaktowe kliniki.
