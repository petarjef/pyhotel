"""Crtanje hotela (piksel-art) i klikovi na spratove.

Nema slika: zgrada, prozori, table i oblaci crtaju se pravougaonicima (QPainter).
Svaki sprat je jedna lekcija (nazivi su u tasks.FLOORS).
Sprat se racuna odozdo: prizemlje je sprat 1, a na ekranu se crta od vrha.
"""

from pathlib import Path
import random
from PySide6.QtCore import QPoint, QPropertyAnimation, QRect, Qt, QTimer, Signal
from PySide6.QtGui import (
    QColor, QFont, QFontMetrics, QLinearGradient, QPainter,
    QPixmap, QPolygon,
)
from PySide6.QtWidgets import (
    QApplication, QFileDialog, QLabel, QPushButton, QScrollArea, QVBoxLayout, QWidget,
)

import progress
import storage
import tasks

BASE = Path(__file__).parent

# ---- Podaci ----
LESSONS = tasks.FLOORS  # nazivi spratova, redom od prizemlja
LEVELS = 12        # nivoa po spratu

# ---- Boje ----
DARK = "#0d1828"
BRICK, BRICK_D = "#b5523b", "#8a3b2a"
ROOF_BG, LEDGE = "#8a3b2a", "#5c2a1e"
SIGN_BG = "#7d9cc4"   # BILBORD: boja pozadine (menjaj ovde)
SIGN_HI = "#101826"   # svetlija ivica unutar bilborda
PAPER, INK = "#f4e9c8", "#101826"

# ---- Mere ----
W = 320
BX, BW = 32, 256      # pozicija i sirina zgrade
FLOOR_H = 96
TOP, ANT_H, SIGN_H, SIGN_W, ROOF_H, LOBBY_H = 100, 22, 62, 190, 20, 112

STARS = [(20, 30, 2), (90, 80, 2), (160, 20, 3), (60, 140, 2), (210, 110, 2)]
# kofer: x, boja, svetla ivica, boja strelice
CASES = {"EXPORT": (20, "#8a5a2b", "#b57a3f", "#6bd16b"), "IMPORT": (210, "#2f6f8f", "#4f97b8", "#ffd43b")}
# ljubimac na tabli poslednjeg zavrsenog sprata: telo, dva polozaja repa i boje; jedan znak je 2x2 piksela
PETS = {
    "cat": ([
        "..D......D..",
        ".DaD....DaD.",
        ".DpaDDDDapD.",
        ".DaaaaaaaaD.",
        ".DaeaaaaeaD.",
        ".DaaappaaaD.",
        "..DawwwwaD..",
        "..DDaaaaDD..",
        ".DaaaaaaaaD.",
        ".DaabaabaaD.",
        ".DaaaaaaaaD.",
        ".DawwDDwwaD.",
        "..DDDDDDDD..",
    ],
            [[".DD.", "DaaD", ".DaD", ".DaD", "DaaD", "aaD.", "DD.."], ["DD..", "aaD.", "DaaD", ".DaD", "DaaD", "aaD.", "DD.."]],
            {"D": "#0d1828", "a": "#aab3c2", "b": "#7c8698", "w": "#ffffff", "p": "#ff9db5", "e": "#2f8f4e"}),
    "dog": ([
        "...DDDDDD...",
        ".DDaaaaaaDD.",
        "DbbaaaaaabbD",
        "DbbaeaaeabbD",
        "DbbaaaaaabbD",
        "DbDawDDwaDbD",
        ".D.DwppwD.D.",
        "...DDaaDD...",
        "..DaaaaaaD..",
        ".DaaaaaaaaD.",
        ".DaawwwwaaD.",
        ".DawwDDwwaD.",
        "..DDDDDDDD..",
    ],
            [["....", ".DD.", "DaaD", "DaaD", "aaD.", "aD..", "D..."], ["....", "....", ".DDD", "DaaD", "aaaD", "aDD.", "D..."]],
            {"D": "#0d1828", "a": "#f0d9a8", "b": "#8a5a2b", "w": "#ffffff", "p": "#ff7f9a", "e": "#101826"}),
}
CLOUDS = [(70, 1.0, 0), (230, 0.7, 380)]  # (y, velicina, pocetni pomak)


def fr(p, x, y, w, h, color):
    """Popunjen pravougaonik (fillRect); koordinate se zaokruzuju na cele piksele."""
    p.fillRect(int(x), int(y), int(w), int(h), QColor(color))


def floor_done(i):
    """True ako su svih 12 nivoa sprata resena. i je indeks sprata (0 = prvi sprat)."""
    return progress.done_count(i + 1) >= LEVELS


UNLOCK_ALL = True  # namerno: svi spratovi otkljucani; konfete tek kad se zavrse svi


def floor_state(i):
    """'done' (zeleno), 'cur' (zuto) ili 'locked' (sivo). Dok je UNLOCK_ALL = True
    niko nije zakljucan; nivoi unutar sprata i dalje idu redom.
    """
    if floor_done(i):
        return "done"
    if UNLOCK_ALL:
        return "cur"
    return "cur" if all(floor_done(k) for k in range(i)) else "locked"

def all_done():
    """True kad su resena sva 12 nivoa na svim spratovima koji imaju zadatke (tada ide konfeti)."""
    floors = [i for i in range(len(LESSONS)) if tasks.CODE.get(i + 1)]
    return bool(floors) and all(floor_done(i) for i in floors)


class Hotel(QWidget):
    """Jedan veliki widget sa celom zgradom (fiksne velicine), smesten u QScrollArea.
    Emituje floor_clicked(n) pri kliku na sprat i door_clicked pri kliku na vrata.
    """
    floor_clicked = Signal(int)
    door_clicked = Signal()
    case_clicked = Signal(str)   # "EXPORT" ili "IMPORT"

    def __init__(self):
        """Racuna y-koordinate delova zgrade (antena, bilbord, krov, spratovi, prizemlje)
        i ukupnu visinu widgeta.
        """
        super().__init__()
        self.n = len(LESSONS)
        self.y_ant = TOP
        self.y_sign = TOP + ANT_H - 2
        self.y_roof = self.y_sign + SIGN_H - 4
        self.y_floors = self.y_roof + ROOF_H
        self.y_lobby = self.y_floors + self.n * FLOOR_H
        self.setFixedSize(W, self.y_lobby + LOBBY_H)
        self.setMouseTracking(True)
        self.door_hover = False
        self.case_hover = None
        self.tick = 0
        self.confetti = []

        base = QFont(QApplication.font())
        self.f8 = QFont(base)
        self.f8.setPixelSize(8)
        self.f16 = QFont(base)
        self.f16.setPixelSize(16)
        logo = QPixmap(str(BASE / "assets" / "python_logo.png"))
        self.logo = logo.scaled(36, 36, Qt.KeepAspectRatio, Qt.SmoothTransformation)

    def step_confetti(self, tick):
        """Jedan korak animacije konfeta. Na svakih 85 tikova (oko 5 s), ako je sve zavrseno,
        izlazi novi talas; cestice se krecu brzinom, a vertikalna brzina raste (gravitacija).
        """
        self.tick = tick
        if tick % 85 == 0 and all_done():  # novi talas na svakih ~5 sekundi
            cx = W // 2
            # konfeti izlaze iz oba kraja bilborda, na levo (-1) i na desno (1)
            for sx, direction in ((cx - SIGN_W // 2, -1), (cx + SIGN_W // 2, 1)):
                for _ in range(24):
                    self.confetti.append([
                        sx, self.y_sign,
                        direction * random.uniform(0.5, 4),
                        random.uniform(-9, -4),
                        random.choice(["#ffd43b", "#d6336c", "#4b8bbe", "#6bd16b", "#ffffff", "#ff7a1a"]),
                        random.choice((4, 6)),
                    ])
        if not self.confetti:
            return
        for c in self.confetti:
            c[0] += c[2]
            c[1] += c[3]
            c[3] += 0.35  # gravitacija
        self.confetti = [c for c in self.confetti if c[1] < self.y_sign + 260]

    # ---------- crtanje ----------
    def paintEvent(self, ev):
        """Crta zgradu. Sprat i tabla se crtaju u dve petlje da tabla uvek bude iznad cigala."""
        p = QPainter(self)
        cx = W // 2
        top, bot = ev.rect().top(), ev.rect().bottom()

        if top < self.y_floors + 4:
            self._paint_top(p, cx)

        for r in range(self.n):
            y = self.y_floors + r * FLOOR_H
            # preskace se sprat koji nije u vidljivom delu (ev.rect()), zbog brzine
            if y > bot + 12 or y + FLOOR_H < top - 12:
                continue
            self._paint_floor(p, y, self.n - 1 - r)

        for r in range(self.n):
            y = self.y_floors + r * FLOOR_H
            if y > bot + 32 or y + FLOOR_H < top - 12:     # ljubimac viri 30 piksela iznad sprata
                continue
            self._paint_plate(p, y, self.n - 1 - r)

        if bot > self.y_lobby - 20:
            self._paint_lobby(p, cx)
        for x, y, _vx, _vy, color, size in self.confetti:
            p.fillRect(int(x), int(y), size, size, QColor(color))
        p.end()

    def _paint_top(self, p, cx):
        """Antena, krov i bilbord sa logom i natpisom PYTHON."""
        fr(p, cx - 3, self.y_ant, 6, ANT_H, DARK)  # antena

        # krov + ispust
        rx, ry = cx - 136, self.y_roof
        fr(p, rx, ry, 272, ROOF_H, DARK)
        fr(p, rx + 4, ry + 4, 264, ROOF_H - 8, ROOF_BG)
        lx = cx - 144
        fr(p, lx, ry + 10, 288, 10, DARK)
        fr(p, lx + 4, ry + 10, 280, 6, LEDGE)

        # bilbord
        x, y = cx - SIGN_W // 2, self.y_sign
        fr(p, x + 6, y + 6, SIGN_W, SIGN_H, DARK)
        fr(p, x, y, SIGN_W, SIGN_H, DARK)
        fr(p, x + 4, y + 4, SIGN_W - 8, SIGN_H - 8, SIGN_HI)
        fr(p, x + 7, y + 7, SIGN_W - 14, SIGN_H - 14, SIGN_BG)
        if not self.logo.isNull():
            p.drawPixmap(x + 18, y + (SIGN_H - 36) // 2, self.logo)
        p.setFont(self.f16)
        tx, ty = x + 18 + 36 + 12, y + SIGN_H // 2 + 8
        p.setPen(QColor(DARK))
        p.drawText(tx + 3, ty + 3, "PYTHON")
        p.setPen(QColor("#ffffff"))
        p.drawText(tx, ty, "PYTHON")

    def _paint_floor(self, p, y, i):
        """Jedan sprat: cigle, tri prozora i tamni okvir. Zakljucan sprat je zatamnjen."""
        state = floor_state(i)
        x = BX
        fr(p, x, y, BW, FLOOR_H, BRICK)
        for by in range(0, FLOOR_H, 16):
            fr(p, x, y + by, BW, 4, BRICK_D)
        for k, by in enumerate(range(0, FLOOR_H, 32)):
            for bx in range((k % 2) * 32, BW, 64):
                fr(p, x + bx, y + by, 4, 32, BRICK_D)
        if state == "locked":
            p.fillRect(x, y, BW, FLOOR_H, QColor(0, 0, 0, 70))
        fr(p, x, y, 4, FLOOR_H, DARK)
        fr(p, x + BW - 4, y, 4, FLOOR_H, DARK)
        fr(p, x, y + FLOOR_H - 4, BW, 4, DARK)

        # x-pozicije tri prozora na spratu
        for wx in (28, 106, 184):
            X, Y = x + wx, y + 23
            if state == "locked":
                fill, shade, hi = "#243246", "#1a2433", None
            else:
                fill = "#ffd43b"
                shade, hi = "#e0a800", "#fff3a8"
            fr(p, X, Y, 44, 50, DARK)
            fr(p, X + 4, Y + 4, 36, 42, fill)
            if hi:
                fr(p, X + 4, Y + 4, 36, 4, hi)
                fr(p, X + 4, Y + 4, 4, 42, hi)
            fr(p, X + 4, Y + 38, 36, 8, shade)
            fr(p, X + 20, Y, 4, 50, DARK)

    def _paint_plate(self, p, y, i):
        """Tabla sa brojem i nazivom lekcije (skracen ako je predugacak) i znacka n/12."""
        state = floor_state(i)
        p.setFont(self.f8)
        fm = QFontMetrics(self.f8)
        txt = fm.elidedText(f"{i + 1}. {LESSONS[i]}", Qt.ElideRight, BW - 60)
        bw, bh = fm.horizontalAdvance(txt) + 24, 30
        bx, by = W // 2 - bw // 2, y - 4
        color = {"cur": "#ffd43b", "done": "#6bd16b", "locked": "#8b8f98"}[state]
        fr(p, bx + 3, by + 3, bw, bh, DARK)
        fr(p, bx, by, bw, bh, DARK)
        fr(p, bx + 4, by + 4, bw - 8, bh - 8, color)
        p.setPen(QColor(INK))
        p.drawText(QRect(bx + 4, by + 4, bw - 8, bh - 8), Qt.AlignCenter, txt)

        # brojac nivoa
        n_done = progress.done_count(i + 1)
        badge = f"{n_done}/{LEVELS}"
        bw2 = fm.horizontalAdvance(badge) + 12
        bx2, by2 = BX + BW - 4 - 8 - bw2, y + FLOOR_H - 4 - 6 - 18
        fr(p, bx2, by2, bw2, 18, DARK)
        p.setPen(QColor("#ffffff"))
        p.drawText(QRect(bx2, by2, bw2, 18), Qt.AlignCenter, badge)
        if progress.pet and progress.pet[0] == i + 1:
            self._paint_pet(p, bx, by, progress.pet[1])

    def _paint_pet(self, p, bx, by, kind):
        """Pas ili macka stoji na tabli (bx, by je njen gornji levi ugao), izmedju prva dva prozora
        sprata iznad, a na kratkoj tabli uz njen levi kraj. Rep se pomera svake sekunde.
        """
        body, tails, colors = PETS[kind]
        x, y = max(BX + 74, bx + 2), by - len(body) * 2
        for rows, dx, dy in ((tails[self.tick // 16 % 2], 10, 6), (body, 0, 0)):
            for r, row in enumerate(rows):
                for c, ch in enumerate(row):
                    if ch != ".":
                        fr(p, x + (c + dx) * 2, y + (r + dy) * 2, 2, 2, colors[ch])

    def _paint_lobby(self, p, cx):
        """Prizemlje sa natpisom CODE LAB i vratima."""
        lx, ly = cx - 152, self.y_lobby
        fr(p, lx, ly, 304, LOBBY_H, DARK)
        fr(p, lx + 4, ly + 4, 296, LOBBY_H - 8, "#7a3322")
        fr(p, lx - 4, ly, 312, 12, DARK)
        fr(p, lx, ly + 4, 304, 4, LEDGE)

        p.setFont(self.f8)
        tw = QFontMetrics(self.f8).horizontalAdvance("CODE LAB")
        p.setPen(QColor("#000000"))
        p.drawText(cx - tw // 2 + 2, ly + 34 + 2, "CODE LAB")
        p.setPen(QColor("#ffd43b"))
        p.drawText(cx - tw // 2, ly + 34, "CODE LAB")

        d = self._door_rect()
        fr(p, d.x(), d.y(), 64, 72, DARK)
        fr(p, d.x() + 4, d.y() + 4, 56, 64, "#34506f" if self.door_hover else "#243246")
        # zuti okvir vrata: gore, dole, levo, desno
        for rx, ry, rw, rh in ((4, 4, 56, 4), (4, 64, 56, 4), (4, 4, 4, 64), (56, 4, 4, 64)):
            fr(p, d.x() + rx, d.y() + ry, rw, rh, "#ffd43b")
        fr(p, d.x() + 46, d.y() + 40, 6, 6, "#ffd43b")
        for name in CASES:
            self._paint_case(p, name)

    def _case_rect(self, name):
        """Kofer: EXPORT levo od vrata, IMPORT desno."""
        return QRect(CASES[name][0], self.y_lobby + 58, 90, 50)

    def _paint_case(self, p, name):
        """Kofer sa nalepnicom; strelica iznad njega pokazuje da li napredak izlazi ili ulazi."""
        _, color, light, arrow = CASES[name]
        r = self._case_rect(name)
        over = self.case_hover == name
        x, y = r.x(), r.y() - (3 if over else 0)
        fr(p, x + 31, y - 8, 28, 10, DARK)       # drska
        fr(p, x + 35, y - 4, 20, 6, "#7a3322")
        fr(p, x, y, 90, 50, DARK)
        fr(p, x + 4, y + 4, 82, 42, color)
        fr(p, x + 4, y + 4, 82, 4, light)
        for cx, cy in ((4, 4), (78, 4), (4, 38), (78, 38)):   # metalni uglovi
            fr(p, x + cx, y + cy, 8, 8, "#d9b45b")
        fr(p, x + 9, y + 11, 72, 28, DARK)
        fr(p, x + 11, y + 13, 68, 24, "#fff3c4" if over else PAPER)
        p.setFont(self.f8)
        p.setPen(QColor(INK))
        p.drawText(QRect(x + 11, y + 13, 68, 12), Qt.AlignCenter, name)
        p.drawText(QRect(x + 11, y + 25, 68, 12), Qt.AlignCenter, "PROGRESS")
        bob = self.tick // 6 % 3
        up = name == "EXPORT"
        ay = y - 24 + (-bob if up else bob)
        for k in range(4):                       # vrh strelice, pa telo
            fr(p, x + 45 - (k + 1) * 2, ay + (k if up else 9 - k) * 2 - (0 if up else 6), (k + 1) * 4, 2, arrow)
        fr(p, x + 43, ay + (8 if up else -2), 4, 8, arrow)

    # ---------- mis ----------
    def _door_rect(self):
        """Pravougaonik vrata (za crtanje i za proveru klika)."""
        return QRect(W // 2 - 32, self.y_lobby + 36, 64, 72)

    def _floor_at(self, pos):
        """Pretvara poziciju misa u indeks sprata (0 = prvi sprat) ili None ako nije na spratu.
        Red r odozgo odgovara spratu n-1-r.
        """
        if not (BX <= pos.x() < BX + BW) or pos.y() < self.y_floors:
            return None
        r = (pos.y() - self.y_floors) // FLOOR_H
        return self.n - 1 - r if r < self.n else None

    def mouseMoveEvent(self, ev):
        """Menja kursor (ruka / zabranjeno) i osvetljava vrata kad je mis iznad njih."""
        pos = ev.position().toPoint()
        over_door = self._door_rect().contains(pos)
        self.case_hover = self._case_at(pos)
        i = self._floor_at(pos)
        if over_door or self.case_hover or (i is not None and floor_state(i) != "locked"):
            self.setCursor(Qt.PointingHandCursor)
        elif i is not None:
            self.setCursor(Qt.ForbiddenCursor)
        else:
            self.setCursor(Qt.ArrowCursor)
        if over_door != self.door_hover:
            self.door_hover = over_door
            self.update(self._door_rect())

    def _case_at(self, pos):
        return next((name for name in CASES if self._case_rect(name).contains(pos)), None)

    def leaveEvent(self, ev):
        """Mis je napustio widget: ugasi osvetljenje vrata i kofera."""
        self.case_hover = None
        if self.door_hover:
            self.door_hover = False
            self.update(self._door_rect())

    def mousePressEvent(self, ev):
        """Levi klik: vrata otvaraju Code Lab, sprat otvara listu nivoa (ako nije zakljucan)."""
        if ev.button() != Qt.LeftButton:
            return
        pos = ev.position().toPoint()
        if self._door_rect().contains(pos):
            self.door_clicked.emit()
            return
        if self._case_at(pos):
            self.case_clicked.emit(self._case_at(pos))
            return
        i = self._floor_at(pos)
        if i is not None and floor_state(i) != "locked":
            self.floor_clicked.emit(i + 1)


class Ground(QWidget):
    """Traka trave ispod hotela: cvece na vetru."""
    def __init__(self):
        super().__init__()
        self.setMinimumHeight(64)
        self.tick = 0

    def paintEvent(self, ev):
        p = QPainter(self)
        w, h = self.width(), self.height()
        fr(p, 0, 0, w, h, "#3d8f3d")
        fr(p, 0, 4, w, 8, "#56b356")
        fr(p, 0, 0, w, 4, DARK)
        t = self.tick
        for k, x in enumerate(range(18, w, 46)):
            y, sway = 22 + k * 17 % 26, 1 if (t // 10 + k) % 4 < 2 else 0
            fr(p, x + 2, y + 6, 2, 8, "#2c6b2c")
            fr(p, x + sway, y, 6, 6, ("#ffffff", "#ffb3c7", "#ffe066")[k % 3])
            fr(p, x + 2 + sway, y + 2, 2, 2, "#e0a800")
        p.end()


class CloudButton(QPushButton):
    """Dugme u obliku oblaka sa strelicom (up = gore, inace dole); skroluje hotel."""
    RECTS = [(4, 20, 52, 16), (12, 10, 36, 10), (22, 2, 18, 8)]

    def __init__(self, up):
        super().__init__()
        self.up = up
        self.setFixedSize(64, 42)
        self.setCursor(Qt.PointingHandCursor)

    def enterEvent(self, e):
        self.update()

    def leaveEvent(self, e):
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        fill = "#ffffff" if self.underMouse() else "#e7f0ff"
        for off, color in ((3, DARK), (0, fill)):
            for x, y, w, h in self.RECTS:
                p.fillRect(x + off, y + off, w, h, QColor(color))
        pts = [(30, 12), (21, 26), (39, 26)] if self.up else [(30, 30), (21, 16), (39, 16)]
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#3776ab"))
        p.drawPolygon(QPolygon([QPoint(x, y) for x, y in pts]))
        p.end()


class HotelPage(QWidget):
    """Ekran sa hotelom: pozadina (nebo, zvezde, oblaci), hotel u skrolu i dva oblaka-dugmeta."""
    open_lab = Signal()          # vrata -> Code Lab (povezujemo kasnije)
    floor_clicked = Signal(int)  # broj sprata (1, 2, 3...)

    def __init__(self):
        """Gradi skrol sa hotelom i travom, dugmad-oblake i tajmer animacije (60 ms)."""
        super().__init__()
        self.tick = 0
        self._placed = False

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll.setStyleSheet(
            "QScrollArea, QScrollArea > QWidget > QWidget"
            " { background: transparent; border: none; }"
        )
        self.scroll.viewport().setAutoFillBackground(False)

        scene = QWidget()
        scene.setAutoFillBackground(False)
        sl = QVBoxLayout(scene)
        sl.setContentsMargins(0, 0, 0, 0)
        sl.setSpacing(0)
        self.hotel = Hotel()
        self.hotel.floor_clicked.connect(self.floor_clicked)
        self.hotel.door_clicked.connect(self.open_lab)
        self.hotel.case_clicked.connect(self._case)
        sl.addWidget(self.hotel, 0, Qt.AlignHCenter)
        self.ground = Ground()
        sl.addWidget(self.ground, 1)
        self.scroll.setWidget(scene)
        outer.addWidget(self.scroll)

        # Oblaci sa strelicama
        self.clouds = QWidget(self)
        self.clouds.setStyleSheet("background: transparent;")
        from PySide6.QtWidgets import QVBoxLayout as VBox
        cl = VBox(self.clouds)
        cl.setContentsMargins(0, 0, 0, 0)
        cl.setSpacing(10)
        up, down = CloudButton(True), CloudButton(False)
        up.clicked.connect(lambda: self._scroll_by(-208))
        down.clicked.connect(lambda: self._scroll_by(208))
        cl.addWidget(up)
        cl.addWidget(down)
        self.clouds.adjustSize()

        # poruka posle izvoza ili uvoza napretka
        self.note = QLabel("", self)
        self.note.setObjectName("note")
        self.note.setStyleSheet("QLabel#note { background: #f4e9c8; color: #101826; border: 4px solid #0d1828;"
                                " padding: 8px 12px; font: 14px Consolas, 'DejaVu Sans Mono', monospace; }")
        self.note.hide()
        self.note_timer = QTimer(self)
        self.note_timer.setSingleShot(True)
        self.note_timer.timeout.connect(self.note.hide)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self._frame)
        # 60 ms po frejmu (oko 16 frejmova u sekundi)
        self.timer.start(60)

    def _frame(self):
        """Jedan frejm animacije: pomera konfete i oblake pa osvezi ekran."""
        self.tick += 1
        self.hotel.step_confetti(self.tick)
        self.ground.tick = self.tick
        self.update()

    def show_note(self, text):
        self.note.setText(text)
        self.note.setWordWrap(False)
        width = min(self.note.sizeHint().width(), self.width() - 40)
        self.note.setWordWrap(True)
        self.note.setFixedWidth(width)
        self.note.setFixedHeight(self.note.heightForWidth(width))
        self.note.move((self.width() - self.note.width()) // 2, 14)
        self.note.show()
        self.note.raise_()
        self.note_timer.start(max(4000, len(text) * 90))   # duza poruka stoji duze

    def _case(self, name):
        """Koferi: EXPORT cuva napredak u fajl, IMPORT ga dodaje iz fajla (i iz web verzije)."""
        kind = "JSON (*.json)"
        if name == "EXPORT":
            path, _ = QFileDialog.getSaveFileName(
                self, "Gde da sačuvam napredak?", storage.export_path("python_hotel_progress.json"), kind)
            if path:
                self.export_to(path)
        else:
            path, _ = QFileDialog.getOpenFileName(self, "Izaberi fajl sa napretkom", storage.export_path(), kind)
            if path:
                self.import_from(path)

    def export_to(self, path):
        try:
            Path(path).write_text(progress.export_text(), encoding="utf-8")
            self.show_note(storage.exported(path))
        except OSError:
            self.show_note("Fajl ne može da se sačuva.")

    def import_from(self, path):
        try:
            n = progress.import_text(Path(path).read_text(encoding="utf-8"), len(LESSONS))
        except (OSError, ValueError):
            n = None
        self.show_note("Ovo nije fajl sa napretkom." if n is None else
                       f"Dodato rešenih nivoa: {n}" if n else "Nema novih nivoa.")

    def paintEvent(self, ev):
        """Pozadina: gradijent neba, zvezde u ponovljenoj mrezi i oblaci koji plove."""
        p = QPainter(self)
        w, h = self.width(), self.height()
        g = QLinearGradient(0, 0, 0, h)
        g.setColorAt(0, QColor("#2d4f80"))
        g.setColorAt(0.55, QColor("#4672a8"))
        g.setColorAt(1, QColor("#7fa6d4"))
        p.fillRect(self.rect(), g)

        star = QColor(255, 255, 255, 140)
        # zvezde: isti uzorak (STARS) ponovljen u mrezi preko celog ekrana
        for ty in range(0, h + 170, 170):
            for tx in range(0, w + 240, 240):
                for sx, sy, s in STARS:
                    p.fillRect(tx + sx, ty + sy, s, s, star)

        cloud = QColor("#d4e4f7")
        for cy, k, phase in CLOUDS:
            x = (self.tick + phase) % (w + 240) - 120
            for ox, oy in ((0, 0), (16, -12), (32, 0), (-8, 8)):
                p.fillRect(int(x + ox * k), int(cy + oy * k), int(64 * k), int(16 * k), cloud)
        p.end()

    def _scroll_by(self, dy):
        """Glatko skroluje hotel za dy piksela (animacija 250 ms)."""
        bar = self.scroll.verticalScrollBar()
        self.anim = QPropertyAnimation(bar, b"value", self)
        self.anim.setDuration(250)
        self.anim.setStartValue(bar.value())
        self.anim.setEndValue(max(bar.minimum(), min(bar.maximum(), bar.value() + dy)))
        self.anim.start()

    def resizeEvent(self, e):
        """Drzi dugmad-oblake uz desnu ivicu, vertikalno na sredini."""
        super().resizeEvent(e)
        self.clouds.adjustSize()
        self.clouds.move(self.width() - self.clouds.width() - 6,
                         (self.height() - self.clouds.height()) // 2)
        self.clouds.raise_()

    def showEvent(self, e):
        """Pri prvom prikazivanju skroluje do dna, da se vidi prizemlje."""
        super().showEvent(e)
        if not self._placed:  # na pocetku pokazi prizemlje
            self._placed = True
            QTimer.singleShot(50, self.to_ground)

    def to_ground(self):
        """Skroluje do prizemlja."""
        bar = self.scroll.verticalScrollBar()
        bar.setValue(bar.maximum())
