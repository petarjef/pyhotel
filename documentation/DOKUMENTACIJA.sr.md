# Python Hotel – tehnička dokumentacija (srpski)

> Namena: da oba autora mogu da objasne **svaki** deo koda na odbrani.
> Pregled grešaka i rizika je u zasebnom fajlu `AUDIT.sr.md`.
> English version: `DOCUMENTATION.en.md`.

---

## 1. Šta je projekat

**Python Hotel** je edukativna igra za učenje Pythona. Igrač se „penje“ kroz piksel-art hotel: **svaki sprat je jedna lekcija** sa predmeta *Operaciona istraživanja* (knjiga: Azdejković, Radojičić, Stamenković). Ima 16 spratova, a svaki sprat ima 12 nivoa:

| Spratovi | Nivoi | Šta igrač radi |
|---|---|---|
| 1–11 (do obrade grešaka) | neparni: **kviz**, parni: **kod** | Odgovara na pitanje o kodu, odnosno piše kod koji daje traženi **ispis** |
| 12–16 (biblioteke i modeli) | svih 12: **kod** | Rešava zadatke iz NumPy-ja, Matplotliba, Pandasa, simulacija i optimizacije |

Ukupno: 11 × 6 = **66 kviz pitanja** i 11 × 6 + 5 × 12 = **126 programerskih zadataka**. Većina zadataka je prerađena iz domaćih, case studyja i priprema sa predmeta, uz saglasnost profesora.

Pored igre postoje:
- **Code Lab** – slobodan Python editor (vrata u prizemlju hotela).
- **Lectures** – spisak poglavlja knjige koja se otvaraju sa interneta.
- **Help AI (Monty Python)** – čet sa AI tutorom (Google Gemini, korisnikov besplatan API ključ).

Postoje **dve verzije** iste igre:
1. **Desktop** (Python + PySide6/Qt) – instalira se na Windows preko instalera.
2. **Web** (HTML + JavaScript + Pyodide) – radi u browseru, hostuje se na GitHub Pages iz fascikle `docs/`.

---

## 2. Tehnologije i zašto su izabrane

| Tehnologija | Gde | Zašto |
|---|---|---|
| **Python 3.12+** | desktop | Jezik koji učimo, sav kod je u njemu |
| **PySide6 (Qt 6)** | desktop UI | Zvanični Qt za Python; imamo prozore, widgete, crtanje (`QPainter`), niti (`QThread`), web prikaz (`QWebEngineView`) |
| **jupyter_client + ipykernel** | desktop lab | Pravi Python kernel kao u Jupyter notebooku: ostaje upaljen pa se biblioteke učitavaju samo jednom, podržava `input()`, prekid i restart |
| **google-genai** | desktop AI | Zvanična biblioteka za Gemini API (streaming odgovora) |
| **JavaScript (bez frameworka)** | web | Jednostavno, nema build koraka, radi na GitHub Pages |
| **Pyodide 0.27.2** | web lab | CPython kompajliran u WebAssembly – pravi Python direktno u browseru, bez servera |
| **Web Worker** | web lab | Pyodide radi u zasebnoj niti pa dugačak kod ne zamrzava stranicu i **STOP** može da je ugasi |
| **Canvas 2D** | web | Isto piksel-art crtanje kao `QPainter` u desktop verziji |
| **localStorage** | web | Čuvanje progresa, koda i istorije četa u browseru; API ključa samo ako korisnik to označi |
| **IndexedDB** | web | Čuvanje dodatih CSV fajlova u browseru |
| **Inno Setup** | instaler | Pravi `PythonHotel_Setup.exe` za Windows |
| **Font Press Start 2P** | oba | Retro piksel izgled |

---

## 3. Struktura repozitorijuma

```
pyhotel/
├── main.py             ← ulazna tačka desktop aplikacije (prozor + 3 taba)
├── play.py             ← „igra“: hotel → nivoi → kviz / lab; provera rešenja
├── hotel.py            ← crtanje hotela (QPainter), klikovi na spratove
├── lab.py              ← Code Lab: editor + Jupyter kernel
├── cells.py            ← Notebook: ćelije sa zajedničkom memorijom
├── highlight.py        ← boje za Python kod u editorima
├── tasks.py            ← SVI podaci: spratovi, 66 kviz pitanja, 126 zadataka (+ rešenja)
├── checks.py           ← skriveni primeri za CHECK i kod koji ih izvršava
├── progress.py         ← čuvanje rešenih nivoa u progress.json, izvoz i uvoz
├── storage.py          ← čuvanje koda (lab.json) i kopija CSV fajlova (files/)
├── ai.py               ← čet sa Gemini AI tutorom + stranica ACCOUNT
├── lectures.py         ← spisak poglavlja knjige (SECTIONS) + čitač
├── build_web_data.py   ← generiše docs/data.js iz tasks.py, checks.py i lectures.py
├── make_release.py     ← priprema fascikle release/app za instaler
├── requirements.txt    ← biblioteke (fiksirane verzije)
├── verify_tasks.py     ← automatska provera svih zadataka, kvizova i data.js
├── installer.iss       ← skripta za Inno Setup (Windows instaler)
├── assets/             ← font, ikonica, Python logo
├── docs/               ← WEB verzija (GitHub Pages)
│   ├── index.html      ← struktura stranice
│   ├── style.css       ← izgled
│   ├── app.js          ← sva logika web verzije
│   ├── pyworker.js     ← Web Worker u kome radi Pyodide (Python)
│   ├── data.js         ← GENERISAN fajl (ne uređuje se ručno)
│   └── assets/         ← font i slike za web
└── documentation/      ← ova dokumentacija i audit
```

Fajlovi koje aplikacija pravi u toku rada (nisu u repou, vidi `.gitignore`): `progress.json`, `settings.json`, `chat_history.json`, `lab.json` i fascikla `files/`.

---

## 4. Arhitektura – kako je sve povezano

### 4.1 Desktop

```
main.py  →  MainWindow (460×816) sa QStackedWidget-om i 3 taba
│
├── tab Lectures  →  lectures.py: LecturesPage (SECTIONS, QWebEngineView)
│
├── tab PLAY      →  play.py: PlayPage (QStackedWidget sa 5 ekrana)
│     ├── idx 0  HotelPage   (hotel.py)  hotel, klik na sprat
│     ├── idx 1  LevelsPage  (play.py)   12 dugmadi nivoa
│     ├── idx 2  QuizPage    (play.py)   kviz, 3 vrste odgovora
│     ├── idx 3  TaskLab     (play.py)   Code Lab + CHECK  ──►  Jupyter kernel (poseban proces)
│     └── idx 4  Notebook    (cells.py)  ćelije, svoj kernel
│
└── tab Help AI   →  ai.py: ChatPage
      ├── ChatWidget   (čet)
      └── AccountPage  (ključ, model)

tasks.py + checks.py  ──►  podaci (FLOORS, QUIZ, CODE, CHECKS, get_task)
progress.py           ──►  progress.json
```

`PlayPage` je **upravljač ekrana**: drži 5 ekrana u `QStackedWidget`‑u (peti, idx 4, je `Notebook` iz `cells.py`) i prebacuje se signalima (Qt *signal/slot* mehanizam).

### 4.2 Tok podataka (jedan izvor istine)

```
tasks.py (FLOORS, QUIZ, CODE) + checks.py (CHECKS) + lectures.py (SECTIONS)
│
├── desktop:  uvozi module direktno
│
└── web:      build_web_data.py ──► docs/data.js ──► docs/app.js
              (izbacuje rešenja)
```

Zadaci se pišu **samo na jednom mestu** (`tasks.py`). Kada se oni promene, mora da se pokrene `python build_web_data.py` da bi web verzija dobila izmene. Rešenja (`solution`) se **ne** upisuju u `data.js` da ih igrač ne bi našao u izvornom kodu stranice.

---

## 5. Podaci – `tasks.py`

```python
FLOORS = ["Osnovni elementi", "Stringovi", ...]                    # 16 naziva
QUIZ[sprat] = [ kviz(pitanje, kod, odgovori, tacno), ... ]         # 6 stavki, samo spratovi 1–11
CODE[sprat] = [ zadatak(tekst, pocetni, resenje, ocekivano), ... ] # 6 stavki, a 12 ako nema kviza
```

`kviz(...)` i `zadatak(...)` vraćaju rečnike sa imenovanim poljima. Postoje tri vrste kviz pitanja:

| Vrsta | `options` | `answer` |
|---|---|---|
| Jedan tačan odgovor | lista od 4 do 5 odgovora | lista sa jednim indeksom, npr. `[2]` |
| Dva tačna odgovora | lista odgovora | lista sa dva indeksa, npr. `[0, 2]` |
| Odgovor se kuca | `None` | tekst, npr. `"-6 11"` |

`zadatak` može da ima i peti argument `crtez`: kod koji se izvrši posle tačnog rešenja i nacrta sliku. Koriste ga nivoi 1–3 na spratu 16. `lp_crtez(uslovi, cilj, maks, kraj)` pravi taj kod: crta ograničenja, dopustivu oblast, pravu funkcije cilja i optimum, koji nalazi poređenjem temena oblasti.

Polja `cilj` i `linija` služe samo za `verify_tasks.py`: kažu da su ponuđeni odgovori izrazi, odnosno linije koda koje treba izvršiti.

**Skriveni primeri – `checks.py`.** `CHECKS[(sprat, nivo)]` je lista primera, po uzoru na ćelije za proveru sa vežbi. Ima ih 254, na 124 od 126 zadataka. Četiri vrste:

| Vrsta | Šta radi |
|---|---|
| `podaci(n="274", ispis=...)` | početnoj promenljivoj `n` zameni vrednost i ponovo pusti ceo kod |
| `poziv("kusur(1, 10000)", ispis=...)` | pusti kod, pa pozove funkciju igrača sa drugim argumentima |
| `stanje(opis, izraz, ispis=...)` | pusti kod, pa izračuna izraz, npr. visine nacrtanih stubića |
| `zamena((2.5, 3.5), ispis=...)` | svaki broj 2.5 u kodu igrača zameni sa 3.5 i ponovo pusti kod; koristi se kad zadatak nema početne podatke, nego samo izraz ili model |

Bez primera su samo zadaci 2-6 i 2-8 (`NO_CHECKS`), u kojima treba otkucati zadatu rečenicu. `CHECKER` je Python kod koji izvršava primere. Isti tekst koriste desktop i web (preko `data.js`).

`get_task(floor, level)`:
- sprat **sa** kvizom: neparan nivo → `QUIZ[floor][(level-1)//2]`, paran nivo → `CODE[floor][(level-1)//2]`
- sprat **bez** kviza: `CODE[floor][level-1]`

Primer: na spratu 3 nivo 7 je četvrto kviz pitanje, a nivo 8 četvrti zadatak. Na spratu 12 nivo 7 je sedmi zadatak.

Iznad svakog zadatka stoji komentar `# izvor:` (npr. `DZ03`, `Case study 4`), pa se vidi iz kog materijala potiče. Zadaci sa slučajnim brojevima postavljaju seed, da bi ispis uvek bio isti.

### Spratovi (lekcije)

`FLOORS` određuje nazive i redosled; `hotel.py` ih koristi kao `LESSONS`. Od prizemlja ka krovu: Osnovni elementi, Stringovi, Logičke i input, Liste, Stringovi i liste 2, Moduli, Torke i rečnici, Naredbe grananja, Petlje, Funkcije, Upravljanje greškama, NumPy, Matplotlib, Pandas, Monte Karlo, Optimizacija (LP).

Spisak poglavlja knjige (`SECTIONS` u `lectures.py`) je odvojen i koristi se samo u tabu Lectures.

---

## 6. Desktop – modul po modul

### 6.1 `main.py`
- Pravi `QApplication`, učitava font **Press Start 2P** (`QFontDatabase`) i postavlja ga kao podrazumevani.
- `STYLE` je **Qt stylesheet** (sličan CSS‑u) za dugmad tabova.
- `MainWindow` ima zaglavlje od 3 dugmeta (`QPushButton`, `checkable`) u `QButtonGroup` (isključivi izbor) i `QStackedWidget` ispod. Klik na dugme menja `stack.setCurrentIndex(i)`. Početni tab je **PLAY**. Klik na PLAY dok je već otvoren zove `PlayPage.go_home()` (hotel, od prizemlja); iz drugog taba vraća tamo gde se stalo.
- Na Windowsu poziva `SetCurrentProcessExplicitAppUserModelID` da traka zadataka prikaže našu ikonicu umesto Pythonove (u `try/except` jer na drugim sistemima ne postoji). Isti ID, ime i ikonicu `mark_window()` upisuje i na sam prozor, jer dokovi kao Seelen UI čitaju samo odatle.
- `main()` se poziva samo kad se fajl pokreće direktno (`if __name__ == "__main__":`), pa se `main.py` može bezbedno uvesti (npr. u testu).

### 6.2 `hotel.py` – izgled hotela

**Konstante**: `W=320` (širina scene), zgrada `BX=32, BW=256`, visina sprata `FLOOR_H=96`, boje, itd.

**`Hotel(QWidget)`**
- Fiksne dimenzije: visina = vrh + 16 spratova × 96 + prizemlje. Nalazi se u `QScrollArea`.
- `paintEvent` crta krov, bilbord, spratove, table sa nazivom, prizemlje. **Optimizacija**: crta samo spratove koji se vide (`ev.rect()`).
- Sprat se crta od vrha: red `r` odgovara sprat‑indeksu `n-1-r` (najviši sprat je poslednja lekcija, prizemlje je sprat 1).
- Svaki sprat se crta pravougaonicima (`fr()` = fillRect): cigle, tri prozora, tabla `"N. Naziv lekcije"` (skraćena `elidedText` ako je predugačka) i značka `n/12`.
- `_paint_pet`: pas ili mačka na tabli poslednjeg završenog sprata (svih 12 nivoa). Bira ih `progress.mark` (50/50), a crtaju se iz mape znakova `PETS`.
- `_paint_case`: koferi EXPORT PROGRESS i IMPORT PROGRESS pored vrata; klik emituje `case_clicked`.
- `floor_state(i)` → `"done"` (zeleno), `"cur"` (žuto) ili `"locked"` (sivo). Zbog `UNLOCK_ALL = True` **svi spratovi su otključani** (namerno). Sprat je „done“ kad su rešena svih 12 nivoa.
- **Konfeti**: kad su svi spratovi završeni (`all_done()`), na svakih 85 „tikova“ (~5 s) iz bilborda izlazi 48 čestica; svaka ima brzinu i „gravitaciju“ (`c[3] += 0.35`).
- Miš: `mouseMoveEvent` menja kursor (ruka/zabranjeno), `mousePressEvent` emituje `floor_clicked(n)` ili `door_clicked`. `_floor_at(pos)` pretvara y‑koordinatu u sprat.

**`HotelPage(QWidget)`**
- Drži `QScrollArea` sa hotelom i travom (`Ground`, cveće na vetru), pozadinu (gradijent neba, zvezde, oblaci) crta u `paintEvent`.
- `QTimer` na 60 ms poziva `_frame()` → povećava `tick`, pomera konfete, osvežava oblake.
- `_case(name)` otvara dijalog za fajl i zove `export_to` ili `import_from`; rezultat se ispiše u poruci na vrhu ekrana.
- Dva `CloudButton`‑a (strelice gore/dole) skroluju za ±208 px animacijom `QPropertyAnimation` (250 ms).
- `showEvent` pri prvom prikazivanju skroluje do dna (prizemlje).

### 6.3 `play.py` – tok igre

Klase:

| Klasa | Uloga |
|---|---|
| `LevelsPage` | Mreža 4×3 sa 12 dugmadi nivoa za izabrani sprat |
| `QuizPage` | Pitanje, kod samo za čitanje i odgovori: dugmad ili polje za kucanje |
| `TaskLab(CodeLab)` | Code Lab + dugmad **CHECK** i **NEXT** |
| `PlayPage(QStackedWidget)` | Povezuje sve ekrane signalima |

**Stanje nivoa** (`LevelsPage.show_floor`): nivo je `done` ako je rešen, `cur` ako je prvi nerešen (`lvl == done_count + 1`), inače `locked` (dugme onemogućeno). Znači nivoi se rešavaju **redom**.

**Kviz** (`QuizPage`): kod pitanja sa jednim tačnim odgovorom klik odmah ocenjuje (`_pick`): tačan → zeleno, netačan → sivo i dugme se onemogući. Kod dva tačna odgovora i kod kucanja igrač potvrđuje dugmetom PROVERI (`_check`). `norm_answer` zanemaruje višak razmaka i vrstu navodnika u ukucanom odgovoru. Tačan odgovor → „Tačno“, NEXT i signal `solved`; posle netačnog može da se proba ponovo.

**Provera koda – srce igre** (`TaskLab`):
1. Klik na **CHECK** → `check()`: `captured = ""`, `checking = True`, pozove `run()`.
2. Dok kernel šalje ispis, `_write()` (pregazena metoda) dodaje tekst i u `captured` i na ekran.
3. Kad kernel javi da je završio (`_set_running(False)`), poredi se `_norm(captured)` sa `_norm(expected)`.
4. `same_output` prvo poredi `_norm` verzije (uklanja razmake na kraju linija i prazne linije na početku/kraju), a zatim i verzije u kojima su brojevi svedeni na kanonski oblik (`_canon_nums`): `20` i `20.0` se smatraju istim. Isto pravilo ima i web (`LENIENT_NUMBERS`).
5. Ako se ispis ne poklapa → `_show_result(False)`: crveno „Netačno“ i traženi ispis ispod igračevog.
6. Ako se poklapa, a zadatak ima skrivene primere, kernel dobija drugi program (`checks.program`). On sintaksnim stablom (`ast`) zameni prvu dodelu početne promenljive (ili brojeve iz zadatka, kod vrste `zamena`), pusti kod na svakom primeru i vrati ispise kao JSON. Igrač taj ispis ne vidi (`hidden`).
7. `_judge(text)` poredi rezultate. Prvi primer koji ne prolazi se prikaže: koji su podaci, šta je dobijeno i šta se traži. Ako u kodu nema početnog reda sa podacima, piše koji red treba vratiti. Ako u kodu nema brojeva iz zadatka, piše da rezultat treba izračunati, a ne prepisati.
8. Kad sve prođe → `_pass()`: zeleno „Tačno“ i NEXT, emituj `solved`.

`PlayPage._solved` → `progress.mark(floor, level)`. `_next()` otvara sledeći nivo, ili vraća na listu nivoa posle 12.

**Povezivanje signala** (u `PlayPage.__init__`): npr. `hotel_page.floor_clicked → _open_floor`, `levels.level_chosen → _open_level`, `quiz.solved → _solved`, `lab.next_clicked → _next`. Ovo je ključno za odbranu: **niko ne zove nekog direktno, svi ekrani samo emituju signale, a `PlayPage` odlučuje šta dalje**.

### 6.4 `lab.py` – Code Lab

**`CodeEdit(QPlainTextEdit)`** – editor sa tri dodatka:
- `Ctrl+Enter` → signal `run_requested`.
- `Enter` zadržava uvlačenje prethodne linije, a posle `:` dodaje još 4 razmaka.
- `Tab` ubacuje 4 razmaka.

**`CodeLab(QWidget)`** – vrh: BACK i naslov; ispod tekst zadatka (skroluje se ako je duži od 240 px), traka KOD sa dugmadima RESET/STOP/RUN, editor sa brojevima linija (razmera 3), traka ISPIS, izlaz (razmera 2) i skriveno polje za `input()`. `TaskLab` dodaje zeleno CHECK, a posle provere rezultat u traci ISPIS: „Tačno“ i NEXT, ili „Netačno“ i traženi ispis ispod igračevog.

**Kako radi izvršavanje** (Jupyter protokol):
1. `ensure_kernel()` → `start_new_kernel("python3")` pokreće **poseban proces** sa Python kernelom i vraća `km` (KernelManager – upravlja procesom) i `kc` (KernelClient – šalje i prima poruke). Kernel se ne pokreće zajedno sa igrom, nego kad se prvi put otvori Code Lab ili zadatak sa kodom (`_boot`), i ostaje upaljen.
2. `run()` → `kc.execute(kod)` vraća `msg_id`.
3. `QTimer` na 40 ms zove `_poll()`:
   - čita **iopub** kanal (ispis kernela) dok ne dobije `queue.Empty`;
   - proverava **stdin** kanal za `input_request`.
4. `_handle(msg)` ignoriše poruke čiji `parent_header.msg_id` nije naš. Tipovi:
   - `stream` → običan `print` ispis;
   - `execute_result` / `display_data` → tekstualni oblik rezultata (kao u Jupyteru, poslednji izraz se ispisuje);
   - `error` → traceback (ANSI boje se uklanjaju regexom `ANSI`);
   - `status: idle` → izvršavanje gotovo, `_set_running(False)`.
5. **Grafici**: kad kernel pošalje `display_data` sa `image/png` (npr. `plt.show()`), `_show_image` dekodira PNG (base64), pravi `QPixmap` i prikazuje ga u `QScrollArea` ispod izlaza; slike se brišu pri sledećem pokretanju/RESET‑u.
6. `input()` → kernel šalje `input_request`; prikaže se `QLineEdit`, a Enter šalje `kc.input(text)`.
7. **STOP** → `km.interrupt_kernel()` (kao Ctrl+C). **RESET** → `km.restart_kernel()` (brišu se sve promenljive). Pri gašenju aplikacije (`aboutToQuit`) poziva se `shutdown()`.

**Zašto kernel, a ne `exec()`/`subprocess`?** Kernel ostaje upaljen, pa se NumPy i Matplotlib učitavaju samo jednom; pre svakog pokretanja `CLEAR_VARS` tiho briše promenljive, pa svako kreće od prazne memorije. Korisnički kod ne može da sruši samu igru jer radi u drugom procesu.

**Granica ispisa (`LIMIT`)** – posle 5000 redova ili 100 000 znakova kernel sam prekida program. Bez toga beskonačna petlja sa `print` zatrpa red poruka, pa ni STOP ne reaguje.

**Čuvanje (`storage.py`)** – kod iz slobodnog laba i ćelije upisuju se u `lab.json` pola sekunde posle poslednje izmene i pri izlasku. Kod započetih zadataka se ne čuva. `+ CSV` kopira fajl u `files/`, a to je i radna fascikla kernela, pa je dovoljno `pd.read_csv("ime.csv")`. × briše samo kopiju. `EXPORT` pravi `.py` iz laba, odnosno `.ipynb` iz notebook‑a. Svaki export pita gde da sačuva fajl i ispiše punu putanju. Prozor kreće iz Dokumenata, a posle iz poslednje izabrane fascikle (`export_path`, `exported`).

**Notebook (`cells.py`)** – bira se prekidačem CODE LAB / NOTEBOOK gore desno (`_add_modes`). BACK iz oba vodi u hotel, a vrata u prizemlju pamte poslednji izbor. Kod iz slobodnog laba ostaje i kad se u međuvremenu otvori zadatak. `Notebook` nasleđuje `CodeLab`, ali ima svoj kernel i ne poziva `CLEAR_VARS`, pa ćelije dele memoriju do RESET‑a. Ćelije čekaju u redu (`queue`) i izvršavaju se jedna po jedna; posle greške ostale se ne pokreću. `Shift+Enter` pokreće ćeliju i prelazi na sledeću.

### 6.5 `progress.py`
- Rešeni nivoi se čuvaju pod ključem `solved_v2` (novi raspored od 16 spratova); u browseru je to `pyhotel.solved.v2`. Ljubimac (sprat i vrsta) je pod ključem `pet`, odnosno `pyhotel.pet`, i ne ulazi u izvoz.
- `_solved` je skup stringova `"sprat-nivo"` (npr. `"3-5"`), učitan iz `progress.json` pri uvozu.
- `mark(f, l)` dodaje i odmah upisuje celu datoteku.
- `export_text()` i `import_text()` koriste isti format kao web: `{"app": "pyhotel", "solved": ["1-1", ...]}`. Uvoz odbija druge fajlove, preskače nepostojeće nivoe i samo dodaje, pa se napredak ne može izgubiti.
- `done_count(f)` broji **uzastopno** rešene nivoe od prvog (prekida se na prvom nerešenom) – zato se nivoi otključavaju redom.

### 6.6 `ai.py` – AI tutor „Monty Python“

- **Podešavanja**: `settings.json` (`protected` – šifrovan ključ, `model`); ako ključa nema, uzima se promenljiva okruženja `GEMINI_API_KEY`. Podrazumevani model `gemini-3.1-flash-lite`.
- **`SYSTEM`** je sistemska instrukcija: odgovara samo o Pythonu i temama kursa, kratko, na jeziku korisnika (podrazumevano srpski latinica), prvo savet pa rešenje.
- **`Worker(QThread)`**: mrežni poziv radi u zasebnoj niti da se prozor ne zamrzne. Emituje `chunk(str)` za svaki deo odgovora (*streaming*) i `failed(str)` pri grešci. Greške se prevode u poruke: 400/401/403 neispravan ključ, 404 model ne postoji, 429 dostignut limit.
- **`ChatWidget`**:
  - `history` (šalje se modelu, poslednjih 20 poruka, bez vodećih „assistant“ poruka) i `shown` (ono što korisnik vidi).
  - `send()` dodaje poruku, pokreće `Worker`; `_on_chunk` nadovezuje tekst, a iscrtavanje je ograničeno na najviše jednom u 80 ms (`render_timer`), da dugi razgovori ne usporavaju; `_on_fail` prikazuje grešku i izbacuje pitanje iz istorije; `_on_done` čuva odgovor u `chat_history.json`.
  - `render()` pravi HTML za `QTextBrowser`.
- **`fmt(text)`**: pretvara Markdown‑sličan tekst u HTML koji Qt razume. Blok koda otvara/zatvara samo linija koja **počinje** sa ```, a nezatvoren blok (stream u toku) prikazuje se kao kod do kraja. Običan tekst: `html.escape`, `**bold**`, `` `kod` ``. `html.escape` sprečava ubacivanje HTML‑a iz odgovora.
- **`AccountPage`**: unos ključa (maskiran) i modela, dugme GET KEY otvara Google AI Studio, a DELETE KEY briše ključ. Sačuvan ključ se ne vraća u polje, samo piše da postoji.
- Ključ se na Windows‑u šifruje preko DPAPI (`CryptProtectData`), pa ga drugi Windows nalog ili drugi računar ne može pročitati; na drugim sistemima fajl može da čita samo vlasnik. Nešifrovan ključ iz starije verzije se šifruje pri prvom čitanju. Kernel ne dobija `GEMINI_API_KEY`, a ključ se briše iz poruka o grešci. `save_settings` vraća `False` ako upis ne uspe, pa ACCOUNT prikazuje poruku.

### 6.7 `lectures.py`
- `SECTIONS`: lista (naziv grupe, [(fajl, naslov), …]); koristi se samo za ovaj tab.
- `book_url(file)` → `https://dazdejkovic.github.io/OI_25_jb1/<fajl>`; knjiga se **čita onlajn** (nije u repou).
- `LecturesPage` (`QStackedWidget`): 0 = korice knjige (`BookCover`), 1 = lista poglavlja, 2 = čitač (`QWebEngineView`, pravi se tek pri prvom otvaranju). Otvoreno poglavlje se obeleži zeleno.

---

## 7. Web verzija

### 7.1 `docs/index.html` + `style.css`
Jedna stranica sa tri „taba“ (`#page-lectures`, `#page-play`, `#page-ai`), a unutar svakog više „pogleda“ (`.view`) od kojih je vidljiv samo jedan (`hidden` atribut). Pogledi PLAY: hotel, nivoi, kviz, lab, notebook. Ovo je isti raspored kao `QStackedWidget` u desktop verziji.

### 7.2 `docs/data.js`
Generisan: `window.HOTEL_DATA = { lessons, quiz, code, topics, checks, checker }`. Kod zadataka sadrži `text, expected, starter` (i `plot` ako zadatak ima crtež) – **bez rešenja**.

### 7.3 `docs/app.js` – delovi redom
| Deo | Šta radi |
|---|---|
| `store` | Omotač oko `localStorage` (JSON, sa `try/catch` za privatni mod) |
| `progress` | Isto što i `progress.py` (skup `"sprat-nivo"`, `doneCount`, izvoz i uvoz) |
| tabovi / `showView` | Prebacivanje stranica i pogleda |
| lectures | Pravi listu linkova ka onlajn knjizi (`esc()` štiti od HTML ubacivanja) |
| `sky` | Pozadina na canvasu, animacija na 60 ms |
| `hotel` | Isto crtanje kao `hotel.py`, ali na `<canvas>` uz `devicePixelRatio` (oštro na retina ekranima); klik → sprat/vrata/koferi; konfeti. Animira se samo vidljivi deo, oko 8 puta u sekundi, a ništa ako je u sistemu uključeno smanjeno kretanje |
| `getTask`, `showLevels`, `loadQuiz` | Isto kao `get_task`, `LevelsPage`, `QuizPage` |
| `lab` | Upravlja Web Workerom: RUN, CHECK, STOP, RESET, `input()`. Svako pokretanje ima `id`, pa se ispis koda sa prethodnog ekrana odbacuje |
| `notebook` | Ćelije sa zajedničkom memorijom (kao `cells.py`), u posebnom Workeru; `keep: true` u poruci čuva `__main__` između ćelija. STOP pravi nov Worker, pa briše promenljive |
| `saveFile` | Export: `showSaveFilePicker` pita za mesto (Chrome i Edge na računaru), a u ostalim browserima fajl ide u preuzimanja. Poruka kaže gde je fajl |
| `csv` | Dugme + CSV u Code Labu i notebook‑u (do 20 MB po fajlu). Fajlovi se čuvaju u IndexedDB dok ih korisnik ili browser ne ukloni, a sadržaj se čita tek na RUN |
| `highlight`, `codeEditor` | Boje za Python (ista pravila kao `highlight.py`) i editor: ispod providnog `<textarea>` stoji isti tekst u boji |
| `sameOutput` | Poređenje ispisa; `LENIENT_NUMBERS` tretira `20` i `20.0` kao isto |
| `chat` | Gemini preko `fetch` i čitanja *Server‑Sent Events* toka |

### 7.4 `docs/pyworker.js` – Python u browseru
1. Učitava Pyodide 0.27.2 sa CDN‑a (zato treba internet pri prvom pokretanju).
2. U Pythonu postavlja `sys.stdout/stderr` na objekat `_Out` koji svaki `write` prosleđuje JavaScriptu (`_emit`), bez baferovanja.
3. `_run(src)`: parsira kod pomoću `ast`; **poslednji izraz** se izračunava posebno i ispisuje (`repr`) – ponaša se kao Jupyter. Greške se ispisuju bez internih okvira.
4. `input()`: JS ima listu linija iz polja ispod editora; `setStdin` vraća jednu po jednu liniju (kad ponestane → `EOFError`).
5. Biblioteke: `loadPackagesFromImports(kod)` sam pronađe i učita `numpy`, `pandas`, `scipy`, `scikit-learn`, `matplotlib`.
6. **Grafikoni**: `__grab_figs()` svaku otvorenu matplotlib figuru sačuva kao PNG (base64) i pošalje stranici koja ih prikaže.
7. **STOP / RESET**: Pyodide se ne može prekinuti iznutra, pa se **ceo Worker ubije (`terminate`) i napravi nov**. Svako pokretanje dobija nov, prazan `__main__` modul, pa promenljive iz prošlog ne ostaju.
8. **Granica ispisa**: posle 5000 redova ili 100 000 znakova `_Out` baca `_TooMuch` i program staje sa porukom, jer je to obično beskonačna petlja. Stranica ispis dodaje u grupama na 30 ms (`outBuffer`).
9. **CSV fajlovi**: pre svakog pokretanja `syncFiles` upiše nove fajlove u `/home/pyodide/`, a uklonjene obriše. Zadaci ne dobijaju fajlove.

Poruke Worker ↔ stranica (`postMessage`): `status`, `ready`, `out`, `figs`, `done`, `fatal`.

### 7.5 Čet u web verziji
`fetch` ka `generativelanguage.googleapis.com/.../streamGenerateContent?alt=sse` sa zaglavljem `x-goog-api-key` (ključ nije u URL‑u). Odgovor stiže kao tok linija `data: {...}`; parsiraju se po linijama i tekst se dodaje u balon. Istorija je u `localStorage`. Ključ je u `sessionStorage` i nestaje kad se tab zatvori, a u `localStorage` ide samo ako korisnik označi da se zapamti. Šalje se samo Google‑u. Python kod radi u Workeru, koji ne vidi nijedno od ta dva skladišta.

---

## 8. Desktop ↔ Web: poređenje

| | Desktop | Web |
|---|---|---|
| UI | PySide6 widgeti | HTML + CSS |
| Crtanje hotela | `QPainter` | `<canvas>` 2D |
| Python | Jupyter kernel (proces) | Pyodide (WASM) u Workeru |
| Biblioteke | instalirane u venv | učitavaju se po potrebi sa CDN‑a |
| STOP | prekid, kernel ostaje upaljen | restart radnika, Python se učitava ponovo |
| Grafikoni | prikazuju se kao slike ispod izlaza | prikazuju se kao slike ispod izlaza |
| Poređenje ispisa | `20` = `20.0` (`same_output`) | `20` = `20.0` (`LENIENT_NUMBERS`) |
| Progres | `progress.json` | `localStorage` |
| Kod iz laba i notebook‑a | `lab.json` | `localStorage` |
| CSV fajlovi | `files/` | IndexedDB |
| Ključ AI | `settings.json`, šifrovan (DPAPI) | `sessionStorage`, ili `localStorage` ako se zapamti |
| Podaci | `tasks.py` direktno | `data.js` (generisan) |

---

## 9. Izgradnja i isporuka

1. **Izmena zadataka** → `python build_web_data.py` → komituj `docs/data.js`.
2. **Web**: GitHub Pages servira fasciklu `docs/` (`.nojekyll` isključuje Jekyll obradu).
3. **Windows instaler**:
   - `python make_release.py` kopira u `release/app` samo ono što igra treba (kod, `assets/`, `requirements.txt`); izuzima `docs/`, `documentation/`, lične JSON fajlove, alate. Odbija da radi ako nema `requirements.txt` ili ako u nekom fajlu nađe API ključ.
   - Inno Setup kompajlira `installer.iss`: instalira u `%LOCALAPPDATA%\PythonHotel` (bez admin prava), traži Python 3.12–3.14 u registru, a ako ga nema, **skida Python 3.12.10**; pravi `.venv`, radi `pip install -r requirements.txt`; pravi prečice koje pokreću `pythonw.exe main.py`.

### Provera zadataka
`python verify_tasks.py` izvršava sva rešenja, proverava da početni kod sam ne prolazi, da rešenje prolazi skrivene primere, a običan `print(rezultat)` ne, da kviz odgovori odgovaraju stvarnom ispisu, da crteži rade i da je `docs/data.js` ažuran. Pokreni ga posle svake izmene `tasks.py` ili `checks.py`.

### Pokretanje iz izvornog koda (razvoj)
```bash
python -m venv .venv
.venv\Scripts\activate            # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```
Web lokalno: `cd docs && python -m http.server 8000` pa `http://localhost:8000`.

---

## 10. Primer od početka do kraja: igrač rešava nivo 2 na spratu 1

1. U hotelu klikne na sprat 1 → `Hotel.mousePressEvent` → `floor_clicked(1)` → `PlayPage._open_floor`.
2. `LevelsPage.show_floor(1)` crta mrežu; nivo 1 je žut (`cur`), ostali sivi.
3. Reši kviz (nivo 1) → `QuizPage._pick` → `_finish` → `solved` → `progress.mark(1,1)` → upis u `progress.json`; NEXT → `_next` → `_open_level(1,2)`.
4. `get_task(1,2)` vraća zadatak „Izračunaj 2.5^4 - 3 / (1 + 1 / (5 - 2/3)) na 4 decimale“; `TaskLab.load_task` postavlja `expected`.
5. Igrač upiše `print(round(2.5 ** 4 - 3 / (1 + 1 / (5 - 2 / 3)), 4))` i klikne CHECK.
6. `check()` → `run()` → `kc.execute(...)`; kernel ispisuje; `_poll` skuplja `stream` poruke u `captured`.
7. Kernel javi `idle` → `_set_running(False)` → `same_output(captured, expected)`; zatim skriveni primer: isti kod sa 3.5 umesto 2.5 mora da ispiše 147.625 → „Tačno“, `solved` → `progress.mark(1,2)`, prikaz NEXT.
8. Značka na tabli sprata postaje `2/12`.

---

## 11. Predlog toka prezentacije (10–15 minuta)

**Brojke koje treba znati napamet:** 16 spratova × 12 nivoa = **192 nivoa** (66 kviz pitanja + 126 programerskih zadataka), 254 skrivena primera na 124 zadatka, **dve verzije** (desktop i web), trenutna verzija **1.10**.

| Vreme | Šta se prikazuje | Šta se kaže |
|---|---|---|
| 1 min | Početni ekran (hotel) | Šta je projekat, za koji predmet, kome je namenjen; brojke odozgo |
| 4 min | **Demo uživo** (web ili desktop) | Sprat 1: kviz na nivou 5 (odgovor `-6 11`), pa zadatak na nivou 6 (n + nn + nnn). Prvo namerno pogrešno rešenje: prikaže se traženi ispis. Zatim ostavi red `n = 4` i dodaj samo `print(492)`: ispis je tačan, ali ne prolazi skriveni primer `n = 7`. Pa tačno rešenje `print(n + 11 * n + 111 * n)` i NEXT. Na kraju Notebook i beskonačna petlja (`while True: print(1)`) koju igra sama zaustavi |
| 3 min | Dijagrami iz odeljka 4 | Ekrani se ne zovu međusobno, samo emituju signale (`PlayPage` ih spaja). Jedan izvor istine: `tasks.py` → `build_web_data.py` → `data.js` |
| 3 min | `lab.py` i `docs/pyworker.js` | Zašto Jupyter kernel (poseban proces, STOP i RESET), a u browseru Pyodide u Web Workeru (STOP ubija radnika) |
| 1 min | Odeljak 12 (slabosti) i `AUDIT` | Šta smo proverili (`verify_tasks.py`) i šta je ostalo (duplirana logika desktop/web) |

**Pre prezentacije proveri:**
1. Na spratu 1 su rešeni nivoi 1–4, jer se nivoi otključavaju redom. Napredak može da se prenese koferima EXPORT i IMPORT.
2. Internet radi: web verzija učitava Pyodide sa CDN-a, a Lectures otvaraju knjigu sa interneta.
3. Otvori web verziju i pokreni jedan kod **unapred**; prvo učitavanje Pythona traje nekoliko sekundi, a NumPy/pandas još duže.
4. Ako pokazuješ Monty Python čet, unesi Gemini API ključ unapred (ACCOUNT → GET KEY). U web verziji ne zatvaraj taj tab, jer se ključ tada briše. Sačuvan ključ se ne vidi na ekranu. Bez ključa čet ne radi, pa ga onda samo pomeni.
5. Desktop verzija: `python main.py` iz aktiviranog venv-a (`pip install -r requirements.txt`). Proveri da se otvara pre prezentacije.
6. Pokreni `python verify_tasks.py`, takođe iz aktiviranog venv-a: mora da ispiše „SVE U REDU“. Traje više od dva minuta, pa ga ne pokreći prvi put pred komisijom. Van venv-a prijavljuje greške, jer tamo nema biblioteka.

---

## 12. Pitanja koja komisija može da postavi (i odgovori)

**Zašto Jupyter kernel umesto `exec()`?**
Kod igrača radi u odvojenom procesu: ne može da sruši igru, može da se prekine (STOP) i restartuje (RESET), a svako pokretanje kreće bez promenljivih iz prošlog.

**Kako igra zna da je zadatak tačno rešen?**
Hvata ispis kernela (`stream` poruke), normalizuje ga (`_norm`) i poredi sa očekivanim ispisom. Zatim na 124 zadatka isti kod pusti na skrivenim primerima (`checks.py`), pa rezultat ne može samo da se prepiše. Ne proverava *kako* je rešeno, samo da li su rezultati tačni.

**Zašto su zadaci u jednom fajlu, a web ima `data.js`?**
Jedan izvor istine sprečava neslaganje. `build_web_data.py` pravi `data.js` i izbacuje rešenja.

**Zašto `QThread` za AI?**
Mrežni poziv traje; u glavnoj niti bi zamrzao prozor. Worker emituje signale (`chunk`, `failed`), a GUI ih prima u glavnoj niti (Qt to bezbedno prenosi).

**Zašto STOP u browseru restartuje Python?**
Pyodide je jednonitni WebAssembly koji se ne može prekinuti spolja; jedini način je gašenje Workera.

**Gde je API ključ i da li je bezbedan?**
Samo kod korisnika, šalje se isključivo Googleu. Nije u repou, na sajtu ni u instaleru. Na Windows‑u je šifrovan za Windows nalog korisnika; to ne štiti od programa koji radi pod istim nalogom. U browseru se briše kad se tab zatvori, a ako korisnik označi da se zapamti, stoji nešifrovan u `localStorage`.

**Šta znači `UNLOCK_ALL = True`?**
Namerno: svi spratovi su otvoreni, ali su **nivoi unutar sprata** i dalje redom.

**Kako radi crtanje hotela?**
Zgrada, prozori, koferi i ljubimci nisu slike, nego pravougaonici (`fillRect`) u petlji; slika je samo Python logo na bilbordu; sprat se crta od indeksa `n-1-r`; crtaju se samo vidljivi spratovi.

**Šta je signal/slot?**
Qt mehanizam obaveštavanja: objekat emituje signal (`Signal`), a drugi slot (funkcija) je povezan sa `.connect`. Ekrani ne znaju jedni za druge; `PlayPage` ih spaja.

**Šta su skriveni primeri i zašto postoje?**
To su dodatni ulazi (`checks.py`) na kojima se igračev kod pusti posle prvog poklapanja ispisa. Bez njih bi `print(492)` prošlo zadatak „izračunaj n + nn + nnn za n = 4“ (sprat 1, nivo 6). Četiri vrste: `podaci` (menja početnu promenljivu), `poziv` (poziva igračevu funkciju sa drugim argumentima), `stanje` (proverava stanje, npr. šta je nacrtano), `zamena` (menja brojeve u samom kodu, npr. 2.5 u 3.5, kad zadatak ima samo izraz). Isti tekst proveravača koriste desktop i web. Nemaju ih samo dva zadatka u kojima treba otkucati zadatu rečenicu.

**Kako radi Notebook?**
`cells.py`: ćelije dele memoriju u jednom kernelu (browser: jedan Worker) dok se ne pritisne RESET. Ćelije se izvršavaju redom iz reda čekanja; posle greške se ostale ne pokreću. Kod ćelija se čuva u `lab.json`, a `EXPORT` pravi `.ipynb` koji se otvara u Jupyteru, Colabu i VS Code-u.

**Šta ako igrač napiše beskonačnu petlju?**
Dva zaštitnika: dugme STOP, i `LIMIT`: posle 5000 redova ili 100 000 znakova ispisa program se sam prekida (isto i u browseru). Bez toga bi ispis zatrpao red poruka.

**Kako se čuva napredak i može li da se prenese?**
`progress.json` (desktop) odnosno `localStorage` (web). Koferi pored vrata izvoze napredak u fajl i uvoze ga nazad; format je isti za desktop i web. Uvoz samo dodaje nivoe, nikad ne briše.

**Kako znate da su svi zadaci ispravni?**
`verify_tasks.py` izvrši sva rešenja i proveri da prolaze, da početni kod sam ne prolazi, da rešenje prolazi skrivene primere a goli `print` ne (na 124 zadatka koji ih imaju), da kviz odgovori odgovaraju stvarnom ispisu i da je `data.js` ažuran.

**Koje su poznate slabosti?**
Pogledaj `AUDIT.sr.md`. Većina nalaza je popravljena; ostaje duplirana logika desktop/web (delimično ublažena proverom `verify_tasks.py`) i to što Pyodide u browseru ima druge verzije biblioteka od desktopa, pa je moguća razlika u ispisu. Na 19 zadataka sa samim izrazom ili modelom CHECK traži da u kodu stoje brojevi iz zadatka, pa odbije i tačno rešenje u kome je isti broj zapisan drugačije, npr. `5 / 2` umesto `2.5`; poruka tada kaže koji broj nedostaje. Spremno priznati je bolje nego da komisija sama otkrije.

---

## 13. Rečnik

- **Kernel** – odvojeni proces koji izvršava Python kod i vraća rezultate porukama.
- **iopub / stdin** – Jupyter kanali: izlaz kernela / zahtevi za unos.
- **Signal / Slot** – Qt mehanizam za komunikaciju među objektima.
- **Pyodide** – Python prekompajliran u WebAssembly.
- **Web Worker** – zasebna nit u browseru bez pristupa stranici (komunicira porukama).
- **SSE** – *Server‑Sent Events*, tok tekstualnih događaja preko HTTP‑a (strimovanje odgovora AI‑ja).
- **Streaming** – prikaz odgovora delimično, dok još stiže.
- **venv** – izolovano Python okruženje sa sopstvenim bibliotekama.

 