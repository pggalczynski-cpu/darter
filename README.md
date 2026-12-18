# Darter: aplikacja na iPhone'a i Androida

Darter to licznik do darta ze statystykami. Ma tryby 501/301, Cricket, Dookoła tarczy, Rozgrzewkę, Połówki, Bob's 27 i Naukę liczenia, grę z komputerem, punkty XP, odznaki, cele tygodnia oraz rozpoznawanie lotek kamerą (beta).
Ten folder to gotowy projekt aplikacji. Pliki instalacyjne buduje za darmo GitHub, więc na swoim komputerze nic nie musisz instalować.

## Co dostajesz

| Telefon | Sposób | Koszt | Uwagi |
|---|---|---|---|
| **Android** | plik `Darter.apk` | 0 zł | Instalujesz jak każdą aplikację spoza Sklepu Play. |
| **iPhone** (np. iPhone 8) | aplikacja ze strony (PWA) | 0 zł | Ikona na ekranie, pełny ekran, działa bez internetu. **To polecana droga na iPhone'a.** |
| iPhone, „prawdziwa” aplikacja | plik `Darter-unsigned.ipa` + Sideloadly | 0 zł | Darmowe Apple ID: aplikację trzeba odświeżać co 7 dni. |
| Sklep Play / App Store | publikacja w sklepie | 25 USD jednorazowo (Google), 99 USD rocznie (Apple) | Potrzebne konto dewelopera. |

Dane (gracze, mecze, statystyki) zapisują się w telefonie. Do przenoszenia danych służy **Gracze → Kopia zapasowa**.

---

## Krok 1: wrzuć projekt na GitHuba (raz, około 5 minut)

1. Załóż darmowe konto na **github.com**.
2. Kliknij **+** (prawy górny róg) → **New repository**. Nazwa np. `darter`, zaznacz **Public**, kliknij **Create repository**.
3. Na stronie nowego repozytorium kliknij **uploading an existing file**.
4. Rozpakuj ten plik ZIP i przeciągnij do okna przeglądarki **całą zawartość** folderu, łącznie z folderem `.github`.
   - Na Macu folder `.github` jest ukryty. W Finderze naciśnij `Cmd + Shift + .`, żeby go zobaczyć.
5. Kliknij **Commit changes**.

GitHub od razu zacznie budować aplikację. Postęp widać w zakładce **Actions**: pierwsze budowanie trwa około 5–8 minut.

> Jeśli zakładka Actions pokaże błąd przy „Strona PWA”, wejdź w **Settings → Pages**, w polu **Source** wybierz **GitHub Actions**, a potem w **Actions** kliknij „Re-run”.

## Krok 2a: Android

1. Po zakończeniu budowania wejdź w repozytorium → **Releases** (po prawej) → **Darter – najnowsza wersja**.
2. Na telefonie pobierz **Darter.apk** i otwórz plik.
3. Telefon zapyta o zgodę na instalację z tego źródła. Zezwól i zainstaluj.

Każda zmiana w repozytorium buduje nową wersję. Wystarczy pobrać nowy `Darter.apk` i zainstalować go na starej wersji, a dane zostaną.

## Krok 2b: iPhone, aplikacja ze strony (polecane)

1. W repozytorium wejdź w **Settings → Pages** i skopiuj adres strony, np. `https://twoj-login.github.io/darter/`.
2. Na iPhonie otwórz ten adres w **Safari**.
3. Dotknij **Udostępnij** (kwadrat ze strzałką) → **Do ekranu początkowego** → **Dodaj**.

Na ekranie pojawi się ikona Darter. Aplikacja otwiera się na pełnym ekranie i po pierwszym uruchomieniu działa bez internetu.
Na Androidzie ta sama strona w Chrome też da się zainstalować: menu ⋮ → **Zainstaluj aplikację**.

## Krok 2c: iPhone, aplikacja natywna (dla chętnych)

1. W repozytorium: **Actions → „iOS – zbuduj IPA (niepodpisany)” → Run workflow**. Budowanie trwa około 10 minut.
2. Z **Releases** pobierz na komputer `Darter-unsigned.ipa`.
3. Zainstaluj na komputerze (Windows lub Mac) program **Sideloadly** ze strony sideloadly.io.
4. Podłącz iPhone'a kablem, przeciągnij plik `.ipa` do Sideloadly, wpisz swoje Apple ID i kliknij **Start**.
5. Na iPhonie: **Ustawienia → Ogólne → VPN i urządzenia** → zaufaj swojemu Apple ID.

Przy darmowym Apple ID aplikacja działa 7 dni, potem trzeba powtórzyć krok 4. Dane w aplikacji zostają.

---

## Dla programistów

```bash
npm install
npx cap add android && npx cap add ios
npx capacitor-assets generate
node scripts/patch-android.js
npx cap sync
npx cap open android   # Android Studio
npx cap open ios       # Xcode (Mac)
```

- Aplikacja to jeden plik: `www/index.html`. Fonty są w `www/fonts`, ikony źródłowe w `assets/`.
- Capacitor 8: iOS 15+ (iPhone 8 z iOS 16 jest OK), Android 7.0+.
- Wtyczki: synteza mowy (`@capacitor-community/text-to-speech`, głos sędziego po polsku), blokada wygaszania ekranu (`keep-awake`), pasek stanu, ekran startowy.
- Identyfikator aplikacji: `pl.darter.app` (zmienisz go w `capacitor.config.json` przed publikacją w sklepie).
