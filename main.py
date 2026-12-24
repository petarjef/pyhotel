"""Ulazna tacka desktop aplikacije Python Hotel.

Pravi glavni prozor sa tri taba (Lectures, PLAY, Help AI). Svaki tab je zaseban
ekran iz svog modula: lectures.py, play.py, ai.py.
Pokretanje:  python main.py
"""

import sys
import ctypes
import uuid
from pathlib import Path
import storage
from lectures import LecturesPage
from ai import ChatPage
from play import PlayPage
from PySide6.QtCore import QEvent, Qt
from PySide6.QtGui import QFont, QFontDatabase, QIcon
from PySide6.QtWidgets import (
    QApplication, QButtonGroup, QHBoxLayout,
    QPushButton, QStackedWidget, QVBoxLayout, QWidget,
)

BASE = Path(__file__).parent
# Mora da bude isto kao AppUserModelID u installer.iss, inace traka zadataka prikazuje ikonicu Pajtona
APP_ID = "PythonHotel.Desktop"
FONT_PATH = BASE / "assets" / "PressStart2P-Regular.ttf"

STYLE = """
QWidget#root { background: #4672a8; }
QPushButton#tab, QPushButton#play {
    background: #1d2f4a; color: #9fb6d6; border: none;
    border-right: 2px solid #5d7ea8; padding: 0px; font-size: 10px;
}
QPushButton#play { font-size: 14px; color: #ffd43b; }
QPushButton#tab:hover, QPushButton#play:hover { background: #26405f; }
QPushButton#tab:pressed, QPushButton#play:pressed,
QPushButton#tab:checked, QPushButton#play:checked {
    background: #ffd43b; color: #101826;
}
QLabel#page { color: #ffffff; font-size: 12px; }
"""


class MainWindow(QWidget):
    """Glavni prozor: zaglavlje sa tri dugmeta i QStackedWidget ispod njega.
    Klik na dugme menja koji se ekran prikazuje.
    """
    def __init__(self):
        """Gradi zaglavlje (dugmad tabova) i slaze ekrane u stack. Pocetni tab je PLAY."""
        super().__init__()
        self.setObjectName("root")
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setWindowTitle("Python Hotel")
        self.resize(460, 816)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        #Header sa tri taba
        header = QHBoxLayout()
        header.setSpacing(0)
        self.stack = QStackedWidget()
        group = QButtonGroup(self)
        # samo jedan tab moze da bude oznacen u isto vreme
        group.setExclusive(True)

        # (naziv, relativna sirina dugmeta); PLAY je malo siri
        tabs = [("Lectures", 20), ("PLAY", 23), ("Help AI", 20)]
        for i, (title, stretch) in enumerate(tabs):
            btn = QPushButton(title)
            btn.setObjectName("play" if title == "PLAY" else "tab")
            if title == "PLAY":
                btn.setProperty("class", "tab")
            btn.setCheckable(True)
            btn.setFixedHeight(56)
            btn.setCursor(Qt.PointingHandCursor)
            group.addButton(btn, i)
            header.addWidget(btn, stretch)
            # idx=i vezuje trenutni i u lambdu; bez toga bi svi tabovi otvarali poslednji ekran
            btn.clicked.connect(lambda _=False, idx=i: self._open_tab(idx))
            if title == "PLAY":
                btn.setChecked(True)

        #Ekrani
        self.stack.addWidget(LecturesPage())
        self.play = PlayPage()
        self.stack.addWidget(self.play)
        self.stack.addWidget(ChatPage())
        # redosled u stack-u mora da se poklapa sa redosledom dugmadi iznad (0 Lectures, 1 PLAY, 2 Help AI)
        self.stack.setCurrentIndex(1)

        outer.addLayout(header)
        outer.addWidget(self.stack, 1)

    def _open_tab(self, idx):
        """Menja tab. PLAY dok je vec otvoren vraca na hotel; iz drugog taba vraca tamo gde se stalo."""
        if self.stack.currentIndex() == idx == 1:
            self.play.go_home()
        self.stack.setCurrentIndex(idx)

    def event(self, e):
        """Qt pravi nov prozor i kad se prvi put otvori pregledac u Lectures, pa ga
        treba ponovo oznaciti."""
        if e.type() == QEvent.WinIdChange and self.internalWinId():
            try:
                mark_window(self.internalWinId())
            except Exception:   # nije Windows
                pass
        return super().event(e)


def mark_window(hwnd):
    """Upisuje ID, ime i ikonicu igre na sam prozor (Windows).

    Dokovi kao Seelen UI citaju ID samo sa prozora; bez njega prikazuju ikonicu
    programa koji pokrece igru, a to je pythonw.exe.
    """
    class Key(ctypes.Structure):       # PROPERTYKEY
        _fields_ = [("guid", ctypes.c_byte * 16), ("pid", ctypes.c_uint32)]

    class Value(ctypes.Structure):     # PROPVARIANT sa tekstom
        _fields_ = [("vt", ctypes.c_ushort), ("pad", ctypes.c_ushort * 3),
                    ("text", ctypes.c_wchar_p), ("rest", ctypes.c_void_p)]

    def guid(text):
        return (ctypes.c_byte * 16).from_buffer_copy(uuid.UUID(text).bytes_le)

    def method(index, *types):         # metoda COM objekta po rednom broju
        table = ctypes.cast(store, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p)))[0]
        return ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, *types)(table[index])

    store = ctypes.c_void_p()
    get_store = ctypes.windll.shell32.SHGetPropertyStoreForWindow
    get_store.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
    iid = guid("886d8eeb-8cf2-4446-8d02-cdba1dbdcf99")   # IPropertyStore
    if get_store(int(hwnd), ctypes.byref(iid), ctypes.byref(store)) != 0:
        return
    app_model = guid("9f4c2855-9f79-4b39-a8d0-e1d42de1d5f3")   # System.AppUserModel
    set_value = method(6, ctypes.POINTER(Key), ctypes.POINTER(Value))
    for pid, text in (
        (2, f'"{Path(sys.prefix) / "Scripts" / "pythonw.exe"}" "{BASE / "main.py"}"'),  # komanda
        (3, str(BASE / "assets" / "icon.ico")),                                         # ikonica
        (4, "Python Hotel"),                                                            # ime
        (5, APP_ID),                                                                    # ID, uvek poslednji
    ):
        set_value(store, Key(app_model, pid), Value(31, (0, 0, 0), text, None))   # 31 = VT_LPWSTR
    method(7)(store)   # Commit
    method(2)(store)   # Release


def main():
    """Pokrece Qt aplikaciju: ikonica, font Press Start 2P, stil i glavni prozor."""
    try:  # da traka zadataka pokaze nasu ikonicu, a ne Pythonovu
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_ID)
    except Exception:
        pass
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(str(BASE / "assets" / "icon.ico")))

    # font_id == -1 znaci da font nije ucitan; tada ostaje sistemski font
    font_id = QFontDatabase.addApplicationFont(str(FONT_PATH))
    if font_id == -1:
        print("UPOZORENJE: font nije nadjen na putanji:", FONT_PATH)
    else:
        family = QFontDatabase.applicationFontFamilies(font_id)[0]
        app.setFont(QFont(family))
        print("Font ucitan:", family)

    app.setStyleSheet(STYLE)
    window = MainWindow()
    window.show()
    app.aboutToQuit.connect(storage.flush)
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

