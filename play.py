"""Tok igre: hotel -> lista nivoa -> kviz ili zadatak sa kodom (TaskLab).

PlayPage drzi sve ekrane u jednom QStackedWidget-u i povezuje ih signalima:
ekrani samo javljaju sta se desilo, a PlayPage odlucuje sta se dalje prikazuje.
Podaci o zadacima su u tasks.py, a progres u progress.py.
"""

import html
import re

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QFontMetrics
from PySide6.QtWidgets import (
    QGridLayout, QLabel, QLineEdit, QPlainTextEdit, QPushButton,
    QScrollArea, QStackedWidget, QVBoxLayout, QWidget,
)

import checks
import hotel
import progress
import storage
import tasks
from cells import Notebook
from highlight import PythonHighlighter
from hotel import HotelPage
from lab import CodeLab

RESULT_STYLE = """
QLabel#good { color: #86e086; }
QLabel#bad { color: #ff8a8a; }
QLabel#good, QLabel#bad { font: bold 13px Consolas, 'DejaVu Sans Mono', monospace; }
QPlainTextEdit#want { background: #0a1220; color: #ffd43b; border: none; padding: 8px; }
"""

LEVELS_STYLE = """
QWidget#levels { background: #4672a8; }
QLabel#ltitle { color: #ffffff; font-size: 11px; }
QLabel#lnote { color: #ffffff; font-size: 9px; }
QPushButton#back {
    background: #ffd43b; color: #101826; border: none; padding: 10px 12px; font-size: 9px;
}
QPushButton#lv_done, QPushButton#lv_cur, QPushButton#lv_locked {
    border: 4px solid #0d1828; font-size: 14px; color: #101826;
}
QPushButton#lv_done { background: #6bd16b; }
QPushButton#lv_cur { background: #ffd43b; }
QPushButton#lv_locked { background: #aab0ba; color: #6c7380; }
"""

QUIZ_STYLE = """
QWidget#quiz, QWidget#qpage { background: #4672a8; }
QScrollArea#qscroll { border: none; }
QLineEdit#qinp {
    background: #f4e9c8; color: #101826; border: 4px solid #0d1828; padding: 10px;
}
QLabel#qt { color: #ffffff; font-size: 10px; }
QLabel#qq { color: #ffd43b; font-size: 9px; }
QLabel#qmsg { color: #ffffff; font: 15px Consolas, 'DejaVu Sans Mono', monospace; }
QPlainTextEdit#qcode {
    background: #101826; color: #e8f1ff; border: 4px solid #0d1828; padding: 8px;
}
QPushButton#back {
    background: #ffd43b; color: #101826; border: none; padding: 10px 12px; font-size: 9px;
}
QPushButton#opt {
    background: #f4e9c8; color: #101826; border: 4px solid #0d1828;
    padding: 12px; text-align: left;
}
QPushButton#opt:hover { background: #fff3c4; }
QPushButton#opt:checked { background: #ffd43b; }
QPushButton#opt:disabled { color: #101826; }
QPushButton#opt[state="ok"] { background: #dcebc0; border-color: #2f7d3b; }
QPushButton#opt[state="bad"] { background: #b9bcae; color: #5c6266; }
"""


class LevelsPage(QWidget):
    """Ekran sa 12 dugmadi (nivoa) za izabrani sprat."""
    back = Signal()
    level_chosen = Signal(int, int)  # sprat, nivo

    def __init__(self):
        """Pravi dugme < HOTEL, naslov i prazno mesto za mrezu nivoa (puni je show_floor)."""
        super().__init__()
        self.setObjectName("levels")
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setStyleSheet(LEVELS_STYLE)
        self.lay = QVBoxLayout(self)
        self.lay.setContentsMargins(14, 14, 14, 14)
        self.lay.setSpacing(16)

        b = QPushButton("< HOTEL")
        b.setObjectName("back")
        b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(self.back)
        self.lay.addWidget(b, 0, Qt.AlignLeft)

        self.title = QLabel("")
        self.title.setObjectName("ltitle")
        self.title.setWordWrap(True)
        self.lay.addWidget(self.title)

        self.grid_holder = QWidget()
        self.lay.addWidget(self.grid_holder)
        self.lay.addStretch(1)

    def show_floor(self, n):
        """Prikazuje nivoe sprata n. Stanje dugmeta: done (resen), cur (prvi nereseni)
        ili locked (onemogucen), pa se nivoi resavaju redom.
        """
        i = n - 1
        self.title.setText(f"Sprat {n}: {hotel.LESSONS[i]}")
        locked = hotel.floor_state(i) == "locked"
        done = progress.done_count(n)

        # stara mreza se brise i pravi se nova, jer se stanje nivoa menja
        self.grid_holder.deleteLater()
        self.grid_holder = QWidget()
        if not tasks.CODE.get(n):
            box = QVBoxLayout(self.grid_holder)
            note = QLabel("Zadaci za ovaj sprat stizu uskoro.")
            note.setObjectName("lnote")
            note.setWordWrap(True)
            box.addWidget(note)
        else:
            grid = QGridLayout(self.grid_holder)
            grid.setSpacing(12)
            for k in range(hotel.LEVELS):
                lvl = k + 1
                if locked:
                    st = "locked"
                elif progress.is_solved(n, lvl):
                    st = "done"
                elif lvl == done + 1:
                    st = "cur"
                else:
                    st = "locked"
                btn = QPushButton(str(lvl))
                btn.setObjectName("lv_" + st)
                btn.setFixedSize(76, 76)
                if st == "locked":
                    btn.setEnabled(False)
                else:
                    btn.setCursor(Qt.PointingHandCursor)
                    btn.clicked.connect(lambda _=False, l=lvl: self.level_chosen.emit(n, l))
                grid.addWidget(btn, k // 3, k % 3)
        # mesto 2: ispod dugmeta nazad (0) i naslova (1)
        self.lay.insertWidget(2, self.grid_holder)


class QuizPage(QWidget):
    """Kviz sa tri vrste pitanja: jedan tacan odgovor (klik), vise tacnih (oznaci pa PROVERI)
    i odgovor koji se kuca. Tacan odgovor emituje solved, a posle netacnog moze ponovo.
    """
    back = Signal()
    solved = Signal()
    next_clicked = Signal()

    def __init__(self):
        """Gradi ekran u skrolu; dugmad sa odgovorima se prave u load, jer im se broj menja."""
        super().__init__()
        self.setObjectName("quiz")
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setStyleSheet(QUIZ_STYLE)
        self.answer = []
        self.done = False
        self.mono = QFont("Consolas", 12)
        self.mono.setStyleHint(QFont.Monospace)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        scroll = QScrollArea()
        scroll.setObjectName("qscroll")
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        page = QWidget()
        page.setObjectName("qpage")
        scroll.setWidget(page)
        outer.addWidget(scroll)

        lay = QVBoxLayout(page)
        lay.setContentsMargins(14, 14, 14, 14)
        lay.setSpacing(12)

        b = self._button("< BACK")
        b.clicked.connect(self.back)
        lay.addWidget(b, 0, Qt.AlignLeft)

        self.title = QLabel("")
        self.title.setObjectName("qt")
        lay.addWidget(self.title)

        self.question = QLabel("")
        self.question.setObjectName("qq")
        self.question.setWordWrap(True)
        lay.addWidget(self.question)

        self.code = QPlainTextEdit()
        self.code.setObjectName("qcode")
        self.colors = PythonHighlighter(self.code.document())
        self.code.setReadOnly(True)
        self.code.setFont(self.mono)
        lay.addWidget(self.code)

        self.opts = QVBoxLayout()
        self.opts.setSpacing(10)
        lay.addLayout(self.opts)
        self.buttons = []

        self.inp = QLineEdit()
        self.inp.setObjectName("qinp")
        self.inp.setFont(self.mono)
        self.inp.setPlaceholderText("Tvoj odgovor")
        self.inp.returnPressed.connect(self._check)
        lay.addWidget(self.inp)

        self.check_btn = self._button("PROVERI")
        self.check_btn.clicked.connect(self._check)
        lay.addWidget(self.check_btn, 0, Qt.AlignLeft)

        self.msg = QLabel("")
        self.msg.setObjectName("qmsg")
        lay.addWidget(self.msg)

        self.next_btn = self._button("NEXT >")
        self.next_btn.clicked.connect(self.next_clicked)
        lay.addWidget(self.next_btn, 0, Qt.AlignRight)
        lay.addStretch(1)

    def _button(self, text):
        """Zuto dugme."""
        b = QPushButton(text)
        b.setObjectName("back")
        b.setCursor(Qt.PointingHandCursor)
        return b

    def load(self, title, task):
        """Postavlja pitanje iz tasks.py. Nema odgovora -> kuca se; vise tacnih -> oznacavanje."""
        self.title.setText(title)
        # piksel font nema razmak izmedju redova, zato line-height
        self.question.setText(f'<div style="line-height: 170%;">{html.escape(task["question"])}</div>')
        self.code.setVisible(bool(task["code"]))
        self.code.setPlainText(task["code"])
        # visina po broju redova, plus mesto za horizontalni skrol
        rows = task["code"].count("\n") + 1
        self.code.setLineWrapMode(QPlainTextEdit.NoWrap)
        self.code.setFixedHeight(rows * QFontMetrics(self.mono).lineSpacing() + 48)
        self.answer = task["answer"]
        self.done = False
        self.msg.setText("")
        self.next_btn.hide()

        for btn in self.buttons:
            self.opts.removeWidget(btn)
            btn.hide()  # deleteLater brise tek kasnije
            btn.deleteLater()
        self.buttons = []
        typed = task["options"] is None
        multi = not typed and len(self.answer) > 1
        for k, text in enumerate(task["options"] or []):
            btn = QPushButton(text.replace("&", "&&"))  # & bi inace bio precica
            btn.setObjectName("opt")
            btn.setFont(self.mono)
            btn.setMinimumHeight(46)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setCheckable(multi)
            if not multi:
                btn.clicked.connect(lambda _=False, k=k: self._pick(k))
            self.opts.addWidget(btn)
            self.buttons.append(btn)
        self.inp.setVisible(typed)
        self.inp.setReadOnly(False)
        self.inp.clear()
        self.check_btn.setVisible(typed or multi)
        if typed:
            self.inp.setFocus()

    def _finish(self):
        """Tacan odgovor: poruka, NEXT i signal solved."""
        self.done = True
        self.msg.setText("Tačno")
        self.check_btn.hide()
        self.next_btn.show()
        self.solved.emit()

    @staticmethod
    def _mark(btn, state):
        """Oznacava odgovor kao tacan ("ok") ili pogresan ("bad", siv); boje su u QUIZ_STYLE."""
        btn.setProperty("state", state)
        btn.style().unpolish(btn)
        btn.style().polish(btn)

    def _pick(self, k):
        """Klik na odgovor kad je samo jedan tacan."""
        if self.done:
            return
        btn = self.buttons[k]
        if k in self.answer:
            self._mark(btn, "ok")
            self._finish()
        else:
            btn.setEnabled(False)
            self._mark(btn, "bad")
            self.msg.setText("Nije to. Probaj drugi odgovor.")

    def _check(self):
        """PROVERI: poredi ukucan tekst ili skup oznacenih odgovora."""
        if self.done:
            return
        if self.buttons:
            ok = [k for k, b in enumerate(self.buttons) if b.isChecked()] == self.answer
        else:
            ok = norm_answer(self.inp.text()) == norm_answer(self.answer)
        if not ok:
            self.msg.setText("Još nije tačno. Probaj ponovo.")
            return
        for b in self.buttons:
            b.setEnabled(False)
            if b.isChecked():
                self._mark(b, "ok")
        self.inp.setReadOnly(True)
        self._finish()


def norm_answer(s):
    """Ukucan odgovor: visak razmaka i vrsta navodnika nisu bitni (isto u docs/app.js)."""
    s = " ".join(s.replace('"', "'").split())
    return re.sub(r"\s*([,()\[\]{}])\s*", r"\1", s)


def _norm(s):
    """Priprema ispis za poredjenje: skida razmake na kraju linija i prazne linije
    na pocetku i kraju.
    """
    return "\n".join(line.rstrip() for line in s.strip().splitlines())


_NUM = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?![\w.])")


def _canon_nums(s):
    """20 i 20.0 su isti broj (isto kao LENIENT_NUMBERS u docs/app.js)."""
    def fix(m):
        """Ceo broj zapisan sa decimalom (20.0) postaje 20; ostali brojevi ostaju kanonski."""
        v = float(m.group(0))
        if v.is_integer():
            return str(int(v)) if abs(v) < 2 ** 53 else m.group(0)
        return repr(v)
    return _NUM.sub(fix, s)


def same_output(got, expected):
    """True ako se ispis poklapa sa ocekivanim. Poredi se tekst, a zatim i tekst sa
    kanonskim brojevima (20 i 20.0 su isto, kao LENIENT_NUMBERS u docs/app.js).
    """
    a, b = _norm(got), _norm(expected)
    return a == b or _canon_nums(a) == _canon_nums(b)


class TaskLab(CodeLab):
    """Code Lab sa dugmetom CHECK koje poredi output sa ocekivanim."""
    solved = Signal()
    next_clicked = Signal()

    def __init__(self):
        """Dodaje prekidac za notebook (samo u slobodnom labu), CHECK, rezultat i NEXT u traci ISPIS, i trazeni ispis."""
        super().__init__()
        self.setStyleSheet(self.styleSheet() + RESULT_STYLE)
        self.expected = None
        self.checking = False
        self.captured = ""
        self.tests = []        # skriveni primeri (checks.py)
        self.hidden = None     # ispis provere na skrivenim primerima; None = ne radi se
        self.free = False      # True dok je otvoren slobodan lab
        self.plot = None       # crtez posle tacnog resenja (LP zadaci)
        self._add_modes("CODE LAB")
        self._add_tools(self.export)
        self.code.textChanged.connect(self._save)
        self.b_check = self._btn("CHECK", "go")
        self.code_bar.addWidget(self.b_check)
        self.b_check.clicked.connect(self.check)
        self.b_next = self._btn("NEXT >")
        self.verdict = QLabel()
        self.out_bar.insertWidget(1, self.verdict)
        self.out_bar.addWidget(self.b_next)
        self.out_strip.setFixedHeight(42)   # da se ekran ne pomera kad se pojavi NEXT
        self.want_strip, _, _ = self._strip("TRAŽENI ISPIS")
        self.want = QPlainTextEdit()
        self.want.setObjectName("want")
        self.want.setReadOnly(True)
        self.want.setFont(self.out.font())
        lay = self.layout()
        at = lay.indexOf(self.out) + 1
        lay.insertWidget(at, self.want_strip)
        lay.insertWidget(at + 1, self.want, 1)
        self.b_next.hide()
        self._show_result(None)
        self.b_next.clicked.connect(self.next_clicked)

    def _save(self):
        """Kod iz slobodnog laba se cuva i posle zatvaranja igre; kod iz zadataka ne."""
        if self.free:
            storage.put("lab", self.code.toPlainText())

    def export(self):
        """Kod iz slobodnog laba kao .py fajl."""
        code = self.code.toPlainText()
        if code.strip():
            self._save_as("code_lab.py", "Python (*.py)", code)
        else:
            self.show_files("Nema koda za export.", True)

    def _leave_run(self):
        """Pri promeni zadatka zaustavlja kod koji jos radi, da njegov ispis ne udje u nov ekran."""
        self.checking = False
        if self.running:
            self.stop()
            self.msg_id = None
            self._set_running(False)

    def _show_result(self, ok, want=None):
        """Rezultat pise u traci ISPIS. True = tacno, False = netacno, pa se trazeni ispis
        otvara ispod igracevog, None = jos nema provere.
        """
        self.verdict.setVisible(ok is not None)
        self.want_strip.setVisible(ok is False)
        self.want.setVisible(ok is False)
        self.out_name.setText("TVOJ ISPIS" if ok is False else "ISPIS")
        if ok is None:
            return
        self.want.setPlainText(self.expected if want is None else want)
        self.verdict.setText("Tačno" if ok else "Netačno")
        self.verdict.setObjectName("good" if ok else "bad")
        self.verdict.style().unpolish(self.verdict)   # boja zavisi od imena, pa stil mora ponovo
        self.verdict.style().polish(self.verdict)

    def run(self):
        """Nov ispis vise ne odgovara trazenom; "Tacno" ostaje, zbog NEXT-a."""
        if not self.running and self.want.isVisibleTo(self):
            self._show_result(None)
        super().run()

    def reset(self):
        self.hidden = None
        super().reset()
        if self.want.isVisibleTo(self):
            self._show_result(None)

    def load_task(self, title, subtitle, text, starter, expected, plot=None, tests=()):
        """Otvara zadatak: postavlja ocekivani ispis, skrivene primere i pocetni kod."""
        self.hidden = None
        self._leave_run()
        self.tests = list(tests)
        self.free = False
        self.expected = expected
        self.plot = plot
        self.modes.hide()
        self.tools.hide()
        self.b_check.show()
        self.b_next.hide()
        self._show_result(None)
        self.start(title, subtitle, text, starter)

    def load_free(self):
        """Otvara slobodan Code Lab (bez provere, CHECK je sakriven). Kod od ranije ostaje."""
        self.show_files()
        if self.free:
            self.code.setFocus()
            return
        self._leave_run()
        self.expected = self.plot = None
        self.modes.show()
        self.tools.show()
        self.b_check.hide()
        self.b_next.hide()
        self._show_result(None)
        self.start("", "", "CODE LAB: piši Python i pritisni RUN (ili Ctrl+Enter).", storage.get("lab", ""))
        self.free = True

    def check(self):
        """Pokrece kod i usput hvata ispis (captured). Poredjenje sa ocekivanim se radi tek
        kad se izvrsavanje zavrsi (vidi _set_running).
        """
        if self.running or self.expected is None:
            return
        self.captured = ""
        self.checking = True
        self.run()
        if not self.running:
            self.checking = False

    def _write(self, text):
        """Dok traje CHECK, ispis se pored ekrana skuplja i u captured. Ispis provere na
        skrivenim primerima igrac ne vidi.
        """
        if self.hidden is not None:
            self.hidden += text
            return
        if self.checking:
            self.captured += text
        super()._write(text)

    def _set_running(self, on):
        """Kad se izvrsavanje zavrsi tokom CHECK-a, poredi captured sa expected i, ako se
        poklapaju, prikazuje NEXT i emituje solved. hasattr/getattr su potrebni jer se
        metoda prvi put poziva iz CodeLab.__init__, pre nego sto ova polja postoje.
        """
        super()._set_running(on)
        if hasattr(self, "b_check"):
            self.b_check.setEnabled(not on)
        if not on and getattr(self, "checking", False):
            self.checking = False
            if not same_output(self.captured, self.expected):
                self._show_result(False)
            elif self.tests:
                self.hidden = ""
                self.checked = self.code.toPlainText()
                self.msg_id = self.kc.execute(checks.program(self.checked, self.tests), store_history=False, allow_stdin=False)
                self._set_running(True)
            else:
                self._pass()
        elif not on and getattr(self, "hidden", None) is not None:
            text, self.hidden = self.hidden, None
            self._judge(text)

    def _pass(self):
        """Zadatak je resen: NEXT, "Tacno" i crtez ako ga zadatak ima."""
        self.b_next.show()
        self._show_result(True)
        self.solved.emit()
        if self.plot:   # slika stize kao i svaki drugi grafik
            self.msg_id = self.kc.execute(self.plot)
            self._set_running(True)

    def _judge(self, text):
        """Gleda rezultate skrivenih primera i prikazuje prvi koji ne prolazi."""
        results = checks.results(text)
        if results is None:     # STOP ili ugasen kernel
            self._write("\n[Provera je prekinuta.]\n")
            return
        for test, result in zip(self.tests, results):
            if same_output(result["out"], test["expected"]) and not result.get("missing"):
                continue
            self._write("\n" + checks.explain(test, result) + "\n")
            if not result.get("missing"):
                self._show_result(False, test["expected"])
            return
        self._pass()


class PlayPage(QStackedWidget):
    """Upravljac ekrana. Indeksi u stack-u: 0 hotel, 1 nivoi, 2 kviz, 3 lab, 4 notebook."""
    def __init__(self):
        """Pravi ekrane i povezuje signale (ekrani ne znaju jedan za drugog)."""
        super().__init__()
        self.hotel_page = HotelPage()
        self.levels = LevelsPage()
        self.quiz = QuizPage()
        self.lab = TaskLab()
        self.notebook = Notebook()
        for w in (self.hotel_page, self.levels, self.quiz, self.lab, self.notebook):
            self.addWidget(w)
        self.floor = 1
        self.level = 1
        self.free_mode = 3   # sta otvaraju vrata u prizemlju: 3 = Code Lab, 4 = notebook

        # povezivanje signala: sta se desi kad ekran nesto javi
        self.hotel_page.floor_clicked.connect(self._open_floor)
        self.hotel_page.open_lab.connect(lambda: self._open_free(self.free_mode))
        self.levels.back.connect(lambda: self.setCurrentIndex(0))
        self.levels.level_chosen.connect(self._open_level)
        self.quiz.back.connect(self._to_levels)
        self.quiz.solved.connect(self._solved)
        self.lab.back.connect(self._leave_lab)
        self.lab.solved.connect(self._solved)
        self.quiz.next_clicked.connect(self._next)
        self.lab.next_clicked.connect(self._next)
        self.lab.switch_mode.connect(lambda: self._open_free(4))
        self.notebook.switch_mode.connect(lambda: self._open_free(3))
        self.notebook.back.connect(lambda: self.setCurrentIndex(0))

    def go_home(self):
        """Ponovni klik na tab PLAY: hotel, od prizemlja."""
        self.setCurrentIndex(0)
        self.hotel_page.to_ground()

    def _open_floor(self, n):
        """Klik na sprat u hotelu: pamti sprat i prikazuje listu nivoa."""
        self.floor = n
        self._to_levels()

    def _to_levels(self):
        """Osvezava i prikazuje listu nivoa trenutnog sprata."""
        self.levels.show_floor(self.floor)
        self.setCurrentIndex(1)

    def _open_free(self, mode):
        """Slobodan rad bez zadatka: Code Lab (3) ili notebook (4). Izbor se pamti do zatvaranja igre."""
        self.free_mode = mode
        self.setCurrentIndex(mode)
        if mode == 4:
            self.notebook.open()
        else:
            self.lab.load_free()

    def _leave_lab(self):
        """BACK u labu: iz slobodnog Code Laba u hotel, iz zadatka na listu nivoa."""
        if self.lab.free:
            self.setCurrentIndex(0)
        else:
            self._to_levels()

    def _open_level(self, floor, level):
        """Otvara kviz ili zadatak sa kodom, zavisno od tipa koji vraca tasks.get_task."""
        self.floor, self.level = floor, level
        t = tasks.get_task(floor, level)
        title = f"Sprat {floor} - Nivo {level}"
        if t["type"] == "quiz":
            self.quiz.load(title, t)
            self.setCurrentIndex(2)
        else:
            self.lab.load_task(title, hotel.LESSONS[floor - 1], t["text"], t["starter"], t["expected"], t.get("plot"),
                               checks.CHECKS.get((floor, level), ()))
            self.setCurrentIndex(3)

    def _solved(self):
        """Nivo je resen: upisi u progress."""
        progress.mark(self.floor, self.level)

    def _next(self):
        """NEXT: sledeci nivo, a posle 12. nivoa povratak na listu nivoa."""
        if self.level < hotel.LEVELS:
            self._open_level(self.floor, self.level + 1)
        else:
            self._to_levels()

