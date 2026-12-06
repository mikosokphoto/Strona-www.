# -*- coding: utf-8 -*-
# Teksty strony aplikacji BLS AED (tylko polski i angielski) oraz wspólne napisy zakładek.
from content import COMPANY, NIP, STREET, CITY, M

BLS_LANGS = ["pl", "en"]
PLAY_URL = "https://play.google.com/store/apps/details?id=pl.blsaed.app"

# Link do ogólnej polityki prywatności strony (tylko w stopce)
SITE_PRIV = {"pl": "Prywatność strony", "en": "Website privacy", "de": "Datenschutz (Website)",
             "es": "Privacidad del sitio", "fr": "Confidentialité du site", "uk": "Конфіденційність сайту",
             "pt": "Privacidade do site", "it": "Privacy del sito", "tr": "Site gizliliği"}

# Zakładki wewnątrz części każdej aplikacji
TAB_ABOUT = {"pl": "Opis aplikacji", "en": "About the app", "de": "Über die App", "es": "Sobre la aplicación",
             "fr": "À propos de l’application", "uk": "Про застосунок", "pt": "Sobre o aplicativo",
             "it": "Informazioni sull’app", "tr": "Uygulama hakkında"}
TAB_PRIV = {"pl": "Polityka prywatności", "en": "Privacy policy", "de": "Datenschutz", "es": "Privacidad",
            "fr": "Confidentialité", "uk": "Конфіденційність", "pt": "Privacidade", "it": "Privacy", "tr": "Gizlilik"}
TABS_ARIA = {"pl": "Sekcje aplikacji", "en": "App sections", "de": "App-Bereiche", "es": "Secciones de la aplicación",
             "fr": "Sections de l’application", "uk": "Розділи застосунку", "pt": "Seções do aplicativo",
             "it": "Sezioni dell’app", "tr": "Uygulama bölümleri"}

# Zdanie dopisywane do punktu 5 ogólnej polityki prywatności (link wstawia build.py)
GENERAL_NOTE = {
    "pl": "Aplikacja BLS AED ma własną, szczegółową {link}.",
    "en": "The BLS AED app has its own detailed {link}.",
    "de": "Die App BLS AED hat eine eigene, ausführliche {link} (auf Englisch).",
    "es": "La aplicación BLS AED tiene su propia {link} detallada (en inglés).",
    "fr": "L’application BLS AED dispose de sa propre {link} détaillée (en anglais).",
    "uk": "Застосунок BLS AED має власну детальну {link} (англійською).",
    "pt": "O aplicativo BLS AED tem sua própria {link} detalhada (em inglês).",
    "it": "L’app BLS AED ha una propria {link} dettagliata (in inglese).",
    "tr": "BLS AED uygulamasının kendi ayrıntılı {link} vardır (İngilizce).",
}
GENERAL_LINK_TEXT = {"pl": "politykę prywatności", "en": "privacy policy", "de": "Datenschutzerklärung",
                     "es": "política de privacidad", "fr": "politique de confidentialité",
                     "uk": "політику конфіденційності", "pt": "política de privacidade",
                     "it": "informativa sulla privacy", "tr": "gizlilik politikası"}

GOOGLE_PRIV = '<a href="https://policies.google.com/privacy">'
OSMF_PRIV = '<a href="https://osmfoundation.org/wiki/Privacy_Policy">'
BPRIV = 'href="bls-aed-prywatnosc.html"'

B = {}

# ---------------------------------------------------------------- POLSKI
B["pl"] = dict(
    tagline="Podstawowe zabiegi resuscytacyjne i AED",
    play_soon="Wkrótce w Google Play",
    qr_caption="Zeskanuj telefonem, aby otworzyć aplikację w Google Play. Link zadziała po publikacji.",
    qr_alt="Kod QR do aplikacji BLS AED w Google Play",
    icon_alt="Ikona aplikacji BLS AED",
    shots_h="Zrzuty ekranu",
    video_h="Film: metronom RKO",
    film_tab="Film", film_title="Film: metronom RKO – BLS AED", film_desc="Film pokazujący metronom RKO w aplikacji BLS AED.",
    film_link="Otwórz film w osobnym oknie (MP4, 2,5 MB)",
    video_caption="Prowadzenie RKO z metronomem, także przy wygaszonym ekranie (aplikacja w wersji angielskiej, bez dźwięku).",
    shots=[("zrzut-mapa.jpg", "Znajdź AED: mapa najbliższych defibrylatorów"),
           ("zrzut-aed.jpg", "Informacje o AED: miejsce, godziny, nawigacja i kod QR")],
    title="BLS AED – MikoSokPhoto",
    desc="BLS AED – aplikacja na Androida: prowadzenie RKO z metronomem, mapa AED w całej Europie, ekran 112 z lokalizacją i poradnik pierwszej pomocy.",
    lead="Aplikacja na Androida dla osób udzielających pierwszej pomocy: RKO z metronomem, najbliższe AED w całej Europie, ekran 112 z Twoją lokalizacją i poradnik pierwszej pomocy.",
    notice="<strong>W nagłym wypadku zawsze dzwoń pod 112.</strong> Aplikacja jest pomocą i materiałem szkoleniowym. Nie jest wyrobem medycznym i nie zastępuje szkolenia z pierwszej pomocy ani poleceń dyspozytora. Dane o AED pochodzą z OpenStreetMap i mogą być niepełne lub nieaktualne.",
    sections=[
        ("Do czego służy", [
            "BLS AED prowadzi krok po kroku przez resuscytację krążeniowo-oddechową (RKO) zgodnie z wytycznymi ERC 2025, pomaga szybko znaleźć najbliższy defibrylator AED i podać służbom dokładne miejsce zdarzenia. Zawiera też poradnik pierwszej pomocy, przydatny do nauki i powtórki."]),
        ("Co potrafi", [
            ("RKO z metronomem", "prowadzenie krok po kroku, tempo uciśnięć i czas cyklu. Dorosły 30:2, dziecko 15:2 lub 30:2. Metronom działa także przy wygaszonym ekranie."),
            ("Znajdź AED", "mapa i lista najbliższych AED z adresem, godzinami dostępu, piętrem i opisem. Baza ok. 159 tys. AED z całej Europy jest wbudowana w aplikację i działa bez internetu. „Nawiguj” otwiera trasę pieszą w aplikacji Google Maps."),
            ("Wezwij pomoc (112)", "szybkie połączenie z 112 oraz Twoje współrzędne GPS i przybliżony adres na ekranie, żeby łatwo podać je dyspozytorowi."),
            ("Poradnik pierwszej pomocy", "38 tematów z ilustracjami, m.in. RKO dziecka i niemowlęcia, AED u dzieci, zadławienie, oraz lista telefonów wsparcia z krajów Europy."),
            ("Języki", "polski i angielski.")]),
        ("Prywatność", [
            f"Bez konta, bez reklam i bez analityki. Lokalizacja jest używana tylko na urządzeniu i nie jest zapisywana. Do odświeżenia bazy AED w promieniu 10 km i do wyświetlenia mapy aplikacja łączy się z serwerami OpenStreetMap (Overpass) i Google. Szczegóły: <a {BPRIV}>polityka prywatności BLS AED</a>."]),
        ("Dla kogo", [
            "Dla każdego, kto może znaleźć się w sytuacji nagłego zatrzymania krążenia: świadków zdarzenia, uczestników i instruktorów kursów pierwszej pomocy, ratowników. Aplikacja nie jest przeznaczona dla dzieci."]),
        ("Dostępność", [
            "Android 7.0 lub nowszy, telefony i tablety. Wkrótce w Google Play. Ekrany „Zadzwoń po pomoc (112)” i „Znajdź AED” są zawsze bezpłatne; BLS i poradnik pierwszej pomocy wymagają subskrypcji w Google Play."]),
    ],
    p_title="Polityka prywatności – BLS AED",
    p_desc="Polityka prywatności aplikacji BLS AED (pl.blsaed.app).",
    p_h1="Polityka prywatności — BLS AED",
    p_version="Wersja z 6 grudnia 2026 · aplikacja na Androida",
    p=[
        ("1. Kto odpowiada za dane", f"Administratorem danych jest Mikołaj Sokołowski, prowadzący działalność gospodarczą pod firmą Mikołaj Sokołowski MikoSokPhoto, ul. Meissnera 6/76, 31-457 Kraków, NIP 8641840005. Kontakt w sprawach prywatności: {M}."),
        ("2. W skrócie", "BLS AED nie wymaga konta, nie zawiera reklam, analityki ani narzędzi śledzących. Wydawca nie otrzymuje od aplikacji żadnych danych: ani Twojej lokalizacji, ani danych o zdrowiu, ani informacji o tym, jak korzystasz z aplikacji. Większość funkcji działa bez internetu. Z internetu aplikacja korzysta tylko w sytuacjach opisanych w punktach 4–7, łącząc się bezpośrednio z serwerami OpenStreetMap i Google."),
        ("3. Lokalizacja", "Aplikacja prosi o dostęp do lokalizacji (dokładnej lub przybliżonej). Używa jej tylko wtedy, gdy jest otwarta, na ekranach „Znajdź AED” i „Wezwij pomoc”: żeby pokazać Twoje położenie na mapie, policzyć odległość do najbliższych AED i wyświetlić współrzędne do podania dyspozytorowi. Aplikacja nie śledzi lokalizacji w tle i nie zapisuje jej historii. Możesz odmówić dostępu lub cofnąć go w ustawieniach Androida; wtedy funkcje oparte na lokalizacji nie zadziałają, a pozostałe tak."),
        ("4. Odświeżanie bazy AED (OpenStreetMap)", "Baza AED całego świata jest wbudowana w aplikację i aktualizowana razem z nią (zwykle raz w miesiącu). Dodatkowo, gdy otwierasz „Znajdź AED” i telefon zna Twoje aktualne położenie, a także po naciśnięciu „Odśwież bazę”, aplikacja pobiera AED w promieniu 10 km. Wysyła wtedy do publicznego serwera Overpass API zapytanie zawierające współrzędne Twojego położenia (środek okręgu 10 km). Serwer, jak przy każdym połączeniu z internetem, widzi też adres IP urządzenia. Używane serwery: overpass-api.de (prowadzony przez stowarzyszenie FOSSGIS e.V., Niemcy) oraz zapasowo overpass.private.coffee. Zapytanie nie zawiera Twojego imienia, numeru telefonu ani identyfikatora urządzenia. Pobrane AED są zapisywane tylko w telefonie. Dane o AED pochodzą z OpenStreetMap (© współtwórcy OpenStreetMap, licencja ODbL); zasady prywatności projektu: <a href=\"https://osmfoundation.org/wiki/Privacy_Policy\">polityka prywatności OpenStreetMap Foundation</a>."),
        ("5. Mapa i przybliżony adres (Google)", "Mapa na ekranach „Znajdź AED” i „Wezwij pomoc” jest wyświetlana przez usługę Google Maps (Maps SDK for Android) i usługi Google Play. Przy wczytywaniu mapy Google otrzymuje dane techniczne, np. adres IP, informacje o urządzeniu i oglądany obszar mapy. Na ekranie „Wezwij pomoc” aplikacja zamienia Twoje współrzędne na przybliżony adres za pomocą systemowej usługi adresów Androida, którą na większości telefonów świadczy Google; współrzędne są wtedy wysyłane do tej usługi. Dane te przetwarza Google (Google Ireland Limited, a poza Europą Google LLC) <a href=\"https://policies.google.com/privacy\">zgodnie z polityką prywatności Google</a>. Google może przekazywać dane do USA na podstawie unijnych mechanizmów ochrony danych (m.in. EU-U.S. Data Privacy Framework)."),
        ("6. Nawigacja, linki i telefon alarmowy", "„Nawiguj” otwiera aplikację Google Maps z trasą do wybranego AED. Linki do źródeł (np. ERC, OpenStreetMap) otwierają się w przeglądarce. Od tej chwili obowiązują zasady prywatności tamtej aplikacji lub strony. Przycisk „Pomoc” otwiera systemową aplikację telefonu z wpisanym numerem alarmowym (112 lub inny, wybrany w menu albo automatycznie według kraju sieci komórkowej); połączenie wykonujesz Ty, a aplikacja go nie nagrywa."),
        ("7. Subskrypcja (Google Play)", "Ekrany „Wezwij pomoc” i „Znajdź AED” są zawsze bezpłatne. BLS i poradnik pierwszej pomocy wymagają subskrypcji kupionej w Google Play. Płatność, dane karty i odnawianie obsługuje Google (Google Ireland Limited) <a href=\"https://policies.google.com/privacy\">zgodnie z polityką prywatności Google</a>. Aplikacja pyta usługę Google Play w telefonie, czy subskrypcja jest aktywna, i zapisuje tę informację w telefonie, żeby BLS działał także bez internetu. Wydawca nie otrzymuje danych karty; od Google dostaje tylko informacje potrzebne do rozliczeń (np. numer zamówienia, kraj, kwotę). Subskrypcję anulujesz w Google Play → Płatności i subskrypcje."),
        ("8. Udostępnianie położenia", "Aplikacja niczego nie udostępnia sama. Przycisk kopiowania na ekranie „Wezwij pomoc” kopiuje Twoje współrzędne i przybliżony adres do schowka, tylko gdy go naciśniesz; co dalej z nimi zrobisz, decydujesz Ty. Kod QR przy AED zawiera link Google Maps z położeniem tego AED (nie Twoim), żeby inna osoba mogła go zeskanować."),
        ("9. Co zostaje w telefonie", "W pamięci aplikacji zapisywane są tylko: ustawienia (język, motyw, rozmiar tekstu, wybrany numer alarmowy, informacja, czy pytano już o powiadomienia), ostatnio rozpoznany kraj sieci komórkowej (np. „PL”, żeby dobrać numer alarmowy także bez zasięgu), baza AED, informacja o aktywnej subskrypcji oraz stan trwającego przypadku RKO. Jeśli aplikacja nie uruchomi się z powodu błędu, zapisuje w telefonie raport techniczny (wersja aplikacji i Androida, model telefonu, opis błędu) i pokazuje go na ekranie; nie jest on nigdzie wysyłany automatycznie, możesz go sam skopiować. Stan przypadku RKO (etap, czas, tempo i proporcja uciśnięć) jest zapisywany tylko po to, żeby można go było kontynuować, gdy Android zamknie aplikację w trakcie pomocy; nie zawiera danych poszkodowanego ani lokalizacji, nie jest nigdzie wysyłany i jest usuwany po zakończeniu lub zresetowaniu przypadku (a starszy niż 2 godziny nie jest już proponowany). Dane aplikacji nie trafiają do kopii zapasowej Androida. Odinstalowanie aplikacji lub wyczyszczenie jej danych usuwa je trwale."),
        ("10. Uprawnienia", "Lokalizacja – opisana w punkcie 3. Internet – odświeżanie bazy AED i mapa. Powiadomienia i usługa na pierwszym planie – żeby metronom RKO działał także przy wygaszonym ekranie lub po przejściu do innej aplikacji (widać wtedy powiadomienie). Blokada uśpienia – żeby ekran nie gasł podczas RKO."),
        ("11. Podstawa prawna", "Sprawdzanie i obsługa subskrypcji (punkt 7) są potrzebne do wykonania umowy (art. 6 ust. 1 lit. b RODO). Połączenia opisane w punktach 4 i 5 są potrzebne, żeby aplikacja działała tak, jak tego oczekujesz: pokazywała aktualne AED w Twojej okolicy, mapę i przybliżony adres. Podstawą jest prawnie uzasadniony interes (art. 6 ust. 1 lit. f RODO) w zapewnieniu tych funkcji oraz zgoda na dostęp do lokalizacji, którą udzielasz i cofasz w ustawieniach Androida."),
        ("12. Dzieci", "Aplikacja nie jest skierowana do dzieci i nie zbiera świadomie ich danych."),
        ("13. Twoje prawa", f"Masz prawo do dostępu do danych, ich sprostowania, usunięcia, ograniczenia przetwarzania, przenoszenia oraz sprzeciwu. Ponieważ wydawca nie otrzymuje danych z aplikacji, w sprawie danych przetwarzanych przez serwery OpenStreetMap i Google zwracaj się także bezpośrednio do tych podmiotów. Możesz wnieść skargę do Prezesa Urzędu Ochrony Danych Osobowych (ul. Stawki 2, 00-193 Warszawa) lub organu nadzorczego w swoim kraju. Pytania: {M}."),
        ("14. Zmiany", "Nowa wersja polityki pojawi się pod tym adresem, wraz z datą."),
    ],
    publisher="Wydawca", contact="kontakt",
)

# ---------------------------------------------------------------- ENGLISH
B["en"] = dict(
    tagline="Basic life support and AED",
    play_soon="Coming soon to Google Play",
    qr_caption="Scan with your phone to open the app in Google Play. The link will work once the app is published.",
    qr_alt="QR code for the BLS AED app in Google Play",
    icon_alt="BLS AED app icon",
    shots_h="Screenshots",
    video_h="Video: CPR metronome",
    film_tab="Video", film_title="Video: CPR metronome – BLS AED", film_desc="Video showing the CPR metronome in the BLS AED app.",
    film_link="Open the video on its own (MP4, 2.5 MB)",
    video_caption="Guided CPR with the metronome, which keeps running with the screen off (no sound).",
    shots=[("zrzut-mapa.jpg", "Find AED: map of the nearest defibrillators"),
           ("zrzut-aed.jpg", "AED details: location, hours, navigation and QR code")],
    title="BLS AED – MikoSokPhoto",
    desc="BLS AED – Android app: guided CPR with a metronome, AED map for all of Europe, 112 screen with your location and a first aid guide.",
    lead="An Android app for people giving first aid: guided CPR with a metronome, the nearest AEDs across Europe, a 112 screen with your location and a first aid guide.",
    notice="<strong>In an emergency, always call 112.</strong> The app is an aid and training material. It is not a medical device and does not replace first aid training or the instructions of the emergency dispatcher. AED data comes from OpenStreetMap and may be incomplete or out of date.",
    sections=[
        ("What it is for", [
            "BLS AED guides you step by step through cardiopulmonary resuscitation (CPR) according to the ERC 2025 guidelines, helps you quickly find the nearest AED (defibrillator) and give the emergency services your exact location. It also includes a first aid guide for learning and revision."]),
        ("What it does", [
            ("CPR with a metronome", "step-by-step guidance, compression rate and cycle time. Adult 30:2, child 15:2 or 30:2. The metronome keeps working with the screen off."),
            ("Find AED", "map and list of the nearest AEDs with address, opening hours, floor and description. A database of about 159,000 AEDs across Europe is built into the app and works offline. “Navigate” opens a walking route in the Google Maps app."),
            ("Call for help (112)", "quick call to 112 plus your GPS coordinates and approximate address on screen, so you can easily give them to the dispatcher."),
            ("First aid guide", "38 illustrated topics, including CPR for children and infants, AED use in children and choking, plus a list of support helplines across Europe. Legal topics describe Polish law."),
            ("Languages", "Polish and English.")]),
        ("Privacy", [
            f"No account, no ads, no analytics. Your location is used only on the device and is not stored. To refresh the AED database within 10 km and to show the map, the app connects to OpenStreetMap (Overpass) and Google servers. Details: <a {BPRIV}>BLS AED privacy policy</a>."]),
        ("Who it is for", [
            "Anyone who may witness a cardiac arrest: bystanders, first aid course participants and instructors, rescuers. The app is not intended for children."]),
        ("Availability", [
            "Android 7.0 or newer, phones and tablets. Coming soon to Google Play. The \"Call for help (112)\" and \"Find AED\" screens are always free; BLS and the first aid guide require a subscription in Google Play."]),
    ],
    p_title="Privacy policy – BLS AED",
    p_desc="Privacy policy of the BLS AED app (pl.blsaed.app).",
    p_h1="Privacy policy — BLS AED",
    p_version="Version of 6 December 2026 · Android app",
    p=[
        ("1. Who is responsible", f"The data controller is Mikołaj Sokołowski, trading as Mikołaj Sokołowski MikoSokPhoto, ul. Meissnera 6/76, 31-457 Kraków, Poland, tax ID (NIP) 8641840005. Privacy contact: {M}."),
        ("2. In short", "BLS AED requires no account and contains no ads, analytics or tracking tools. The publisher receives no data from the app: not your location, not health data, and no information about how you use the app. Most features work offline. The app uses the internet only in the situations described in sections 4–7, connecting directly to OpenStreetMap and Google servers."),
        ("3. Location", "The app asks for access to your location (precise or approximate). It uses it only while it is open, on the “Find AED” and “Call for help” screens: to show your position on the map, calculate the distance to the nearest AEDs and display coordinates to give to the dispatcher. The app does not track your location in the background and does not keep a location history. You can refuse or withdraw access in Android settings; location-based features will then not work, but the rest will."),
        ("4. Refreshing the AED database (OpenStreetMap)", "An AED database for the whole world is built into the app and updated with it (usually once a month). In addition, when you open “Find AED” and the phone knows your current position, and when you press “Refresh database”, the app downloads the AEDs within 10 km. To do this it sends a request containing the coordinates of your position (the centre of the 10 km circle) to a public Overpass API server. As with any internet connection, the server also sees your device’s IP address. Servers used: overpass-api.de (run by FOSSGIS e.V., Germany) and, as a backup, overpass.private.coffee. The request does not include your name, phone number or any device identifier. Downloaded AEDs are stored only on your phone. AED data comes from OpenStreetMap (© OpenStreetMap contributors, ODbL licence); <a href=\"https://osmfoundation.org/wiki/Privacy_Policy\">see the OpenStreetMap Foundation privacy policy</a>."),
        ("5. Map and approximate address (Google)", "The map on the “Find AED” and “Call for help” screens is shown by Google Maps (Maps SDK for Android) and Google Play services. When the map loads, Google receives technical data such as your IP address, device information and the map area being viewed. On the “Call for help” screen, the app turns your coordinates into an approximate address using Android’s system address service, which on most phones is provided by Google; your coordinates are sent to that service. This data is processed by Google (Google Ireland Limited, and Google LLC outside Europe) <a href=\"https://policies.google.com/privacy\">under the Google Privacy Policy</a>. Google may transfer data to the USA under EU data protection mechanisms (including the EU-U.S. Data Privacy Framework)."),
        ("6. Navigation, links and emergency calls", "“Navigate” opens the Google Maps app with a route to the chosen AED. Links to sources (e.g. ERC, OpenStreetMap) open in your browser. From then on, the privacy rules of that app or website apply. The “Help” button opens your phone app with the emergency number filled in (112 or another number, chosen in the menu or automatically from the country of the mobile network); you make the call, and the app does not record it."),
        ("7. Subscription (Google Play)", "The \"Call for help\" and \"Find AED\" screens are always free. BLS and the first aid guide require a subscription bought in Google Play. Payment, card details and renewals are handled by Google (Google Ireland Limited) <a href=\"https://policies.google.com/privacy\">under the Google Privacy Policy</a>. The app asks the Google Play service on your phone whether the subscription is active and stores that answer on the phone, so BLS also works offline. The publisher never receives your card details; Google passes on only what is needed for accounting (e.g. order number, country, amount). You can cancel the subscription in Google Play → Payments & subscriptions."),
        ("8. Sharing your position", "The app never shares anything on its own. The copy button on the “Call for help” screen copies your coordinates and approximate address to the clipboard only when you press it; what you do with them is up to you. The QR code shown for an AED contains a Google Maps link to that AED’s location (not yours), so another person can scan it."),
        ("9. What stays on your phone", "The app stores only: settings (language, theme, text size, the chosen emergency number, whether you have been asked about notifications), the last recognised country of the mobile network (e.g. “PL”, so the right emergency number is known even without signal), the AED database, whether your subscription is active, and the state of a CPR case in progress. If the app fails to start because of an error, it saves a technical report on the phone (app and Android version, phone model, error description) and shows it on screen; it is never sent automatically, but you can copy it yourself. The state of a CPR case (stage, time, rate and compression ratio) is saved only so that it can be continued if Android closes the app while you are helping; it contains no data about the casualty and no location, is never sent anywhere and is deleted when you end or reset the case (a case older than 2 hours is no longer offered). App data is not included in Android backups. Uninstalling the app or clearing its data deletes it permanently."),
        ("10. Permissions", "Location – see section 3. Internet – refreshing the AED database and the map. Notifications and foreground service – so the CPR metronome keeps working with the screen off or when you switch to another app (a notification is shown). Wake lock – so the screen stays on during CPR."),
        ("11. Legal basis", "Checking and managing the subscription (section 7) is necessary to perform the contract (Article 6(1)(b) GDPR). The connections described in sections 4 and 5 are needed for the app to work as you expect: to show up-to-date AEDs near you, the map and an approximate address. The legal basis is legitimate interest (Article 6(1)(f) GDPR) in providing these features, together with your permission for location access, which you grant and withdraw in Android settings."),
        ("12. Children", "The app is not directed at children and does not knowingly collect their data."),
        ("13. Your rights", f"You have the right to access, rectify and erase data, to restrict processing, to data portability and to object. As the publisher receives no data from the app, for data processed by OpenStreetMap and Google servers you can also contact those organisations directly. You may lodge a complaint with the Polish supervisory authority (President of the Personal Data Protection Office, ul. Stawki 2, 00-193 Warsaw) or with the supervisory authority in your country. Questions: {M}."),
        ("14. Changes", "A new version of this policy will be published at this address, together with its date."),
    ],
    publisher="Publisher", contact="contact",
)
