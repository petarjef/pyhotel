# Python Hotel – technical documentation (English)

> Purpose: so that both authors can explain **every** part of the code at the presentation.
> Bugs and risks are listed separately in `AUDIT.en.md`.
> Srpska verzija: `DOKUMENTACIJA.sr.md`.

---

## 1. What the project is

**Python Hotel** is an educational game for learning Python. The player climbs a pixel-art hotel: **each floor is one lesson** of the *Operations Research* course (book by Azdejković, Radojičić, Stamenković). There are 16 floors, each with 12 levels:

| Floors | Levels | What the player does |
|---|---|---|
| 1–11 (up to error handling) | odd: **quiz**, even: **code** | Answers a question about code, or writes code that prints the requested **output** |
| 12–16 (libraries and models) | all 12: **code** | Solves NumPy, Matplotlib, Pandas, simulation and optimisation tasks |

Total: 11 × 6 = **66 quiz questions** and 11 × 6 + 5 × 12 = **126 coding tasks**. Most tasks are adapted from the course homework, case studies and exam preparation, with the professors' permission.

Besides the game there are:
- **Code Lab** – a free Python editor (the door in the hotel lobby).
- **Lectures** – the book chapters, opened from the internet.
- **Help AI (Monty Python)** – a chat with an AI tutor (Google Gemini, the user's own free API key).

There are **two versions** of the same game:
1. **Desktop** (Python + PySide6/Qt) – installed on Windows with an installer.
2. **Web** (HTML + JavaScript + Pyodide) – runs in the browser, hosted on GitHub Pages from the `docs/` folder.

---

## 2. Technologies and why they were chosen

| Technology | Where | Why |
|---|---|---|
| **Python 3.12+** | desktop | The language we teach; all logic is written in it |
| **PySide6 (Qt 6)** | desktop UI | Official Qt for Python: windows, widgets, drawing (`QPainter`), threads (`QThread`), web view (`QWebEngineView`) |
| **jupyter_client + ipykernel** | desktop lab | A real Python kernel as in a Jupyter notebook: stays running so libraries load only once, supports `input()`, interrupt and restart |
| **google-genai** | desktop AI | Official Gemini API library (streamed answers) |
| **Plain JavaScript** | web | Simple, no build step, works on GitHub Pages |
| **Pyodide 0.27.2** | web lab | CPython compiled to WebAssembly – real Python in the browser, no server |
| **Web Worker** | web lab | Pyodide runs in its own thread, so long code does not freeze the page and **STOP** can kill it |
| **Canvas 2D** | web | Same pixel-art drawing as `QPainter` on desktop |
| **localStorage** | web | Stores progress, code and chat history in the browser; the API key only if the user chooses so |
| **IndexedDB** | web | Stores the added CSV files in the browser |
| **Inno Setup** | installer | Builds `PythonHotel_Setup.exe` for Windows |
| **Press Start 2P font** | both | Retro pixel look |

---

## 3. Repository layout

```
pyhotel/
├── main.py             ← desktop entry point (window + 3 tabs)
├── play.py             ← the "game": hotel → levels → quiz / lab; answer checking
├── hotel.py            ← hotel drawing (QPainter), floor clicks
├── lab.py              ← Code Lab: editor + Jupyter kernel
├── cells.py            ← Notebook: cells with shared memory
├── highlight.py        ← Python syntax colours for the editors
├── tasks.py            ← ALL data: floors, 66 quiz questions, 126 tasks (+ solutions)
├── checks.py           ← hidden examples for CHECK and the code that runs them
├── progress.py         ← saves solved levels in progress.json, export and import
├── storage.py          ← saves code (lab.json) and copies of CSV files (files/)
├── ai.py               ← chat with the Gemini tutor + ACCOUNT page
├── lectures.py         ← book chapter list (SECTIONS) + reader
├── build_web_data.py   ← generates docs/data.js from tasks.py, checks.py and lectures.py
├── make_release.py     ← prepares release/app for the installer
├── requirements.txt    ← libraries (pinned versions)
├── verify_tasks.py     ← automatic check of all tasks, quizzes and data.js
├── installer.iss       ← Inno Setup script (Windows installer)
├── assets/             ← font, icon, Python logo
├── docs/               ← WEB version (GitHub Pages)
│   ├── index.html      ← page structure
│   ├── style.css       ← look
│   ├── app.js          ← all web logic
│   ├── pyworker.js     ← Web Worker that runs Pyodide (Python)
│   ├── data.js         ← GENERATED file (never edit by hand)
│   └── assets/         ← font and images for the web
└── documentation/      ← this documentation and the audit
```

Files created at run time (not in the repo, see `.gitignore`): `progress.json`, `settings.json`, `chat_history.json`, `lab.json` and the `files/` folder.

---

## 4. Architecture – how everything is connected

### 4.1 Desktop

```
main.py  →  MainWindow (460×816) with a QStackedWidget and 3 tabs
│
├── tab Lectures  →  lectures.py: LecturesPage (SECTIONS, QWebEngineView)
│
├── tab PLAY      →  play.py: PlayPage (QStackedWidget with 5 screens)
│     ├── idx 0  HotelPage   (hotel.py)  hotel, click a floor
│     ├── idx 1  LevelsPage  (play.py)   12 level buttons
│     ├── idx 2  QuizPage    (play.py)   quiz, 3 answer kinds
│     ├── idx 3  TaskLab     (play.py)   Code Lab + CHECK  ──►  Jupyter kernel (separate process)
│     └── idx 4  Notebook    (cells.py)  cells, its own kernel
│
└── tab Help AI   →  ai.py: ChatPage
      ├── ChatWidget   (chat)
      └── AccountPage  (key, model)

tasks.py + checks.py  ──►  data (FLOORS, QUIZ, CODE, CHECKS, get_task)
progress.py           ──►  progress.json
```

`PlayPage` is the **screen manager**: it holds 5 screens in a `QStackedWidget` (the fifth, idx 4, is `Notebook` from `cells.py`) and switches between them using signals (Qt *signal/slot* mechanism).

### 4.2 Data flow (single source of truth)

```
tasks.py (FLOORS, QUIZ, CODE) + checks.py (CHECKS) + lectures.py (SECTIONS)
│
├── desktop:  imports the modules directly
│
└── web:      build_web_data.py ──► docs/data.js ──► docs/app.js
              (strips solutions)
```

Tasks are written in **one place only** (`tasks.py`). After changing them, run `python build_web_data.py` so the web version gets the changes. Solutions are **not** written to `data.js`, so players cannot find them in the page source.

---

## 5. Data – `tasks.py`

```python
FLOORS = ["Osnovni elementi", "Stringovi", ...]                       # 16 names
QUIZ[floor] = [ kviz(question, code, options, answer), ... ]          # 6 items, floors 1–11 only
CODE[floor] = [ zadatak(text, starter, solution, expected), ... ]     # 6 items, or 12 without a quiz
```

`kviz(...)` and `zadatak(...)` return dicts with named fields. There are three kinds of quiz question:

| Kind | `options` | `answer` |
|---|---|---|
| One correct answer | list of 4 or 5 answers | list with one index, e.g. `[2]` |
| Two correct answers | list of answers | list with two indices, e.g. `[0, 2]` |
| Typed answer | `None` | text, e.g. `"-6 11"` |

`zadatak` can take a fifth argument, `crtez`: code that runs after a correct solution and draws a picture. Levels 1–3 of floor 16 use it. `lp_crtez(uslovi, cilj, maks, kraj)` builds that code: it draws the constraints, the feasible region, the objective line and the optimum, which it finds by comparing the vertices of the region.

The `cilj` and `linija` fields are only for `verify_tasks.py`: they say that the options are expressions, or code lines, that should be executed.

**Hidden examples – `checks.py`.** `CHECKS[(floor, level)]` is a list of examples, modelled on the check cells from class. There are 254 of them, on 124 of the 126 tasks. Four kinds:

| Kind | What it does |
|---|---|
| `podaci(n="274", ispis=...)` | replaces the value of the starting variable `n` and runs the whole code again |
| `poziv("kusur(1, 10000)", ispis=...)` | runs the code, then calls the player's function with other arguments |
| `stanje(opis, izraz, ispis=...)` | runs the code, then evaluates an expression, e.g. the heights of the drawn bars |
| `zamena((2.5, 3.5), ispis=...)` | replaces every number 2.5 in the player's code with 3.5 and runs the code again; used when the task has no starting data, only an expression or a model |

Only tasks 2-6 and 2-8 (`NO_CHECKS`) have no examples, because the player types a given sentence. `CHECKER` is the Python code that runs the examples. Desktop and web use the same text (the web gets it through `data.js`).

`get_task(floor, level)`:
- floor **with** a quiz: odd level → `QUIZ[floor][(level-1)//2]`, even level → `CODE[floor][(level-1)//2]`
- floor **without** a quiz: `CODE[floor][level-1]`

Example: on floor 3, level 7 is the fourth quiz question and level 8 the fourth task. On floor 12, level 7 is the seventh task.

Each task has an `# izvor:` ("source") comment above it, such as `DZ03` or `Case study 4`. Tasks that use random numbers set a seed, so the output is always the same.

### Floors (lessons)

`FLOORS` sets the names and order; `hotel.py` uses it as `LESSONS`. From the ground up: Osnovni elementi, Stringovi, Logičke i input, Liste, Stringovi i liste 2, Moduli, Torke i rečnici, Naredbe grananja, Petlje, Funkcije, Upravljanje greškama, NumPy, Matplotlib, Pandas, Monte Karlo, Optimizacija (LP).

The list of book chapters (`SECTIONS` in `lectures.py`) is separate and is used only by the Lectures tab.

---

## 6. Desktop – module by module

### 6.1 `main.py`
- Creates `QApplication`, loads the **Press Start 2P** font (`QFontDatabase`) and sets it as the default.
- `STYLE` is a **Qt stylesheet** (CSS-like) for the tab buttons.
- `MainWindow` has a header of 3 buttons (`QPushButton`, `checkable`) in a `QButtonGroup` (exclusive) and a `QStackedWidget` below. A click calls `stack.setCurrentIndex(i)`. The initial tab is **PLAY**. Clicking PLAY while it is already open calls `PlayPage.go_home()` (the hotel, at the ground floor); from another tab it returns to where the player was.
- On Windows it calls `SetCurrentProcessExplicitAppUserModelID` so the taskbar shows our icon instead of Python's (in `try/except` since it does not exist elsewhere). `mark_window()` writes the same ID, name and icon onto the window itself, because docks such as Seelen UI only read them there.
- `main()` runs only when the file is executed directly (`if __name__ == "__main__":`), so `main.py` can be imported safely (e.g. in a test).

### 6.2 `hotel.py` – how the hotel looks

**Constants**: `W=320` (scene width), building `BX=32, BW=256`, floor height `FLOOR_H=96`, colours, etc.

**`Hotel(QWidget)`**
- Fixed size: height = top + 16 floors × 96 + lobby. Placed in a `QScrollArea`.
- `paintEvent` draws the roof, billboard, floors, name plates and lobby. **Optimisation**: only the visible floors are drawn (`ev.rect()`).
- Floors are drawn from the top: row `r` maps to floor index `n-1-r` (the top floor is the last lesson, the ground floor is floor 1).
- Each floor is made of rectangles (`fr()` = fillRect): bricks, three windows, a plate `"N. Lesson name"` (elided with `elidedText` if too long) and an `n/12` badge.
- `_paint_pet`: a dog or a cat on the name plate of the last finished floor (all 12 levels). `progress.mark` picks one (50/50), and it is drawn from the character map `PETS`.
- `_paint_case`: the EXPORT PROGRESS and IMPORT PROGRESS suitcases beside the door; a click emits `case_clicked`.
- `floor_state(i)` → `"done"` (green), `"cur"` (yellow) or `"locked"` (grey). Because `UNLOCK_ALL = True`, **all floors are unlocked** (intentional). A floor is "done" when all 12 levels are solved.
- **Confetti**: when every floor is finished (`all_done()`), every 85 ticks (~5 s) 48 particles shoot out of the billboard; each has a velocity and "gravity" (`c[3] += 0.35`).
- Mouse: `mouseMoveEvent` changes the cursor (hand / forbidden), `mousePressEvent` emits `floor_clicked(n)` or `door_clicked`. `_floor_at(pos)` converts the y coordinate to a floor.

**`HotelPage(QWidget)`**
- Holds a `QScrollArea` with the hotel and grass (`Ground`, flowers swaying in the wind); the background (sky gradient, stars, clouds) is painted in `paintEvent`.
- A `QTimer` every 60 ms calls `_frame()` → increments `tick`, moves confetti, refreshes clouds.
- `_case(name)` opens a file dialog and calls `export_to` or `import_from`; the result is shown in a note at the top of the screen.
- Two `CloudButton`s (up/down arrows) scroll by ±208 px with a `QPropertyAnimation` (250 ms).
- `showEvent` scrolls to the bottom (ground floor) the first time it is shown.

### 6.3 `play.py` – game flow

Classes:

| Class | Role |
|---|---|
| `LevelsPage` | 3-column grid of 12 level buttons for the chosen floor |
| `QuizPage` | Question, read-only code and the answers: buttons or a text field |
| `TaskLab(CodeLab)` | Code Lab + **CHECK** and **NEXT** buttons |
| `PlayPage(QStackedWidget)` | Wires all screens together with signals |

**Level state** (`LevelsPage.show_floor`): a level is `done` if solved, `cur` if it is the first unsolved one (`lvl == done_count + 1`), otherwise `locked` (button disabled). So levels must be solved **in order**.

**Quiz** (`QuizPage`): with one correct answer a click is graded at once (`_pick`): correct → green, wrong → grey and that button is disabled. With two correct answers, or a typed answer, the player confirms with PROVERI (`_check`). `norm_answer` ignores extra spaces and the kind of quotes in a typed answer. Correct → "Tačno", NEXT and the `solved` signal; after a wrong answer the player can try again.

**Answer checking – the heart of the game** (`TaskLab`):
1. Click **CHECK** → `check()`: `captured = ""`, `checking = True`, calls `run()`.
2. While the kernel streams output, the overridden `_write()` appends the text both to `captured` and to the screen.
3. When the kernel reports it is done (`_set_running(False)`), `_norm(captured)` is compared with `_norm(expected)`.
4. `same_output` first compares the `_norm` versions (strips trailing spaces from lines and blank lines at the start/end) and then versions where numbers are reduced to a canonical form (`_canon_nums`): `20` and `20.0` count as equal. The web uses the same rule (`LENIENT_NUMBERS`).
5. No match → `_show_result(False)`: red "Netačno" and the expected output under the player's.
6. On a match, if the task has hidden examples, the kernel gets a second program (`checks.program`). It uses the syntax tree (`ast`) to replace the first assignment of the starting variable (or the numbers from the task, for the `zamena` kind), runs the code on every example and returns the outputs as JSON. The player does not see that output (`hidden`).
7. `_judge(text)` compares the results. The first example that fails is shown: its data, what the code gave and what is expected. If the starting line with the data is missing, the message says which line to put back. If the numbers from the task are not in the code, it says that the result has to be computed, not copied.
8. When all pass → `_pass()`: green "Tačno" and NEXT, emit `solved`.

`PlayPage._solved` → `progress.mark(floor, level)`. `_next()` opens the next level, or returns to the level list after level 12.

**Signal wiring** (in `PlayPage.__init__`): e.g. `hotel_page.floor_clicked → _open_floor`, `levels.level_chosen → _open_level`, `quiz.solved → _solved`, `lab.next_clicked → _next`. Key point for the defence: **no screen calls another directly; screens only emit signals and `PlayPage` decides what happens next**.

### 6.4 `lab.py` – Code Lab

**`CodeEdit(QPlainTextEdit)`** – an editor with three additions:
- `Ctrl+Enter` → signal `run_requested`.
- `Enter` keeps the previous line's indentation and adds 4 spaces after a `:`.
- `Tab` inserts 4 spaces.

**`CodeLab(QWidget)`** – top: BACK and the title, then a KOD strip with RESET/STOP/RUN above the editor and an ISPIS strip above the output (`TaskLab` adds a green CHECK and the result in the ISPIS strip: "Tačno" and NEXT, or "Netačno" and the expected output under the player's); in order: the task text (scrolls when taller than 240 px), the editor (stretch 3), the output (stretch 2) and a hidden field for `input()`.

**How execution works** (Jupyter protocol):
1. `ensure_kernel()` → `start_new_kernel("python3")` starts a **separate process** with a Python kernel and returns `km` (KernelManager – controls the process) and `kc` (KernelClient – sends and receives messages). The kernel does not start with the game, but when the Code Lab or a coding task is opened for the first time (`_boot`), and it stays on.
2. `run()` → `kc.execute(code)` returns a `msg_id`.
3. A `QTimer` every 40 ms calls `_poll()`:
   - reads the **iopub** channel (kernel output) until `queue.Empty`;
   - checks the **stdin** channel for `input_request`.
4. `_handle(msg)` ignores messages whose `parent_header.msg_id` is not ours. Types:
   - `stream` → ordinary `print` output;
   - `execute_result` / `display_data` → text form of the result (like Jupyter, the last expression is printed);
   - `error` → traceback (ANSI colours removed with the `ANSI` regex);
   - `status: idle` → execution finished, `_set_running(False)`.
5. **Plots**: when the kernel sends `display_data` with `image/png` (e.g. `plt.show()`), `_show_image` decodes the PNG (base64), builds a `QPixmap` and shows it in a `QScrollArea` below the output; images are cleared on the next run / RESET.
6. `input()` → the kernel sends `input_request`; a `QLineEdit` appears and Enter sends `kc.input(text)`.
7. **STOP** → `km.interrupt_kernel()` (like Ctrl+C). **RESET** → `km.restart_kernel()` (all variables are wiped). On app exit (`aboutToQuit`) `shutdown()` is called.

**Why a kernel and not `exec()`/`subprocess`?** The kernel stays running, so NumPy and Matplotlib load only once; before each run `CLEAR_VARS` silently wipes the variables, so every run starts clean. User code cannot crash the game itself because it runs in another process.

**Output limit (`LIMIT`)** – after 5000 lines or 100,000 characters the kernel stops the program itself. Without it, an endless loop with `print` floods the message queue and even STOP does not react.

**Saving (`storage.py`)** – the free lab code and the cells are written to `lab.json` half a second after the last change and on exit. Code of unfinished tasks is not saved. `+ CSV` copies the file into `files/`, which is also the kernel's working folder, so `pd.read_csv("name.csv")` is enough. × deletes only the copy. `EXPORT` makes a `.py` from the lab or an `.ipynb` from the notebook. Every export asks where to save the file and shows the full path. The dialog starts in Documents, and later in the last chosen folder (`export_path`, `exported`).

**Notebook (`cells.py`)** – chosen with the CODE LAB / NOTEBOOK switch at the top right (`_add_modes`). BACK from either one leads to the hotel, and the ground-floor door remembers the last choice. Code in the free lab survives opening a task in between. `Notebook` inherits from `CodeLab` but has its own kernel and never calls `CLEAR_VARS`, so cells share memory until RESET. Cells wait in a `queue` and run one at a time; after an error the rest are not run. `Shift+Enter` runs a cell and moves to the next one.

### 6.5 `progress.py`
- Solved levels are stored under the key `solved_v2` (the 16-floor layout); in the browser it is `pyhotel.solved.v2`. The pet (floor and kind) is stored under `pet`, or `pyhotel.pet`, and is not exported.
- `_solved` is a set of strings `"floor-level"` (e.g. `"3-5"`), loaded from `progress.json` on import.
- `mark(f, l)` adds and immediately rewrites the whole file.
- `export_text()` and `import_text()` use the same format as the web: `{"app": "pyhotel", "solved": ["1-1", ...]}`. Import rejects other files, skips levels that do not exist and only adds, so progress cannot be lost.
- `done_count(f)` counts **consecutive** solved levels from the first one (stops at the first unsolved) – this is why levels unlock in order.

### 6.6 `ai.py` – the "Monty Python" AI tutor

- **Settings**: `settings.json` (`protected` – the encrypted key, `model`); if there is no key, the `GEMINI_API_KEY` environment variable is used. Default model `gemini-3.1-flash-lite`.
- **`SYSTEM`** is the system instruction: answer only about Python and course topics, briefly, in the user's language (Serbian Latin by default), hint first and solution later.
- **`Worker(QThread)`**: the network call runs in its own thread so the window does not freeze. It emits `chunk(str)` for each piece of the answer (*streaming*) and `failed(str)` on error. Errors are translated: 400/401/403 invalid key, 404 model not found, 429 limit reached.
- **`ChatWidget`**:
  - `history` (sent to the model: last 20 messages, with leading "assistant" messages dropped) and `shown` (what the user sees).
  - `send()` appends the message and starts the `Worker`; `_on_chunk` appends text, and rendering is limited to at most once per 80 ms (`render_timer`) so long conversations stay fast; `_on_fail` shows the error and removes the question from history; `_on_done` saves the answer to `chat_history.json`.
  - `render()` builds HTML for the `QTextBrowser`.
- **`fmt(text)`**: converts Markdown-like text to HTML that Qt understands. A code block is opened/closed only by a line that **starts** with ```; an unclosed block (stream in progress) is shown as code to the end. Plain text: `html.escape`, `**bold**`, `` `code` ``. `html.escape` prevents HTML injection from answers.
- **`AccountPage`**: key (masked) and model input; GET KEY opens Google AI Studio and DELETE KEY removes the key. A saved key is never put back in the field, the page only says that there is one.
- On Windows the key is encrypted with DPAPI (`CryptProtectData`), so another Windows account or another computer cannot read it; on other systems only the owner can read the file. A plain-text key from an older version is encrypted the first time it is read. The kernel does not get `GEMINI_API_KEY`, and the key is removed from error messages. `save_settings` returns `False` if writing fails, and ACCOUNT shows a message.

### 6.7 `lectures.py`
- `SECTIONS`: list of (group name, [(file, title), …]); used only by this tab.
- `book_url(file)` → `https://dazdejkovic.github.io/OI_25_jb1/<file>`; the book is **read online** (it is not in the repo).
- `LecturesPage` (`QStackedWidget`): 0 = book cover (`BookCover`), 1 = chapter list, 2 = reader (`QWebEngineView`, created only on first open). An opened chapter is marked green.

---

## 7. Web version

### 7.1 `docs/index.html` + `style.css`
One page with three "tabs" (`#page-lectures`, `#page-play`, `#page-ai`); inside each there are several "views" (`.view`) and only one is visible (`hidden` attribute). PLAY views: hotel, levels, quiz, lab, notebook. This mirrors the `QStackedWidget` structure of the desktop version.

### 7.2 `docs/data.js`
Generated: `window.HOTEL_DATA = { lessons, quiz, code, topics, checks, checker }`. Task entries contain `text, expected, starter` (and `plot` if the task has a drawing) – **no solutions**.

### 7.3 `docs/app.js` – parts in order
| Part | What it does |
|---|---|
| `store` | Wrapper around `localStorage` (JSON, with `try/catch` for private mode) |
| `progress` | Same as `progress.py` (set of `"floor-level"`, `doneCount`, export and import) |
| tabs / `showView` | Switching pages and views |
| lectures | Builds the list of links to the online book (`esc()` protects against HTML injection) |
| `sky` | Canvas background, animated every 60 ms |
| `hotel` | Same drawing as `hotel.py` but on `<canvas>` using `devicePixelRatio` (sharp on retina screens); click → floor/door/suitcases; confetti. Only the visible part is animated, about 8 times a second, and nothing moves if the system asks for reduced motion |
| `getTask`, `showLevels`, `loadQuiz` | Same as `get_task`, `LevelsPage`, `QuizPage` |
| `lab` | Manages the Web Worker: RUN, CHECK, STOP, RESET, `input()`. Each run has an `id`, so output of code from the previous screen is dropped |
| `notebook` | Cells with shared memory (like `cells.py`), in a separate Worker; `keep: true` in the message keeps `__main__` between cells. STOP creates a new Worker, so it clears the variables |
| `saveFile` | Export: `showSaveFilePicker` asks for the place (Chrome and Edge on a computer); in other browsers the file goes to downloads. A message says where the file is |
| `csv` | The + CSV button in the Code Lab and notebook (up to 20 MB per file). Files are kept in IndexedDB until the user or the browser removes them, and their content is read only on RUN |
| `highlight`, `codeEditor` | Python colours (same rules as `highlight.py`) and the editor: the same text in colour sits under a transparent `<textarea>` |
| `sameOutput` | Output comparison; `LENIENT_NUMBERS` treats `20` and `20.0` as equal |
| `chat` | Gemini via `fetch` and reading a *Server-Sent Events* stream |

### 7.4 `docs/pyworker.js` – Python in the browser
1. Loads Pyodide 0.27.2 from a CDN (that is why the first run needs internet).
2. In Python it sets `sys.stdout/stderr` to an `_Out` object that forwards every `write` to JavaScript (`_emit`), unbuffered.
3. `_run(src)`: parses the code with `ast`; the **last expression** is evaluated separately and printed (`repr`) – it behaves like Jupyter. Errors are printed without internal frames.
4. `input()`: JS holds the lines from the box under the editor; `setStdin` returns one line at a time (when none are left → `EOFError`).
5. Libraries: `loadPackagesFromImports(code)` finds and loads `numpy`, `pandas`, `scipy`, `scikit-learn`, `matplotlib` automatically.
6. **Plots**: `__grab_figs()` saves every open matplotlib figure as PNG (base64) and sends it to the page, which displays it.
7. **STOP / RESET**: Pyodide cannot be interrupted from inside, so the **whole Worker is killed (`terminate`) and a new one is created**. Each run gets a new, empty `__main__` module, so variables never carry over from the previous run.
8. **Output limit**: after 5000 lines or 100,000 characters `_Out` raises `_TooMuch` and the program stops with a message, since that is usually an endless loop. The page adds output in batches every 30 ms (`outBuffer`).
9. **CSV files**: before each run `syncFiles` writes new files to `/home/pyodide/` and deletes removed ones. Tasks get no files.

Worker ↔ page messages (`postMessage`): `status`, `ready`, `out`, `figs`, `done`, `fatal`.

### 7.5 Chat in the web version
`fetch` to `generativelanguage.googleapis.com/.../streamGenerateContent?alt=sse` with the `x-goog-api-key` header (the key is not in the URL). The answer arrives as a stream of `data: {...}` lines; they are parsed line by line and the text is appended to the bubble. History is in `localStorage`. The key is in `sessionStorage` and disappears when the tab is closed; it goes to `localStorage` only if the user ticks the box to remember it. It is sent only to Google. Python code runs in a Worker, which cannot see either storage.

---

## 8. Desktop ↔ Web comparison

| | Desktop | Web |
|---|---|---|
| UI | PySide6 widgets | HTML + CSS |
| Hotel drawing | `QPainter` | `<canvas>` 2D |
| Python | Jupyter kernel (process) | Pyodide (WASM) in a Worker |
| Libraries | installed in venv | loaded on demand from a CDN |
| STOP | interrupt, the kernel stays running | worker restart, Python loads again |
| Plots | shown as images below the output | shown as images below the output |
| Output comparison | `20` = `20.0` (`same_output`) | `20` = `20.0` (`LENIENT_NUMBERS`) |
| Progress | `progress.json` | `localStorage` |
| Lab and notebook code | `lab.json` | `localStorage` |
| CSV files | `files/` | IndexedDB |
| AI key | `settings.json`, encrypted (DPAPI) | `sessionStorage`, or `localStorage` if remembered |
| Data | `tasks.py` directly | `data.js` (generated) |

---

## 9. Build and delivery

1. **Changing tasks** → `python build_web_data.py` → commit `docs/data.js`.
2. **Web**: GitHub Pages serves the `docs/` folder (`.nojekyll` disables Jekyll processing).
3. **Windows installer**:
   - `python make_release.py` copies only what the game needs to `release/app` (code, `assets/`, `requirements.txt`); it excludes `docs/`, `documentation/`, personal JSON files and tools. It refuses to run if `requirements.txt` is missing or if it finds an API key in a file.
   - Inno Setup compiles `installer.iss`: installs to `%LOCALAPPDATA%\PythonHotel` (no admin rights), looks for Python 3.12–3.14 in the registry and, if missing, **downloads Python 3.12.10**; creates `.venv`, runs `pip install -r requirements.txt`; creates shortcuts launching `pythonw.exe main.py`.

### Verifying tasks
`python verify_tasks.py` runs every solution, checks that the starter code does not pass by itself, that the solution passes the hidden examples while a plain `print(result)` does not, that quiz answers match the real output, that drawings run and that `docs/data.js` is up to date. Run it after every change to `tasks.py` or `checks.py`.

### Running from source (development)
```bash
python -m venv .venv
.venv\Scripts\activate            # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```
Web locally: `cd docs && python -m http.server 8000`, then open `http://localhost:8000`.

---

## 10. End-to-end example: a player solves level 2 on floor 1

1. In the hotel they click floor 1 → `Hotel.mousePressEvent` → `floor_clicked(1)` → `PlayPage._open_floor`.
2. `LevelsPage.show_floor(1)` draws the grid; level 1 is yellow (`cur`), the rest grey.
3. They solve the quiz (level 1) → `QuizPage._pick` → `_finish` → `solved` → `progress.mark(1,1)` → written to `progress.json`; NEXT → `_next` → `_open_level(1,2)`.
4. `get_task(1,2)` returns the task "compute 2.5^4 - 3 / (1 + 1 / (5 - 2/3)) to 4 decimals"; `TaskLab.load_task` sets `expected`.
5. The player types `print(round(2.5 ** 4 - 3 / (1 + 1 / (5 - 2 / 3)), 4))` and clicks CHECK.
6. `check()` → `run()` → `kc.execute(...)`; the kernel prints; `_poll` collects `stream` messages into `captured`.
7. The kernel reports `idle` → `_set_running(False)` → `same_output(captured, expected)`; then the hidden example: the same code with 3.5 instead of 2.5 must print 147.625 → "Tačno", `solved` → `progress.mark(1,2)`, NEXT shown.
8. The badge on the floor plate becomes `2/12`.

---

## 11. Suggested presentation flow (10–15 minutes)

**Numbers to know by heart:** 16 floors × 12 levels = **192 levels** (66 quiz questions + 126 coding tasks), 254 hidden examples on 124 tasks, **two versions** (desktop and web), current version **1.10**.

| Time | What to show | What to say |
|---|---|---|
| 1 min | Opening screen (the hotel) | What the project is, which course it is for, who it is for; the numbers above |
| 4 min | **Live demo** (web or desktop) | Floor 1: the quiz on level 5 (answer `-6 11`), then the task on level 6 (n + nn + nnn). First a wrong solution on purpose: the expected output is shown. Then keep the line `n = 4` and add only `print(492)`: the output is right, but it fails the hidden example `n = 7`. Then the correct solution `print(n + 11 * n + 111 * n)` and NEXT. Finally the Notebook and an endless loop (`while True: print(1)`) that the game stops by itself |
| 3 min | The diagrams from section 4 | Screens never call each other, they only emit signals (`PlayPage` wires them). Single source of truth: `tasks.py` → `build_web_data.py` → `data.js` |
| 3 min | `lab.py` and `docs/pyworker.js` | Why a Jupyter kernel (separate process, STOP and RESET), and in the browser Pyodide in a Web Worker (STOP kills the worker) |
| 1 min | Section 12 (weaknesses) and `AUDIT` | What we verified (`verify_tasks.py`) and what remains (duplicated desktop/web logic) |

**Before the presentation, check:**
1. Levels 1–4 on floor 1 are solved, because levels unlock in order. Progress can be moved with the EXPORT and IMPORT suitcases.
2. The internet works: the web version loads Pyodide from a CDN, and Lectures open the book online.
3. Open the web version and run one piece of code **beforehand**; the first load of Python takes a few seconds, NumPy/pandas longer still.
4. If you show the Monty Python chat, enter a Gemini API key beforehand (ACCOUNT → GET KEY). In the web version do not close that tab, because closing it deletes the key. A saved key is not visible on the screen. Without a key the chat does not work, so then only mention it.
5. Desktop version: `python main.py` from an activated venv (`pip install -r requirements.txt`). Check that it opens before the presentation.
6. Run `python verify_tasks.py`, also from the activated venv: it must print "SVE U REDU". It takes more than two minutes, so do not run it for the first time in front of the committee. Outside the venv it reports errors, because the libraries are not there.

---

## 12. Questions the committee may ask (and answers)

**Why a Jupyter kernel instead of `exec()`?**
The player's code runs in a separate process: it cannot crash the game, it can be interrupted (STOP) and restarted (RESET), and every run starts with no variables left over from the previous one.

**How does the game know a task is solved?**
It captures the kernel output (`stream` messages), normalises it (`_norm`) and compares it with the expected output. Then, on 124 tasks, it runs the same code on hidden examples (`checks.py`), so the result cannot just be copied. It does not check *how* the task was solved, only whether the results are right.

**Why is data in one file while the web has `data.js`?**
A single source of truth prevents inconsistencies. `build_web_data.py` produces `data.js` and removes the solutions.

**Why `QThread` for the AI?**
The network call takes time; on the main thread it would freeze the window. The Worker emits signals (`chunk`, `failed`) and the GUI receives them on the main thread (Qt transfers them safely).

**Why does STOP restart Python in the browser?**
Pyodide is single-threaded WebAssembly that cannot be interrupted from outside; the only way is to kill the Worker.

**Where is the API key and is it safe?**
Only on the user's machine, sent only to Google. It is not in the repo, on the site or in the installer. On Windows it is encrypted for the user's Windows account; that does not protect it from a program running under the same account. In the browser it is deleted when the tab is closed; if the user chooses to remember it, it stays unencrypted in `localStorage`.

**What does `UNLOCK_ALL = True` mean?**
Intentional: all floors are open, but **levels within a floor** still go in order.

**How is the hotel drawn?**
The building, windows, suitcases and pets are not images but rectangles (`fillRect`) drawn in a loop; the only image is the Python logo on the billboard; the floor is drawn from index `n-1-r`; only visible floors are painted.

**What is signal/slot?**
Qt's notification mechanism: an object emits a signal (`Signal`) and another object's slot (function) is attached with `.connect`. Screens do not know about each other; `PlayPage` wires them together.

**What are hidden examples and why are they there?**
They are extra inputs (`checks.py`) on which the player's code is run after the first output match. Without them `print(492)` would pass the task "compute n + nn + nnn for n = 4" (floor 1, level 6). Four kinds: `podaci` (replaces the starting variable), `poziv` (calls the player's function with other arguments), `stanje` (checks a state, e.g. what was drawn), `zamena` (replaces numbers in the code itself, e.g. 2.5 with 3.5, when the task is only an expression). Desktop and web use the same checker text. Only the two tasks where a given sentence has to be typed do not have them.

**How does the Notebook work?**
`cells.py`: cells share memory in one kernel (browser: one Worker) until RESET is pressed. Cells run in order from a queue; after an error the rest are not run. The cell code is saved in `lab.json`, and `EXPORT` makes an `.ipynb` that opens in Jupyter, Colab and VS Code.

**What if the player writes an endless loop?**
Two safeguards: the STOP button, and `LIMIT`: after 5000 lines or 100,000 characters of output the program stops itself (the same in the browser). Without it the output would flood the message queue.

**How is progress saved and can it be moved?**
`progress.json` (desktop) or `localStorage` (web). The suitcases next to the door export progress to a file and import it back; the format is the same for desktop and web. Import only adds levels, it never removes any.

**How do you know all the tasks are correct?**
`verify_tasks.py` runs every solution and checks that it passes, that the starter code alone does not, that the solution passes the hidden examples while a bare `print` does not (on the 124 tasks that have them), that the quiz answers match the real output, and that `data.js` is up to date.

**What are the known weaknesses?**
See `AUDIT.en.md`. Most findings are fixed; what remains is the duplicated desktop/web logic (partly eased by `verify_tasks.py`) and the fact that Pyodide in the browser has different library versions than the desktop, so the output may differ. On the 19 tasks with only an expression or a model, CHECK needs the numbers from the task to be in the code, so it also rejects a correct solution that writes the same number differently, e.g. `5 / 2` instead of `2.5`; the message then says which number is missing. Admitting them yourself is better than the committee finding them.

---

## 13. Glossary

- **Kernel** – a separate process that executes Python code and returns results as messages.
- **iopub / stdin** – Jupyter channels: kernel output / input requests.
- **Signal / Slot** – Qt mechanism for communication between objects.
- **Pyodide** – Python precompiled to WebAssembly.
- **Web Worker** – a separate browser thread with no access to the page (talks through messages).
- **SSE** – *Server-Sent Events*, a stream of text events over HTTP (streaming of the AI answer).
- **Streaming** – showing the answer in parts while it is still arriving.
- **venv** – an isolated Python environment with its own libraries.

