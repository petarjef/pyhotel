"""Notebook: vise celija sa kodom koje dele memoriju, kao u Jupyteru.

Za razliku od Code Laba i zadataka, ovde promenljive OSTAJU izmedju pokretanja: npr.
np.random.seed(1) stoji u svojoj celiji i pokrene se jednom. Brisu se samo na RESET.
Notebook ima svoj kernel, pa mu pokretanja u Code Labu ne brisu promenljive.
Isto postoji u docs/app.js (notebook).
"""

import json

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPlainTextEdit, QScrollArea, QVBoxLayout, QWidget,
)

import storage
from lab import CodeEdit, CodeLab

INTRO = ("NOTEBOOK: ćelije dele memoriju, a promenljive ostaju do RESET-a.\n"
         "Shift+Enter pokreće ćeliju i prelazi na sledeću.")

STYLE = """
QScrollArea#cells, QWidget#cellbox { background: #1d2f4a; border: none; }
QFrame#cell { background: #0a1220; border: 2px solid #0d1828; }
QLabel#count { color: #ffd43b; font-size: 9px; }
QWidget#cellimgs { background: #0a1220; }
"""


class CellEdit(CodeEdit):
    """Editor jedne celije: Shift+Enter pokrece i prelazi na sledecu, Ctrl+Enter samo pokrece."""
    run_and_next = Signal()

    def keyPressEvent(self, e):
        if e.key() in (Qt.Key_Return, Qt.Key_Enter) and e.modifiers() & Qt.ShiftModifier:
            self.run_and_next.emit()
            return
        super().keyPressEvent(e)


class Cell(QFrame):
    """Jedna celija: broj pokretanja, dugmad, editor, ispis i grafici."""

    def __init__(self, nb):
        super().__init__()
        self.setObjectName("cell")
        mono = QFont("Consolas", 12)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(2, 2, 2, 2)
        lay.setSpacing(0)

        head = QHBoxLayout()
        head.setContentsMargins(6, 6, 6, 6)
        head.setSpacing(6)
        self.count = QLabel("[ ]")
        self.count.setObjectName("count")
        self.b_run = nb._btn("RUN")
        self.b_up = nb._btn("UP", "ghost")
        self.b_down = nb._btn("DOWN", "ghost")
        self.b_del = nb._btn("DELETE", "ghost")
        head.addWidget(self.count)
        head.addStretch(1)
        for b in (self.b_up, self.b_down, self.b_del, self.b_run):
            head.addWidget(b)
        lay.addLayout(head)

        self.code = CellEdit()
        self.code.setObjectName("code")
        self.out = QPlainTextEdit()
        self.out.setObjectName("out")
        self.out.setReadOnly(True)
        for w, low, high in ((self.code, 2, None), (self.out, 1, 14)):
            w.setFont(mono)
            w.setTabStopDistance(32)
            self._auto_height(w, low, high)
            lay.addWidget(w)
        self.out.hide()

        self.imgs = QWidget()
        self.imgs.setObjectName("cellimgs")
        self.img_lay = QVBoxLayout(self.imgs)
        self.img_lay.setContentsMargins(8, 8, 8, 8)
        self.imgs.hide()
        lay.addWidget(self.imgs)

    @staticmethod
    def _auto_height(w, low, high):
        """Visina polja prati broj redova: najmanje low, najvise high (None = bez granice)."""
        def fit(size):
            # visina dokumenta u QPlainTextEdit-u se meri u redovima, a ne u pikselima
            rows = max(low, int(size.height()))
            if high:
                rows = min(high, rows)
            w.setFixedHeight(rows * w.fontMetrics().lineSpacing() + 2 * 8 + 10)
        w.document().documentLayout().documentSizeChanged.connect(fit)
        fit(w.document().size())


class Notebook(CodeLab):
    """Lista celija nad jednim kernelom. Kernel, ispis, STOP i input() su nasledjeni iz CodeLab-a:
    self.out, self.imgs i self.img_lay pokazuju na celiju koja se trenutno izvrsava.
    """

    def __init__(self):
        super().__init__()
        self.setStyleSheet(self.styleSheet() + STYLE)
        self.cells = []
        self.loaded = False  # tek posle ucitavanja se izmene cuvaju
        self.queue = []      # celije koje cekaju da se pokrenu
        self.active = None   # celija koja se izvrsava ili je poslednja izvrsena
        self.n = 0
        self._own = (self.out, self.imgs, self.img_lay)
        for w in (self.b_run, self.code, self.out, self.out_strip, self.title, self.subtitle):
            w.hide()

        self.b_add = self._btn("+ CELL")
        self.b_all = self._btn("RUN ALL")
        self.code_name.setText("ĆELIJE")
        for b in (self.b_add, self.b_all):
            self.code_bar.addWidget(b)
        self._add_modes("NOTEBOOK")
        self._add_tools(self.export)
        self.b_add.clicked.connect(lambda: self.add_cell().code.setFocus())
        self.b_all.clicked.connect(lambda: self.enqueue(self.cells))

        self.box = QWidget()
        self.box.setObjectName("cellbox")
        self.box_lay = QVBoxLayout(self.box)
        self.box_lay.setContentsMargins(8, 8, 8, 8)
        self.box_lay.setSpacing(8)
        self.box_lay.addStretch(1)
        self.area = QScrollArea()
        self.area.setObjectName("cells")
        self.area.setWidgetResizable(True)
        self.area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.area.setWidget(self.box)
        self.layout().insertWidget(self.layout().indexOf(self.inp), self.area, 1)
        for text in [t for t in storage.get("notebook", []) if isinstance(t, str)] or [""]:
            self.add_cell(text=text)
        self.loaded = True

    def open(self):
        """Poziva se pri svakom ulasku; celije i promenljive od ranije ostaju."""
        self._note()
        self.show_files()
        self.cells[0].code.setFocus()
        QTimer.singleShot(40, self._boot)

    def _boot(self):
        """Pokrece kernel odmah po ulasku; ako ne uspe, razlog pise iznad celija."""
        if not self.kc and not self.ensure_kernel():
            self._note(self.out.toPlainText())

    def _note(self, extra=""):
        self.task.setText(INTRO + (f"\n{extra}" if extra else ""))
        QTimer.singleShot(0, self._fit_task)

    # ---------- celije ----------
    def _save(self):
        """Cuva kod svih celija (ispisi i promenljive se ne cuvaju)."""
        if self.loaded:
            storage.put("notebook", [c.code.toPlainText() for c in self.cells])

    def export(self):
        """Pravi .ipynb koji otvaraju Jupyter, Colab i VS Code (isto kao toIpynb u docs/app.js)."""
        cells = [{"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [],
                  "source": c.code.toPlainText()} for c in self.cells if c.code.toPlainText().strip()]
        if not cells:
            self.show_files("Nema koda za export.", True)
            return
        kernel = {"display_name": "Python 3", "language": "python", "name": "python3"}
        self._save_as("notebook.ipynb", "Jupyter notebook (*.ipynb)", json.dumps(
            {"cells": cells, "metadata": {"kernelspec": kernel}, "nbformat": 4, "nbformat_minor": 4},
            ensure_ascii=False, indent=1))

    def add_cell(self, after=None, text=""):
        """Dodaje celiju na kraj ili ispod zadate."""
        c = Cell(self)
        i = self.cells.index(after) + 1 if after else len(self.cells)
        self.cells.insert(i, c)
        self.box_lay.insertWidget(i, c)
        c.code.setPlainText(text)
        c.code.textChanged.connect(self._save)
        self._save()
        c.b_run.clicked.connect(lambda: self.enqueue([c]))
        c.code.run_requested.connect(lambda: self.enqueue([c]))
        c.code.run_and_next.connect(lambda: self._run_and_next(c))
        c.b_up.clicked.connect(lambda: self.move_cell(c, -1))
        c.b_down.clicked.connect(lambda: self.move_cell(c, 1))
        c.b_del.clicked.connect(lambda: self.delete_cell(c))
        # raspored se racuna tek kad se vrati u petlju dogadjaja
        QTimer.singleShot(0, lambda: c in self.cells and self.area.ensureWidgetVisible(c))
        return c

    def move_cell(self, c, d):
        i = self.cells.index(c)
        if not 0 <= i + d < len(self.cells):
            return
        self.cells.insert(i + d, self.cells.pop(i))
        self.box_lay.removeWidget(c)
        self.box_lay.insertWidget(i + d, c)
        self._save()

    def delete_cell(self, c):
        """Brise celiju (ne i njene promenljive). Celija koja se izvrsava mora prvo da stane."""
        if c is self.active and self.running:
            return
        if c is self.active:
            self._attach(None)
        if c in self.queue:
            self.queue.remove(c)
        self.cells.remove(c)
        self.box_lay.removeWidget(c)
        c.hide()
        c.deleteLater()
        if not self.cells:
            self.add_cell()
        self._save()

    def _run_and_next(self, c):
        self.enqueue([c])
        i = self.cells.index(c) + 1
        nxt = self.cells[i] if i < len(self.cells) else self.add_cell()
        nxt.code.setFocus()
        self.area.ensureWidgetVisible(nxt)

    # ---------- izvrsavanje ----------
    def enqueue(self, cells):
        """Stavlja celije u red; izvrsavaju se jedna po jedna, istim redom."""
        for c in cells:
            if c not in self.queue and not (c is self.active and self.running):
                self.queue.append(c)
                c.count.setText("[*]")
        self._next()

    def _next(self):
        if self.running or not self.queue:
            return
        c = self.queue.pop(0)
        self._attach(c)
        self._clear_images()
        self.out.clear()
        self.out.hide()
        if not self.ensure_kernel():
            self.out.show()
            c.count.setText("[ ]")
            self._drop_queue()
            return
        self.msg_id = self.kc.execute(c.code.toPlainText())
        self._set_running(True)

    def _attach(self, c):
        """Usmerava ispis i slike na celiju c (None = nijedna)."""
        self.active = c
        self.out, self.imgs, self.img_lay = (c.out, c.imgs, c.img_lay) if c else self._own

    def _drop_queue(self):
        for c in self.queue:
            c.count.setText("[ ]")
        self.queue.clear()

    def _write(self, text):
        if self.active:
            self.out.show()
        super()._write(text)

    def _handle(self, msg):
        """Posle greske (i posle STOP-a) preostale celije se ne pokrecu, kao u Jupyteru."""
        if msg["msg_type"] == "error" and msg["parent_header"].get("msg_id") == self.msg_id:
            self._drop_queue()
        super()._handle(msg)

    def _set_running(self, on):
        """Kad celija zavrsi, upisuje njen broj i pokrece sledecu iz reda."""
        finished = self.running and not on
        super()._set_running(on)
        if finished and self.active:
            self.n += 1
            self.active.count.setText(f"[{self.n}]")
            self._next()

    def shutdown(self):
        """Kernel se gasi (ili je umro): nista vise ne ceka i nema zapamcenih promenljivih."""
        super().shutdown()
        self.b_stop.setEnabled(False)
        self._forget()

    def _forget(self):
        self._drop_queue()
        self.n = 0
        for c in self.cells:
            c.count.setText("[ ]")

    def reset(self):
        """Svez Python: kod i ispisi ostaju, a brojevi celija i promenljive se brisu."""
        self.running = False
        self._drop_queue()
        self._attach(None)
        super().reset()
        self._own[0].hide()
        self._forget()
        if self.kc:
            self._note("Python je restartovan: pokreni ćelije ponovo.")
        else:
            self._note(self._own[0].toPlainText())
