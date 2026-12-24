"""Cuvanje progresa: koji su nivoi resena.

Resen nivo se pamti kao string "sprat-nivo" (npr. "3-5") u datoteci progress.json.
"""

import json
import random
from pathlib import Path

FILE = Path(__file__).parent / "progress.json"
LEVELS = 12
KEY = "solved_v2"  # spratovi su prenumerisani; stari napredak ostaje pod kljucem "solved"


def _load():
    """Cita progress.json i vraca skup resenih nivoa; ako fajla nema ili je ostecen, vraca prazan skup."""
    try:
        return set(json.loads(FILE.read_text(encoding="utf-8"))[KEY])
    except Exception:
        return set()


# skup se ucitava jednom, pri uvozu modula
_solved = _load()


def mark(floor, level):
    """Oznaci nivo kao resen i odmah upisi ceo skup u progress.json. Kad je time
    zavrsen ceo sprat, na njega dolazi pas ili macka (50/50), a sa prethodnog odlazi.
    """
    global pet
    before = done_count(floor)
    _solved.add(f"{floor}-{level}")
    if before < LEVELS <= done_count(floor):
        pet = _new_pet(floor)
    _write()


def _write():
    try:
        try:
            data = json.loads(FILE.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            data = {}
        data[KEY] = sorted(_solved)
        if pet:
            data["pet"] = pet
        FILE.write_text(json.dumps(data), encoding="utf-8")
    except OSError:
        pass  # nema prava pisanja: progres ostaje u memoriji do zatvaranja igre


def export_text():
    """Napredak kao tekst fajla koji cita i web verzija (progress u docs/app.js)."""
    return json.dumps({"app": "pyhotel", "solved": sorted(_solved)}, indent=1)


def import_text(text, floors):
    """Dodaje nivoe iz izvezenog fajla; vec reseni ostaju. Vraca broj novih, ili None ako fajl ne valja."""
    global pet
    try:
        data = json.loads(text)
        if data["app"] != "pyhotel":
            return None
        valid = {f"{f}-{n}" for f in range(1, floors + 1) for n in range(1, LEVELS + 1)}
        new = valid.intersection(data["solved"]) - _solved
    except (ValueError, KeyError, TypeError):
        return None
    if new:
        _solved.update(new)
        pet = _check_pet(pet)
        _write()
    return len(new)


def is_solved(floor, level):
    """True ako je nivo vec resen."""
    return f"{floor}-{level}" in _solved


def done_count(floor):
    """Koliko UZASTOPNIH nivoa je resen od prvog. Staje na prvom nereseno, pa se nivoi
    otkljucavaju redom i znacka na tabli sprata prikazuje n/12.
    """
    n = 0
    while n < LEVELS and is_solved(floor, n + 1):
        n += 1
    return n


def _new_pet(floor):
    return floor, random.choice(("cat", "dog"))


def _check_pet(old):
    """Ljubimac ostaje ako je njegov sprat zavrsen; inace ide na najvisi zavrsen sprat (npr. posle
    uvoza ili za napredak iz starije verzije). None ako nijedan sprat nije zavrsen.
    """
    try:
        floor, kind = old
        if kind in ("cat", "dog") and done_count(floor) >= LEVELS:
            return floor, kind
    except (TypeError, ValueError):
        pass
    done = [f for f in {int(s.split("-")[0]) for s in _solved} if done_count(f) >= LEVELS]
    return _new_pet(max(done)) if done else None


def _load_pet():
    """Ljubimac: (sprat, "cat" ili "dog"), ili None."""
    try:
        old = json.loads(FILE.read_text(encoding="utf-8"))["pet"]
    except Exception:
        old = None
    return _check_pet(old)


pet = _load_pet()


