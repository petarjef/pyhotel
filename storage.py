"""Cuvanje izmedju pokretanja igre: kod iz Code Laba i notebook-a, i kopije CSV fajlova.

lab.json  {"lab": kod, "notebook": [kod celija], "export_dir": poslednja fascikla za export}
files/    kopije dodatih fajlova; to je i radna fascikla kernela, pa se citaju samo po imenu
Napredak je odvojen, u progress.py. U web verziji isto rade localStorage i IndexedDB.
"""

import json
import shutil
from pathlib import Path

from PySide6.QtCore import QStandardPaths, QTimer

BASE = Path(__file__).parent
FILE = BASE / "lab.json"
FILES = BASE / "files"
TYPES = {".csv", ".tsv", ".txt"}
MAX_MB = 200

_data = None
_timer = None


def _all():
    global _data
    if _data is None:
        try:
            _data = json.loads(FILE.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _data = {}
        if not isinstance(_data, dict):
            _data = {}
    return _data


def get(key, default):
    """Sacuvana vrednost; default ako je nema ili nije istog tipa."""
    v = _all().get(key, default)
    return v if isinstance(v, type(default)) else default


def put(key, value):
    """Pamti vrednost; u fajl se upisuje pola sekunde posle poslednje izmene (i pri izlasku, main.py)."""
    global _timer
    _all()[key] = value
    if _timer is None:
        _timer = QTimer()
        _timer.setSingleShot(True)
        _timer.timeout.connect(flush)
    _timer.start(500)


def flush():
    if _data is None:
        return
    try:
        FILE.write_text(json.dumps(_data, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass  # nema prava pisanja: kod ostaje u memoriji do zatvaranja igre


def export_path(name=""):
    """Odakle krece prozor za export i import: Dokumenti, ili fascikla koju je igrac poslednju izabrao.
    Ne fascikla igre, jer se ona brise pri deinstalaciji.
    """
    base = get("export_dir", "")
    if not base or not Path(base).is_dir():
        base = QStandardPaths.writableLocation(QStandardPaths.DocumentsLocation) or str(Path.home())
    return str(Path(base) / name)


def exported(path):
    """Pamti izabranu fasciklu i vraca poruku gde je fajl sacuvan."""
    p = Path(path).resolve()
    put("export_dir", str(p.parent))
    # nevidljiv razmak posle svake kose crte, da duga putanja moze da predje u nov red
    return "Sačuvano u: " + str(p).replace("\\", "\\\u200b").replace("/", "/\u200b")


def folder():
    """Fascikla sa fajlovima (pravi se po potrebi), ili None ako ne moze da se napravi."""
    try:
        FILES.mkdir(exist_ok=True)
        return FILES
    except OSError:
        return None


def files():
    """Imena sacuvanih fajlova."""
    try:
        return sorted(p.name for p in FILES.iterdir() if p.is_file() and p.suffix.lower() in TYPES)
    except OSError:
        return []


def add_file(path):
    """Kopira fajl u FILES (isto ime zamenjuje stari). Vraca poruku o gresci ili None."""
    src = Path(path)
    if src.suffix.lower() not in TYPES:
        return f"{src.name} nije CSV fajl."
    try:
        if src.stat().st_size > MAX_MB * 1024 * 1024:
            return f"{src.name} je veći od {MAX_MB} MB."
        if folder() is None:
            return "Fajl ne može da se sačuva."
        if src.resolve() != (FILES / src.name).resolve():
            shutil.copyfile(src, FILES / src.name)
    except OSError:
        return f"{src.name} ne može da se kopira."
    return None


def remove_file(name):
    """Brise kopiju; original se ne dira. Vraca poruku o gresci ili None."""
    try:
        (FILES / Path(name).name).unlink(missing_ok=True)
    except OSError:
        return f"{name} je otvoren u drugom programu."
    return None
