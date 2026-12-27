"""Code Lab: editor za Python kod sa pravim Jupyter kernelom.

Kod igraca se izvrsava u ZASEBNOM procesu (kernel), pa ne moze da sruci igru, moze da se
prekine (STOP) i restartuje (RESET). Svako pokretanje krece od prazne memorije (CLEAR_VARS).
Komunikacija ide porukama preko jupyter_client-a:
  iopub - ispis kernela (print, rezultati, greske, grafici, status)
  stdin - zahtevi za unos (input())
CodeLab koristi i TaskLab u play.py (dodaje dugme CHECK).
"""

import base64
import html
import queue
import os
import re
from urllib.parse import quote, unquote

from jupyter_client.manager import start_new_kernel
from PySide6.QtCore import QRect, QTimer, Qt, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPixmap, QTextCursor
from PySide6.QtWidgets import (
    QApplication, QFileDialog, QHBoxLayout, QLabel, QLineEdit,
    QPlainTextEdit, QPushButton, QScrollArea, QVBoxLayout, QWidget,
)

import storage
from highlight import PythonHighlighter

# Poruka Matplotlib-a "building the font cache" bi inace usla u ispis i CHECK bi odbio tacno resenje.
# exec_lines se izvrsava pri svakom pokretanju kernela, pa vazi i posle RESET-a.
KERNEL_ARGS = ["--IPKernelApp.exec_lines=__import__('logging').getLogger('matplotlib.font_manager').setLevel(40)"]

# Izvrsava se tiho pre svakog pokretanja: brise promenljive iz proslog, da obrisan kod ne utice na nov.
# Kernel ostaje upaljen, pa se biblioteke ne ucitavaju ponovo (isto radi _run u docs/pyworker.js).
# Beskonacna petlja sa print-om zatrpa red poruka, pa ni STOP ne stigne na red. Zato kernel sam
# zaustavlja program posle granice (isto kao _Out u docs/pyworker.js).
LIMIT = '''
import sys
MAX_LINES, MAX_CHARS = 5000, 100000

class TooMuchOutput(BaseException):
    pass

used = {}
def start(*args):
    # postavlja se pre svake celije, jer noviji IPython posle nje vraca stari write
    used.update(lines=0, chars=0, stopped=False)
    for stream in (sys.stdout, sys.stderr):
        if not hasattr(stream.write, "is_limited"):
            stream.write = limited(stream.write)

def limited(write):
    def f(s):
        if used["stopped"]:
            raise TooMuchOutput
        count = s.count("\\n")
        used["lines"] += count
        used["chars"] += len(s)
        if used["lines"] > MAX_LINES or used["chars"] > MAX_CHARS:
            used["stopped"] = True
            s = s[:len(s) - max(0, used["chars"] - MAX_CHARS)]      # prikazi deo koji staje
            s = "\\n".join(s.split("\\n")[:MAX_LINES - used["lines"] + count])
            write(f"{s}\\n[Program je zaustavljen: previše ispisa. Granica je {MAX_LINES} redova ili "
                  f"{MAX_CHARS} znakova. Ako petlja nema kraj, ispravi je. Ako je tabela velika, ispiši deo, npr. df.head().]\\n")
            raise TooMuchOutput
        return write(s)
    f.is_limited = True
    return f

get_ipython().events.register("pre_run_cell", start)
'''
SET_LIMIT = f"exec({LIMIT!r}, {{'get_ipython': get_ipython}})"

CLEAR_VARS = "__import__('IPython').get_ipython().reset(new_session=False)"

ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")

STYLE = """
QWidget#lab { background: #1d2f4a; }
QScrollArea#taskbox { background: #f4e9c8; border: none; border-bottom: 4px solid #0d1828; }
QLabel#task {
    background: #f4e9c8; color: #101826; padding: 12px;
    font-family: Consolas, 'DejaVu Sans Mono', monospace; font-size: 14px;
}
QPushButton#lbtn {
    background: #ffd43b; color: #101826; border: none;
    padding: 10px 10px; font-size: 8px;
}
QPushButton#lbtn:hover { background: #ffe066; }
QPushButton#lbtn:disabled { background: #7d7a5c; color: #3b3b3b; }
QPushButton#go {
    background: #6bd16b; color: #101826; border: none; padding: 10px 10px; font-size: 8px;
}
QPushButton#go:hover { background: #86e086; }
QPushButton#go:disabled { background: #4c7a55; color: #1d2f4a; }
QPushButton#ghost {
    background: transparent; color: #b9cbe4; border: 2px solid #4a6488;
    padding: 8px 8px; font-size: 8px;
}
QPushButton#ghost:hover { background: #2b4468; }
QPushButton#ghost:disabled { color: #5d7391; border-color: #2f4566; }
QWidget#modes { border: 2px solid #4a6488; }
QPushButton#mode, QPushButton#mode_on { border: none; padding: 8px 8px; font-size: 8px; }
QPushButton#mode { background: transparent; color: #b9cbe4; }
QPushButton#mode:hover { background: #2b4468; }
QPushButton#mode_on { background: #ffd43b; color: #101826; }
QLabel#files { color: #b9cbe4; font: 13px Consolas, 'DejaVu Sans Mono', monospace; }
QLabel#title { color: #ffd43b; font-size: 10px; }
QLabel#subtitle { color: #b9cbe4; font-size: 8px; }
QWidget#strip { background: #26405f; }
/* piksel font necitko crta velika slova sa kvacicom, pa natpisi koriste font koda */
QLabel#section { color: #ffffff; font: bold 13px Consolas, 'DejaVu Sans Mono', monospace; }
QPlainTextEdit#code { background: #101826; color: #e8f1ff; border: none; padding: 8px; }
QPlainTextEdit#out { background: #0a1220; color: #9be28f; border: none; padding: 8px; }
QScrollArea#imgs { background: #0a1220; border: none; }
QWidget#imgbox { background: #0a1220; }
QLineEdit#inp {
    background: #f4e9c8; color: #101826; border: 4px solid #0d1828; padding: 8px;
}
"""


class Gutter(QWidget):
    """Traka sa brojevima linija levo od editora; crta je CodeEdit."""

    def __init__(self, editor):
        super().__init__(editor)
        self.editor = editor

    def paintEvent(self, _e):
        self.editor.paint_gutter()


class CodeEdit(QPlainTextEdit):
    """Editor koda: Ctrl+Enter pokrece kod, Enter cuva uvlacenje (posle ':' dodaje 4 razmaka),
    Tab ubacuje 4 razmaka.
    """
    run_requested = Signal()

    def __init__(self, line_numbers=False):
        super().__init__()
        self.colors = PythonHighlighter(self.document())
        self.gutter = Gutter(self) if line_numbers else None
        if self.gutter:
            self.blockCountChanged.connect(self._fit_gutter)
            self.updateRequest.connect(self._scroll_gutter)
            self._fit_gutter()

    def _fit_gutter(self):
        """Sirina trake sa brojevima prati broj cifara."""
        digits = max(2, len(str(self.blockCount())))
        w = digits * self.fontMetrics().horizontalAdvance("9") + 16
        self.setViewportMargins(w, 0, 0, 0)
        r = self.contentsRect()
        self.gutter.setGeometry(QRect(r.left(), r.top(), w, r.height()))

    def _scroll_gutter(self, _rect, _dy):
        self.gutter.update()

    def setFont(self, font):
        super().setFont(font)
        if self.gutter:
            self._fit_gutter()

    def resizeEvent(self, e):
        super().resizeEvent(e)
        if self.gutter:
            self._fit_gutter()

    def paint_gutter(self):
        """Ispisuje broj pored prvog reda svake linije koda (prelomljena linija ima jedan broj)."""
        p = QPainter(self.gutter)
        p.setPen(QColor("#6f84a3"))
        p.setFont(self.font())
        block = self.firstVisibleBlock()
        shift = self.viewport().y() + self.contentOffset().y() - self.gutter.y()
        while block.isValid():
            top = self.blockBoundingGeometry(block).top() + shift
            if top > self.gutter.height():
                break
            p.drawText(QRect(0, round(top), self.gutter.width() - 8, self.fontMetrics().height()),
                       Qt.AlignRight, str(block.blockNumber() + 1))
            block = block.next()

    def keyPressEvent(self, e):
        """Obrada tastera; sve ostalo prepusta QPlainTextEdit-u."""
        if e.key() in (Qt.Key_Return, Qt.Key_Enter):
            if e.modifiers() & Qt.ControlModifier:
                self.run_requested.emit()
                return
            line = self.textCursor().block().text()
            indent = line[: len(line) - len(line.lstrip())]
            # posle ':' (npr. if, for, def) sledeca linija se uvlaci jos 4 razmaka
            if line.rstrip().endswith(":"):
                indent += "    "
            super().keyPressEvent(e)
            self.insertPlainText(indent)
            return
        if e.key() == Qt.Key_Tab:
            self.insertPlainText("    ")
            return
        super().keyPressEvent(e)


class CodeLab(QWidget):
    """Ceo ekran Code Laba: dugmad, tekst zadatka, editor, izlaz, slike grafika i polje za unos."""
    back = Signal()
    switch_mode = Signal()   # prekidac CODE LAB / NOTEBOOK

    def __init__(self):
        """Gradi izgled i povezuje dugmad. Kernel se NE pokrece ovde nego tek pri prvom koriscenju."""
        super().__init__()
        self.setObjectName("lab")
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setStyleSheet(STYLE)
        self.km = self.kc = None
        self.msg_id = None
        self.running = False
        self._quit_hooked = False

        mono = QFont("Consolas", 12)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(0)

        bar = QHBoxLayout()
        bar.setContentsMargins(8, 8, 8, 8)
        bar.setSpacing(6)
        self.bar = bar
        self.b_back = self._btn("< BACK")
        self.b_run = self._btn("RUN")
        self.b_stop = self._btn("STOP", "ghost")
        self.b_reset = self._btn("RESET", "ghost")
        self.title = QLabel("")
        self.title.setObjectName("title")
        self.subtitle = QLabel("")
        self.subtitle.setObjectName("subtitle")
        names = QVBoxLayout()
        names.setContentsMargins(6, 0, 0, 0)
        names.setSpacing(5)
        names.addWidget(self.title)
        names.addWidget(self.subtitle)
        bar.addWidget(self.b_back)
        bar.addLayout(names)
        bar.addStretch(1)
        lay.addLayout(bar)

        self.task = QLabel("")
        self.task.setObjectName("task")
        self.task.setWordWrap(True)
        # duzi zadaci se skroluju, da editoru uvek ostane mesta
        self.task_box = QScrollArea()
        self.task_box.setObjectName("taskbox")
        self.task_box.setWidgetResizable(True)
        self.task_box.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.task_box.setWidget(self.task)
        lay.addWidget(self.task_box)

        self.code_strip, self.code_bar, self.code_name = self._strip("KOD")
        for b in (self.b_reset, self.b_stop, self.b_run):
            self.code_bar.addWidget(b)
        lay.addWidget(self.code_strip)

        self.code = CodeEdit(line_numbers=True)
        self.code.setObjectName("code")
        self.code.setFont(mono)
        self.code.setTabStopDistance(32)
        lay.addWidget(self.code, 3)

        self.out_strip, self.out_bar, self.out_name = self._strip("ISPIS")
        lay.addWidget(self.out_strip)

        self.out = QPlainTextEdit()
        self.out.setPlaceholderText("Nema ispisa.")
        self.out.setObjectName("out")
        self.out.setReadOnly(True)
        self.out.setFont(mono)
        lay.addWidget(self.out, 2)

        # grafici (matplotlib) se prikazuju kao slike ispod teksta, kao u web verziji
        self.img_box = QWidget()
        self.img_box.setObjectName("imgbox")
        self.img_lay = QVBoxLayout(self.img_box)
        self.img_lay.setContentsMargins(8, 8, 8, 8)
        self.img_lay.setSpacing(8)
        self.imgs = QScrollArea()
        self.imgs.setObjectName("imgs")
        self.imgs.setWidgetResizable(True)
        self.imgs.setMaximumHeight(240)
        self.imgs.setWidget(self.img_box)
        self.imgs.hide()
        lay.addWidget(self.imgs)

        self.inp = QLineEdit()
        self.inp.setObjectName("inp")
        self.inp.setFont(mono)
        self.inp.hide()
        lay.addWidget(self.inp)

        self.b_back.clicked.connect(self.back)
        self.b_run.clicked.connect(self.run)
        self.b_stop.clicked.connect(self.stop)
        self.b_reset.clicked.connect(self.reset)
        self.code.run_requested.connect(self.run)
        self.inp.returnPressed.connect(self._send_input)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self._poll)
        self._set_running(False)

    def _fit_task(self):
        """Visina polja sa zadatkom prati tekst, ali najvise 240 piksela."""
        need = self.task.heightForWidth(self.task_box.viewport().width())
        self.task_box.setFixedHeight(max(48, min(240, need + 4)))

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self._fit_task()

    def _clear_images(self):
        """Brise sve prikazane grafike (pri novom pokretanju ili RESET-u)."""
        while self.img_lay.count():
            w = self.img_lay.takeAt(0).widget()
            if w is not None:
                w.deleteLater()
        self.imgs.hide()

    def _show_image(self, b64):
        """Prikazuje PNG grafik (base64 iz poruke kernela) ispod izlaza."""
        pix = QPixmap()
        if not pix.loadFromData(base64.b64decode(b64), "PNG"):
            return
        label = QLabel()
        label.setPixmap(pix.scaledToWidth(min(pix.width(), 360), Qt.SmoothTransformation))
        self.img_lay.addWidget(label)
        self.imgs.show()

    def _strip(self, name):
        """Traka sa nazivom dela ekrana; vraca (traka, njen layout, natpis)."""
        w = QWidget()
        w.setObjectName("strip")
        w.setAttribute(Qt.WA_StyledBackground, True)
        row = QHBoxLayout(w)
        row.setContentsMargins(10, 6, 8, 6)
        row.setSpacing(6)
        label = QLabel(name)
        label.setObjectName("section")
        row.addWidget(label)
        row.addStretch(1)
        return w, row, label

    def _btn(self, text, kind="lbtn"):
        """Pravi dugme: lbtn = zuto, go = zeleno (glavno), ghost = samo okvir (sporedno)."""
        b = QPushButton(text)
        b.setObjectName(kind)
        b.setCursor(Qt.PointingHandCursor)
        return b

    def _add_modes(self, active):
        """Prekidac CODE LAB / NOTEBOOK gore desno; klik na neaktivnu stranu emituje switch_mode."""
        self.modes = QWidget()
        self.modes.setObjectName("modes")
        self.modes.setAttribute(Qt.WA_StyledBackground, True)
        row = QHBoxLayout(self.modes)
        row.setContentsMargins(2, 2, 2, 2)
        row.setSpacing(0)
        self.mode_btns = {}
        for name in ("CODE LAB", "NOTEBOOK"):
            b = self._btn(name, "mode_on" if name == active else "mode")
            if name != active:
                b.clicked.connect(self.switch_mode)
            row.addWidget(b)
            self.mode_btns[name] = b
        self.bar.addWidget(self.modes)

    def _add_tools(self, export):
        """Red ispod zaglavlja: + CSV, EXPORT i lista sacuvanih fajlova (x uklanja kopiju)."""
        self.tools = QWidget()
        row = QHBoxLayout(self.tools)
        row.setContentsMargins(8, 0, 8, 8)
        row.setSpacing(6)
        self.b_csv = self._btn("+ CSV", "ghost")
        self.b_export = self._btn("EXPORT", "ghost")
        self.b_csv.clicked.connect(self._pick_files)
        self.b_export.clicked.connect(export)
        self.files = QLabel()
        self.files.setObjectName("files")
        self.files.setTextFormat(Qt.RichText)
        self.files.setWordWrap(True)
        self.files.linkActivated.connect(self._remove_file)
        for b in (self.b_csv, self.b_export):
            row.addWidget(b, 0, Qt.AlignTop)
        row.addWidget(self.files, 1)
        self.layout().insertWidget(1, self.tools)

    def show_files(self, note="", bad=False):
        """Osvezava listu fajlova; note je poruka ispod nje."""
        parts = [f'<span style="color:#ffffff">{html.escape(n).replace(" ", "&nbsp;")}</span>'
                 f'&nbsp;<a href="{quote(n)}" style="color:#ff8a8a; text-decoration:none">×</a>'
                 for n in storage.files()]
        text = " &nbsp; ".join(parts)
        if note:
            color = "#ff8a8a" if bad else "#b9cbe4"
            text += ("<br>" if text else "") + f'<span style="color:{color}">{html.escape(note)}</span>'
        self.files.setText(text)

    def _pick_files(self):
        paths, _ = QFileDialog.getOpenFileNames(self, "Dodaj CSV", "", "CSV (*.csv *.tsv *.txt)")
        if paths:
            self.add_files(paths)

    def add_files(self, paths):
        errors = [e for e in map(storage.add_file, paths) if e]
        name = re.split(r"[\\/]", paths[-1])[-1]
        self.show_files(errors[0] if errors else f'Učitaj ga sa: pd.read_csv("{name}")', bool(errors))

    def _remove_file(self, link):
        error = storage.remove_file(unquote(link))
        self.show_files(error or "", bool(error))

    def _save_as(self, name, kind, text):
        """EXPORT: pita gde da sacuva i upisuje tekst."""
        path, _ = QFileDialog.getSaveFileName(self, "Gde da sačuvam?", storage.export_path(name), kind)
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            self.show_files(storage.exported(path))
        except OSError:
            self.show_files("Fajl ne može da se sačuva na tom mestu.", True)

    # ---------- javni deo ----------
    def start(self, title, subtitle, task_text, starter=""):
        """Postavlja naslov, tekst zadatka i pocetni kod; prvi put pokazuje 'Starting Python...'."""
        self.title.setText(title)
        self.subtitle.setText(subtitle)
        self.subtitle.setVisible(bool(subtitle))
        # tekst zadatka moze da sadrzi < i >, zato escape
        body = html.escape(task_text).replace("\n", "<br>")
        self.task.setText(f'<div style="line-height: 130%;">{body}</div>')
        self.task_box.verticalScrollBar().setValue(0)
        QTimer.singleShot(0, self._fit_task)
        self.code.setPlainText(starter)
        self._clear_images()
        self.out.setPlainText("Starting Python..." if not self.kc else "")
        self.code.setFocus()
        QTimer.singleShot(40, self._boot)

    def _boot(self):
        """Pokrece kernel odmah posle prikaza ekrana, da prvo pokretanje koda ne kasni."""
        if self.ensure_kernel() and self.out.toPlainText() == "Starting Python...":
            self.out.clear()

    def ensure_kernel(self):
        """Pokrece kernel ako vec ne radi. km (KernelManager) upravlja procesom, kc (KernelClient)
        salje i prima poruke. Vraca False ako kernel ne moze da se pokrene.
        """
        if self.kc:
            return True
        try:
            # kod igraca ne treba da vidi API kljuc iz okruzenja
            env = {k: v for k, v in os.environ.items() if k not in ("GEMINI_API_KEY", "GOOGLE_API_KEY")}
            where = storage.folder()   # CSV fajlovi se citaju samo po imenu
            self.km, self.kc = start_new_kernel(
                kernel_name="python3", startup_timeout=60, extra_arguments=KERNEL_ARGS, env=env,
                **({"cwd": str(where)} if where else {}))
        except Exception as ex:
            self.out.setPlainText(
                f"Could not start Python kernel:\n{ex}\n\nTry: pip install ipykernel jupyter_client"
            )
            return False
        if not self._quit_hooked:
            app = QApplication.instance()
            if app is not None:
                app.aboutToQuit.connect(self.shutdown)
                self._quit_hooked = True
        self.kc.execute(SET_LIMIT, silent=True)
        # tek kad kernel radi: citaj njegove poruke na svakih 40 ms
        self.timer.start(40)
        return True

    def shutdown(self):
        """Zatvara kanale i gasi kernel (poziva se i pri zatvaranju aplikacije)."""
        try:
            if self.kc:
                self.kc.stop_channels()
        except Exception:
            pass
        try:
            if self.km:
                self.km.shutdown_kernel(now=True)
        except Exception:
            pass
        self.km = self.kc = None
        self.msg_id = None
        self.running = False

    # ---------- dugmad ----------
    def run(self):
        """Salje kod kernelu. execute vraca msg_id po kome kasnije prepoznajemo odgovore."""
        if self.running or not self.ensure_kernel():
            return
        self.out.clear()
        self._clear_images()
        self.kc.execute(CLEAR_VARS, silent=True)
        # msg_id vezuje odgovore kernela za OVO pokretanje
        self.msg_id = self.kc.execute(self.code.toPlainText())
        self._set_running(True)

    def stop(self):
        """Prekida izvrsavanje (kao Ctrl+C); kernel ostaje upaljen."""
        if self.km and self.running:
            try:
                self.km.interrupt_kernel()
            except Exception:
                pass

    def reset(self):
        """Restartuje kernel: potpuno svez Python, i biblioteke se ucitavaju ponovo."""
        if not self.km:
            return
        try:
            self.km.restart_kernel(now=True)
            self.kc.wait_for_ready(timeout=60)
            self.kc.execute(SET_LIMIT, silent=True)
        except Exception as ex:
            self.out.setPlainText(f"Restart failed: {ex}\nPokušavam ponovo da pokrenem kernel...")
            self.shutdown()
            self.ensure_kernel()
            return
        self.msg_id = None
        self._set_running(False)
        self._clear_images()
        self.out.setPlainText("Python restarted.")

    def _set_running(self, on):
        """Ukljucuje/iskljucuje dugmad RUN i STOP; kad izvrsavanje stane, sakriva polje za unos."""
        self.running = on
        self.b_run.setEnabled(not on)
        self.b_stop.setEnabled(on)
        if not on:
            self.inp.hide()

    # ---------- poruke iz kernela ----------
    def _poll(self):
        """Poziva se na svakih 40 ms: ispraznjuje iopub red, pa proverava stdin za input().
        Izuzetak koji nije prazan red znaci da je kernel umro.
        """
        if not self.kc:
            return
        try:
            try:
                while True:
                    self._handle(self.kc.get_iopub_msg(timeout=0))
            except queue.Empty:
                pass
            try:
                msg = self.kc.get_stdin_msg(timeout=0)
                if msg["msg_type"] == "input_request":
                    self._write(msg["content"]["prompt"])
                    self.inp.show()
                    self.inp.setFocus()
            except queue.Empty:
                pass
        except Exception as ex:
            # kernel je verovatno umro: zaustavi polling i resetuj stanje
            self.shutdown()
            self.out.appendPlainText(f"\n[kernel se ugasio: {type(ex).__name__}]")

    def _handle(self, msg):
        """Obradjuje jednu poruku kernela. Poruke koje ne pripadaju trenutnom pokretanju
        (drugi msg_id) se ignorisu.
        """
        if msg["parent_header"].get("msg_id") != self.msg_id:
            return
        t, c = msg["msg_type"], msg["content"]
        if t == "stream":
            self._write(c["text"])
        # execute_result: vrednost poslednjeg izraza (kao u Jupyteru); display_data: slike i ostali prikazi
        elif t in ("execute_result", "display_data"):
            data = c["data"]
            if "image/png" in data:  # grafik: prikazi sliku umesto teksta "<Figure ...>"
                self._show_image(data["image/png"])
            elif data.get("text/plain"):
                self._write(data["text/plain"] + "\n")
        elif t == "error" and c["ename"] != "TooMuchOutput":   # za granicu je poruka vec ispisana
            # traceback dolazi sa ANSI bojama; one se uklanjaju regexom
            self._write(ANSI.sub("", "\n".join(c["traceback"])) + "\n")
        # idle znaci da je kernel zavrsio; iopub je uredjen, pa je sav ispis stigao pre ove poruke
        elif t == "status" and c.get("execution_state") == "idle":
            self._set_running(False)

    def _send_input(self):
        """Enter u polju za unos: ispisuje uneto i salje ga kernelu kao odgovor na input()."""
        text = self.inp.text()
        self.inp.clear()
        self.inp.hide()
        self._write(text + "\n")
        self.kc.input(text)

    def _write(self, text):
        """Dodaje tekst na kraj izlaza i drzi prikaz skrolovan do dna."""
        self.out.moveCursor(QTextCursor.End)
        self.out.insertPlainText(text)
        self.out.moveCursor(QTextCursor.End)

