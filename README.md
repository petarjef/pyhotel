# Python Hotel

An educational game for learning Python. Climb the floors of a pixel-art hotel,
one floor per lesson, by solving quizzes and writing real code.

## How the code editor works

**RUN** runs the code that is in the editor. Nothing is left over from earlier
runs, so code you have deleted no longer has any effect. **STOP** interrupts a
program that is still running, and **RESET** restarts Python. A program that prints
more than 5000 lines (or 100,000 characters) is stopped automatically, because it is
usually a loop that never ends.

In the coding levels, **CHECK** runs your code and compares its output with the
expected one. If they differ, the expected output is shown under yours. In 124 of the
126 tasks it then tries your code on hidden examples (other values, other function
arguments, or what was really drawn), so printing the result by hand is not enough. If one
fails, you see which one. If the task is only an expression, the numbers in your code are
changed, so write them as they are in the task. The other two tasks ask you to type a given sentence.

The switch at the top right of the Code Lab changes between **CODE LAB** and
**NOTEBOOK**. The notebook has cells that share memory, as in Jupyter. Variables
stay until you press **RESET**, so `np.random.seed(1)` can sit in its own cell and
run once. In the browser, **STOP** clears them too.

Your code in the Code Lab and the notebook cells are saved and are there the next
time you open the game. **EXPORT** saves the Code Lab as a `.py` file and the
notebook as an `.ipynb` file that opens in Jupyter, Google Colab and VS Code.
The Windows version, and Chrome and Edge on a computer, ask where to save the file.
Other browsers put it in their downloads folder.

To use your own data, press **+ CSV**, choose a file and read it by name:
`pd.read_csv("data.csv")`. The game keeps its own copy until you remove it with **×**.

**PLAY** at the top takes you back to the hotel. If you come from
Lectures or Help AI, the first click returns to the level you were on.

## Play

| Platform | How |
| --- | --- |
| Browser (any device) | [petarjef.github.io/pyhotel](https://petarjef.github.io/pyhotel/) |
| Windows | Download `PythonHotel_Setup.exe` from the [latest release](https://github.com/petarjef/pyhotel/releases/latest) |

The Windows installer downloads the libraries, and Python too if you don't have
3.12, 3.13 or 3.14, so the first installation takes a few minutes and needs an
internet connection.
Windows may show a "protected your PC" warning because the installer is not
signed. Click **More info**, then **Run anyway**.

## Run from source

You need Python 3.12 or newer.

```bash
python -m venv .venv
.venv\Scripts\activate      # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

After editing `tasks.py`, `checks.py` or `lectures.py` run `python build_web_data.py` (updates the web version)
and `python verify_tasks.py` (checks every task and quiz). More in `documentation/`.

## Features

- **Hotel:** 16 floors that follow the course, with 12 levels each. Floors 1-11 mix quizzes and
  coding tasks. Floors 12-16 (NumPy, Matplotlib, Pandas, Monte Carlo, linear programming) are coding only.
- **Code Lab:** a built-in Python editor with line numbers and syntax colours. It runs on a Jupyter kernel on Windows and on Pyodide in the browser.
- **Notebook:** cells with shared memory, one switch away from the Code Lab.
- **Lectures:** the course book, opened from its website ([dazdejkovic.github.io/OI_25_jb1](https://dazdejkovic.github.io/OI_25_jb1/OI_25_00_uvod.html)). It needs an internet connection.
- **Monty Python:** an AI tutor that answers Python questions.
  It uses Google Gemini with your own free API key (see below).
- **Pets:** when you finish a whole floor, a small dog or a cat (50/50) stands on its name plate.
- **Progress:** saved on your computer. The two suitcases
  in front of the hotel export your progress to a file and import it back, also between the
  Windows and browser versions. Importing only adds levels, it never removes any.
- **Linear programming drawings:** after a correct answer in levels 1-3 of floor 16, the game draws
  the constraints, the feasible region and the optimum.

## Browser version

Nothing to install, it runs in your browser. The first time you run code, the page loads Python, which takes a few seconds. The first time you use NumPy, Matplotlib, Pandas, SciPy or scikit-learn, those libraries are loaded as well, which can take longer on a slow connection. After that it is quick. If your code uses `input()`, type the answers in the box under the editor, one per line. Your progress is saved in your browser, and the Gemini key for the AI tutor stays in your browser too.

CSV files can be up to 20 MB. They are stored in your browser and never leave it. They stay until you remove them or clear the browser's data for this site, so remove them with **×** on a shared computer. In a private window they may last only until you close it.

## Monty Python (AI tutor)

Open **Help AI**, press **ACCOUNT**, then **GET KEY** to create a free Gemini
API key at Google AI Studio, and paste it in. The free tier has usage limits
and may not be available in every region. The key is stored only on your
computer and sent only to Google. The Windows version keeps it encrypted with your
Windows account in `settings.json`, which is not part of this repository. The web
version forgets it when you close the tab, unless you tick the box to remember it in
that browser. **DELETE KEY** removes it.

## Course material

The course book is not included in this repository or in the Windows installer.
It is read online at
[dazdejkovic.github.io/OI_25_jb1](https://dazdejkovic.github.io/OI_25_jb1/OI_25_00_uvod.html).
In the game, the Lectures tab opens its chapters from there, so it needs an
internet connection. The book is by Professors Azdejković, Radojičić and
Stamenković.

## Known issues

None.
