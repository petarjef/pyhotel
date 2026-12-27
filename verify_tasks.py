"""Provera svih zadataka i kvizova. Pokretanje iz korena repoa:  python verify_tasks.py

1. svako "primer resenje" mora da ispise tacno ono sto pise u `expected`;
2. pocetni (starter) kod sam ne sme da prodje proveru;
3. skriveni primeri (checks.py): resenje prolazi sve, a pocetni kod sa print(rezultat) ne prolazi;
4. crtez posle resenja (ako ga zadatak ima) mora da se izvrsi bez greske;
5. kod kviz pitanja se izvrsava, a oznaceni odgovori moraju da budu tacno oni koji
   odgovaraju ispisu (ili gresci); pitanja bez koda se proveravaju rucno;
6. svaki sprat ima 12 nivoa;
7. docs/data.js mora da bude azuran u odnosu na tasks.py i lectures.py.

Potrebne su biblioteke iz requirements.txt (zadaci koriste numpy, pandas, ...).
Izlazni kod je 0 samo ako je sve u redu.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import build_web_data
import checks
import tasks

ROOT = Path(__file__).parent


def run(code):
    """Izvrsava kod u novom Python procesu (-I = izolovano) u privremenoj fascikli; vraca (stdout, stderr)."""
    with tempfile.TemporaryDirectory() as d:  # zadaci pisu fajlove, pa u privremenu fasciklu
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", code], capture_output=True,
                           text=True, encoding="utf-8",
                           cwd=d, timeout=120, env={**os.environ, "MPLBACKEND": "Agg"})
    return r.stdout, r.stderr


def norm(s):
    """Isto normalizovanje ispisa kao _norm u play.py."""
    return "\n".join(line.rstrip() for line in s.strip().splitlines())


def passed(code, tests):
    """Za svaki skriveni primer: da li kod prolazi. None ako provera nije ni zavrsena."""
    out, _err = run(checks.program(code, tests))
    results = checks.results(out)
    if results is None:
        return None
    return [norm(r["out"]) == norm(t["expected"]) for r, t in zip(results, tests)]


def right_options(q):
    """Indeksi odgovora koji su stvarno tacni, ili None ako pitanje nema koda za proveru."""
    code, options = q["code"], q["options"]
    if q["cilj"]:       # odgovori su izrazi
        return [k for k, t in enumerate(options) if norm(run(f"{code}\nprint({t})")[0]) == q["cilj"]]
    if q["linija"]:     # odgovori su linije koje nedostaju
        return [k for k, t in enumerate(options)
                if norm(run(code.replace("# nepoznata linija koda", t))[0]) == q["linija"]]
    if not code:
        return None
    out, err = run(code)
    if err:
        exc = err.strip().splitlines()[-1].split(":")[0]
        return [k for k, t in enumerate(options) if t in ("Error", exc)]
    return [k for k, t in enumerate(options) if norm(t) == norm(out)]


def main():
    """Radi sve provere iz opisa na vrhu fajla; vraca 0 samo ako je sve u redu."""
    bad = []
    n_code = n_quiz = n_manual = n_check = 0

    for floor in range(1, len(tasks.FLOORS) + 1):
        levels = len(tasks.CODE.get(floor, [])) + len(tasks.QUIZ.get(floor, []))
        if levels != 12:
            bad.append(f"sprat {floor}: ima {levels} nivoa umesto 12")
            continue
        for level in range(1, 13):
            t = tasks.get_task(floor, level)
            if t["type"] == "code":
                n_code += 1
                out, err = run(t["solution"])
                if norm(out) != norm(t["expected"]):
                    bad.append(f"zadatak {floor}-{level}: resenje ispisuje {norm(out)!r}, "
                               f"ocekivano {t['expected']!r} {err.strip()[-100:]}")
                if norm(run(t["starter"])[0]) == norm(t["expected"]):
                    bad.append(f"zadatak {floor}-{level}: pocetni kod sam prolazi proveru")
                tests = checks.CHECKS.get((floor, level))
                if tests:
                    n_check += len(tests)
                    ok = passed(t["solution"], tests)
                    if not ok or not all(ok):
                        bad.append(f"zadatak {floor}-{level}: resenje ne prolazi skrivene primere {ok}")
                    cheat = passed(f"{t['starter']}\nprint({t['expected']!r})", tests)
                    if cheat is None or all(cheat):
                        bad.append(f"zadatak {floor}-{level}: prolazi i obican print(rezultat)")
                elif (floor, level) not in checks.NO_CHECKS:
                    bad.append(f"zadatak {floor}-{level}: nema skrivene primere")
                if "plot" in t and any(run(t["plot"])):
                    bad.append(f"zadatak {floor}-{level}: crtez ispisuje gresku ili tekst")
            elif t["options"] is None:
                n_quiz += 1
                out, _err = run(t["code"])
                if norm(out) != t["answer"]:
                    bad.append(f"kviz {floor}-{level}: ispis {norm(out)!r}, upisano {t['answer']!r}")
            else:
                hits = right_options(t)
                if hits is None:
                    n_manual += 1
                    continue
                n_quiz += 1
                if hits != t["answer"]:
                    bad.append(f"kviz {floor}-{level}: tacni su {hits}, oznaceno {t['answer']}")

    # data.js
    sections = build_web_data.load_sections()
    expected_js = build_web_data.build_js(tasks, sections)
    current = (ROOT / "docs" / "data.js").read_text(encoding="utf-8")
    if current != expected_js:
        bad.append("docs/data.js nije azuran: pokreni  python build_web_data.py")

    print(f"zadaci: {n_code}, skriveni primeri: {n_check} (na {len(checks.CHECKS)} zadataka), "
          f"provereni kvizovi: {n_quiz}, kvizovi bez koda (rucno): {n_manual}")
    for b in bad:
        print("GRESKA:", b)
    print("SVE U REDU" if not bad else f"{len(bad)} problema")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())


