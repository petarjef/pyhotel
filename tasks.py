"""Zadaci za spratove hotela, složeni po lekcijama i zadacima sa predmeta.

FLOORS[i]    naziv sprata i + 1
QUIZ[sprat]  6 kviz pitanja (samo spratovi 1-11, do obrade grešaka)
CODE[sprat]  zadaci sa kodom: 6 ako sprat ima kviz, inače 12

Sprat sa kvizom:  neparni nivoi su kviz, parni su kod.
Sprat bez kviza:  svih 12 nivoa je kod.

Posle svake izmene pokreni:  python build_web_data.py  i  python verify_tasks.py
"""

def kviz(pitanje, kod, odgovori, tacno, cilj=None, linija=None):
    """Jedno kviz pitanje.
    odgovori  lista ponuđenih odgovora, ili None ako se odgovor kuca
    tacno     lista indeksa tačnih odgovora (0 je prvi), ili tekst ako se odgovor kuca
    cilj      za proveru: odgovori su izrazi, a tačni daju ovaj ispis
    linija    za proveru: odgovori su linije koda, a tačne daju ovaj ispis
    """
    return {"type": "quiz", "question": pitanje, "code": kod, "options": odgovori,
            "answer": tacno, "cilj": cilj, "linija": linija}


def zadatak(tekst, pocetni, resenje, ocekivano, crtez=None):
    """Jedan zadatak sa kodom: tekst, početni kod u editoru, primer rešenja i traženi ispis.
    crtez  kod koji se izvrši posle tačnog rešenja i nacrta sliku (vidi lp_crtez)
    """
    t = {"type": "code", "text": tekst, "starter": pocetni,
         "solution": resenje, "expected": ocekivano}
    if crtez:
        t["plot"] = crtez
    return t


def lp_crtez(uslovi, cilj, maks, kraj):
    """Kod koji crta LP sa dve promenljive: ograničenja, dopustivu oblast i optimum.
    uslovi  lista (a, b, c) za a*x + b*y <= c; uslov sa >= se piše sa minusima
    cilj    koeficijenti funkcije cilja, maks je True ako se traži maksimum
    kraj    do kod se crtaju x i y osa
    Optimum se traži po temenima oblasti, bez linprog-a.
    """
    return f"uslovi, cilj, maks, kraj = {uslovi}, {cilj}, {maks}, {kraj}" + r'''
import itertools
import numpy as np
import matplotlib.pyplot as plt

def naziv(a, b, c):
    znak = "<="
    if a <= 0 and b <= 0:
        a, b, c, znak = -a, -b, -c, ">="
    clan = [("" if k == 1 else f"{k:g}") + v for k, v in ((a, "x"), (b, "y")) if k]
    return f"{' + '.join(clan)} {znak} {c:g}"

svi = uslovi + [(-1, 0, 0), (0, -1, 0)]
temena = []
for (a, b, c), (d, e, f) in itertools.combinations(svi, 2):
    if a * e - b * d:
        x, y = np.linalg.solve([[a, b], [d, e]], [c, f])
        if all(p * x + q * y <= r + 1e-9 for p, q, r in svi):
            temena.append((x + 0.0, y + 0.0))
vrednost = lambda t: cilj[0] * t[0] + cilj[1] * t[1]
ox, oy = (max if maks else min)(temena, key=vrednost)

fig, ax = plt.subplots(figsize=(4.6, 3.0))
gx, gy = np.meshgrid(np.linspace(0, kraj[0], 500), np.linspace(0, kraj[1], 500))
moze = np.all([a * gx + b * gy <= c for a, b, c in uslovi], axis=0)
ax.contourf(gx, gy, moze, levels=[0.5, 1.5], colors=["#ffd43b"], alpha=0.45)
x = np.array([0, kraj[0]])
for (a, b, c), boja in zip(uslovi, ["#3776ab", "#d6336c", "#2f7d3b"]):
    if b:
        ax.plot(x, (c - a * x) / b, color=boja, label=naziv(a, b, c))
    else:
        ax.axvline(c / a, color=boja, label=naziv(a, b, c))
ax.plot(x, (vrednost((ox, oy)) - cilj[0] * x) / cilj[1], "k--", lw=1, label="funkcija cilja")
ax.plot(ox, oy, "o", color="#101826", ms=8, clip_on=False, zorder=5,
        label=f"optimum ({ox:g}, {oy:g}), cilj = {vrednost((ox, oy)):g}")
ax.set(xlim=(0, kraj[0]), ylim=(0, kraj[1]), xlabel="x", ylabel="y", title="Dopustiva oblast i optimum")
ax.legend(fontsize=7, loc="upper right")
fig.tight_layout()
'''


FLOORS = [
    "Osnovni elementi",
    "Stringovi",
    "Logičke i input",
    "Liste",
    "Stringovi i liste 2",
    "Moduli",
    "Torke i rečnici",
    "Naredbe grananja",
    "Petlje",
    "Funkcije",
    "Upravljanje greškama",
    "NumPy",
    "Matplotlib",
    "Pandas",
    "Monte Karlo",
    "Optimizacija (LP)",
]

QUIZ = {
    # ---- 1. Osnovni elementi ----
    1: [
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             "print(38 // 7 * (3 ** 2))",
             ["45", "0", "45.0", "48"], [0]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''a = '4'
b = 2.0
print(3 * a + b)''',
             ["446.0", "14.0", "4442.0", "Error"], [3]),
        kviz("Unesi šta se dobija pokretanjem sledećeg koda.",
             r'''x = 17; y = 6
y = x % y
x = -x // 3
y -= x
print(x, y)''',
             None, "-6 11"),
        kviz("Koji zapisi daju broj 3500.0? Dva odgovora su tačna.",
             "",
             ["3.5e3", "35*10^2", "35E2", "3.5E10**3"], [0, 2],
             cilj="3500.0"),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''x = -19 // 5
z = 19 // 5
print(x + z, -19 % 5)''',
             ["0 1", "-1 4", "-1 1", "0 4"], [2]),
        kviz("Unesi šta se dobija pokretanjem sledećeg koda.",
             r'''x = 7
y = x
x += 3
z = y
y = x * 2
print(x, y, z)''',
             None, "10 20 7"),
    ],
    # ---- 2. Stringovi ----
    2: [
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''s = "Ekonomski_Fakultet"
print(s[::-3].endswith("E"))''',
             ["tuaimo", "False", "True", "Error"], [1]),
        kviz("Šta se dobija pokretanjem sledećeg koda?",
             r'''s = "Beograd!"
print(s[-20:20])''',
             ["Beograd!", "!dargoeB", "Error", "Ništa od navedenog"], [0]),
        kviz("Unesi šta će biti izlaz sledećeg koda.",
             r'''s = "optimizacija"
print(s[-1:-5] + s[-4:])''',
             None, "cija"),
        kviz("Šta se dobija pokretanjem sledećeg koda?",
             r'''v = 12
print(r"Cena: \t {v}")''',
             [r'''Cena: \t 12''', r'''Cena: \t {v}''', "Cena:      12", "Error"], [1]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''s = "Statistika"
s = s[0] + s[1:4] * 2
print(s, len(s))''',
             ["StatStat 8", "Stattat 7", "Stattat 10", "Error"], [1]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''print(len('a\tb\\n'), len(r'a\tb\\n'))''',
             ["7 7", "6 8", "5 5", "5 7"], [3]),
    ],
    # ---- 3. Logičke i input ----
    3: [
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             'print(bool("False"), bool(0.0), "3" * 2 == "33")',
             ["True False False", "True False True", "False False True", "False True False"], [1]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''x = (5 < 3)
y = 12 * x
print(y, type(y))''',
             ["False <class 'bool'>", "0 <class 'int'>", "0 <class 'bool'>", "Error"], [1]),
        kviz("Korisnik je na input() uneo 7. Šta će biti izlaz?",
             r'''x = '7'   # isto kao x = input() kad korisnik unese 7
print(x * 3, int(x) * 3)''',
             ["21 21", "777 777", "777 21", "Error"], [2]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             'print(int(float("4.7")), float("4"))',
             ["4 4.0", "5 4.0", "4 4", "Error"], [0]),
        kviz("Koji izrazi vraćaju True? Dva odgovora su tačna.",
             "",
             ["10 < 5 or not 1", "bool(0) or bool('')", "not (3 > 5) and 2 == 2.0", "bool('0')"], [2, 3],
             cilj="True"),
        kviz("Unesi šta se dobija pokretanjem sledećeg koda.",
             r'''a = True
b = False
print(a + a + b, not a or not b, a and 5)''',
             None, "2 True 5"),
    ],
    # ---- 4. Liste ----
    4: [
        kviz("Šta se dobija pokretanjem sledećeg koda?",
             r'''a = [30, 5, 9]
b = [28, 40, 50, 60]
print(a >= b)''',
             ["False", "None", "True", "Error"], [2]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''x = [1, 2]
y = x.append(3)
print(x == y, y)''',
             ["True [1, 2, 3]", "False [1, 2, 3]", "False None", "Error"], [2]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''l = [["a", "b"], [4, 5, 6], "7", 8]
print(l[1:3][1], l[-1:-3])''',
             ["7 []", "7 [8, '7']", "5 [8, '7']", "[4, 5, 6] []", "Error"], [0]),
        kviz("Unesi šta će biti izlaz sledećeg koda.",
             r'''a = [3, 1]
a.append([7, 8])
a.extend([7, 8])
a.pop()
print(len(a), 8 in a)''',
             None, "4 False"),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''lst = [5, 6, 7]
lst.insert(-1, 9)
lst.pop(0)
print(lst)''',
             ["[9, 6, 7]", "[6, 9, 7]", "[5, 6, 9]", "[6, 7, 9]", "Error"], [1]),
        kviz("Željeni izlaz je [2, 4, 6, 8]. Kako može da izgleda nepoznata linija koda? Dva odgovora su tačna.",
             r'''a = [2, 4]
# nepoznata linija koda
print(a)''',
             ["a = a.extend([6, 8])", "a += [6, 8]", "a.append([6, 8])", "a = a + [6] + [8]"], [1, 3],
             linija="[2, 4, 6, 8]"),
    ],
    # ---- 5. Stringovi i liste 2 ----
    5: [
        kviz("Šta se dobija pokretanjem sledećeg koda?",
             r'''t = "Monte Karlo"
d = t[:5] + t[5:]
m = " ".join(t.split())
print(d == t, m is t, len(t.split("o")))''',
             ["True False 2", "True False 3", "True True 3", "False False 3"], [1]),
        kviz("Šta se dobija pokretanjem sledećeg koda?",
             r'''s = "7;8 9;10"
print(len(s), len(s.split(";")))''',
             ["4 3", "8 3", "8 4", "6 3", "Ništa od navedenog"], [1]),
        kviz("Isprati sledeće linije koda. Šta će biti izlaz?",
             r'''r = "ana voli banane"
print(r.find("an", r.find("an") + 1))''',
             ["2", "-1", "10", "9", "0"], [2]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''m = [[0] * 3] * 2
m[1][2] = 5
print(m)''',
             ["[[0, 5, 0], [0, 5, 0]]", "[[0, 0, 5], [0, 0, 5]]", "[[0, 0, 0], [0, 0, 5]]", "Error"], [1]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''import copy
x = [[1], [2, 99]]
y = copy.copy(x)
z = copy.deepcopy(x)
x[0][0] = 7
x.append(3)
print(y, z)''',
             ["[[7], [2, 99]] [[7], [2, 99]]", "[[1], [2, 99]] [[1], [2, 99]]", "[[7], [2, 99]] [[1], [2, 99]]", "[[7], [2, 99], 3] [[1], [2, 99]]"], [2]),
        kviz("Unesi šta se dobija pokretanjem sledećeg koda.",
             r'''s = "  Poslovno-odlucivanje  "
print(s.strip().split("-")[1][:3].upper())''',
             None, "ODL"),
    ],
    # ---- 6. Moduli ----
    6: [
        kviz("Šta se dobija pokretanjem sledećeg koda?",
             r'''import math as m
print(math.floor(-2.5))''',
             ["-3", "-2.5", "-2", "Error"], [3]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''import math
print(math.sqrt(49) == 7, math.floor(-3.2), math.ceil(3.2))''',
             ["True -4 4", "True -3 4", "False -4 4", "True -4 3"], [0]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''from math import sqrt as koren
print(koren(81), round(2.5), round(3.5))''',
             ["9.0 2 4", "9.0 3 4", "9 2 4", "9 3 4", "Error"], [0]),
        kviz("Unesi šta će biti izlaz sledećeg koda.",
             r'''import math
print(math.gcd(24, 36), math.comb(5, 2), math.factorial(4) // math.factorial(2))''',
             None, "12 10 12"),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''from decimal import Decimal
print(0.1 + 0.2 == 0.3, Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))''',
             ["False False", "True False", "False True", "True True"], [2]),
        kviz("Šta vraća random.sample(range(1, 40), 7)?",
             "",
             ["Jedan broj između 7 i 39", "Listu od 7 brojeva od 1 do 40 koji mogu da se ponove", "Listu od 7 brojeva od 1 do 39 koji mogu da se ponove", "Listu od 7 različitih brojeva od 1 do 39"], [3]),
    ],
    # ---- 7. Torke i rečnici ----
    7: [
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''a = ("tekst")
b = ("tekst",)
print(type(a).__name__, len(b))''',
             ["str 5", "tuple 1", "str 1", "tuple 5", "Error"], [2]),
        kviz("Šta se dobija pokretanjem sledećeg koda?",
             r'''d = {1: False, 2: True}
print(True in d, True in d.values(), len(d))''',
             ["True True 4", "True True 2", "False True 2", "False False 2"], [1]),
        kviz("Unesi šta se dobija pokretanjem sledećeg koda.",
             "print((1, 2) * 2 + (3,))",
             None, "(1, 2, 1, 2, 3)"),
        kviz("Kojom linijom koda pristupamo vrednosti 20 iz liste data?",
             "data = [10, {'a': 5, 'b': {'m': 7, 'n': [10, 20, 30]}}, 'xyz']",
             ["data[1]['n']['b'][1]", "data['b']['n'][1]", "data[1]['b']['n'][1]", "data[2]['b']['n'][2]"], [2],
             cilj="20"),
        kviz("Koje linije dodaju par 'Nis': 18 u rečnik d? Dva odgovora su tačna.",
             r'''d = {'Beograd': 21}
# nepoznata linija koda
print(d)''',
             ["d.append({'Nis': 18})", "d.add('Nis', 18)", "d['Nis'] = 18", "d.update({'Nis': 18})"], [2, 3],
             linija="{'Beograd': 21, 'Nis': 18}"),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''s1 = {1, 2, 3, 3}
s2 = {3, 4}
print(len(s1), s1 - s2, s1 & s2, s2.issubset(s1))''',
             ["3 {1, 2} {3} False", "3 {1, 2} {3} True", "4 {1, 2} {3} False", "3 {4} {3} False", "Error"], [0]),
    ],
    # ---- 8. Naredbe grananja ----
    8: [
        kviz("Koja će vrednost biti ispisana?",
             r'''x = 7
if x > 2:
    y = 1
elif x > 5:
    y = 2
else:
    y = 3
print(y)''',
             ["1", "2", "3", "Error"], [0]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''x = 4
y = -1
if x > 2:
    if y > 0:
        z = x + y
    else:
        z = x * y
else:
    z = 0
print(z)''',
             ["0", "-4", "3", "Error"], [1]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''x = 10
if x % 2 == 0:
    print("A", end=" ")
if x % 5 == 0:
    print("B", end=" ")
elif x > 5:
    print("C", end=" ")
else:
    print("D", end=" ")''',
             ["A C", "A B", "A", "A B C"], [1]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''s = ""
if s:
    print("pun")
elif s == " ":
    print("razmak")
else:
    print("prazan")''',
             ["razmak", "prazan", "pun", "Error"], [1]),
        kviz("Šta se dobija pokretanjem sledećeg koda?",
             r'''a = 5
if a = 5:
    print('jednako')
else:
    print('razlicito')''',
             ["True", "razlicito", "jednako", "Error"], [3]),
        kviz("Unesi šta će biti izlaz sledećeg koda.",
             r'''n = -3
r = "a" if n > 0 else "b" if n > -3 else "c"
print(r, 1 < 3 < 2 or n)''',
             None, "c -3"),
    ],
    # ---- 9. Petlje ----
    9: [
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''for i in range(1, 6):
    if i % 4 == 0:
        break
    print(i, end=" ")
else:
    print("kraj")''',
             ["1 2 3 4", "1 2 3 kraj", "1 2 3", "1 2 3 5 kraj"], [2]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''d = {3: 1, 5: 3, 1: 5}
x = d[3]
for i in range(len(d)):
    x = d[x]
print(x)''',
             ["3", "1", "[1, 3, 5]", "5", "Error"], [1]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''s = 0
for i in range(2, 11, 4):
    s += i
print(i, s)''',
             ["10 18", "11 18", "14 18", "6 8"], [0]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''cifre = [7, 7, 7]
for c in cifre:
    if c == 7:
        cifre.remove(c)
print(cifre)''',
             ["[7, 7]", "[7]", "[]", "Error"], [1]),
        kviz("Unesi šta će biti izlaz sledećeg koda.",
             r'''n = 20
k = 0
while n > 1:
    n //= 3
    k += 1
print(n, k)''',
             None, "0 3"),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''a = ["x", "y", "z"]
for i, (p, q) in enumerate(zip(a, [1, 2])):
    print(i, p + str(q), end=" ")''',
             ["1 x1 2 y2", "0 x1 1 y2 2 z", "0 x1 1 y2", "Error"], [2]),
    ],
    # ---- 10. Funkcije ----
    10: [
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''def f(n):
    if n > 10:
        return "veci"

print(f(20), f(3))''',
             ["veci Error", "veci None", "veci", "veci False"], [1]),
        kviz("Unesi šta će biti izlaz sledećeg koda.",
             r'''def g(a):
    if a < 4:
        return 1
    else:
        return a + g(a - 3)

print(g(10))''',
             None, "22"),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''x = 5
def f(y):
    global x
    x = x + y
    return x

print(f(2), x)''',
             ["7 5", "7 7", "5 5", "Error"], [1]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''def f(a, b=3):
    print(a * b)

r = f(2)
print(r)''',
             ["6", r'''6
6''', "None", r'''6
None''', "Error"], [3]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''def dodaj(x, lista=[]):
    lista.append(x)
    return lista

print(dodaj(1), dodaj(2))''',
             ["[1] [2]", "[1] [1, 2]", "[1, 2] [1, 2]", "Error"], [2]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''def f(*args, **kwargs):
    return len(args), list(kwargs)

print(f(1, [2, 3], a=4))''',
             ["(2, ['a'])", "(3, {'a': 4})", "(3, ['a'])", "(2, [4])", "Error"], [0]),
    ],
    # ---- 11. Upravljanje greškama ----
    11: [
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''try:
    x = int("12a")
except TypeError:
    print("tip")
except ValueError:
    print("vrednost")
finally:
    print("kraj")''',
             [r'''tip
kraj''', "vrednost", r'''vrednost
kraj''', "kraj", "Error"], [2]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''try:
    print(10 / 5)
except ZeroDivisionError:
    print("A")
else:
    print("B")
finally:
    print("C")''',
             [r'''2.0
B''', "2.0", r'''2.0
C''', r'''A
C''', r'''2.0
B
C'''], [4]),
        kviz("Šta će biti izlaz prilikom pokretanja sledećeg koda?",
             r'''def f():
    try:
        return 1
    finally:
        print("x", end=" ")

print(f())''',
             ["x None", "x 1", "1", "1 x"], [1]),
        kviz("Koji izuzetak nastaje pokretanjem sledećeg koda?",
             r'''d = {"a": 1}
print(d["b"])''',
             ["IndexError", "ValueError", "KeyError", "NameError"], [2]),
        kviz("Šta se dobija pokretanjem sledećeg koda?",
             r'''a = [2]
try:
    if a <= 4:
        print("manji")
except ValueError:
    print("nije broj")''',
             ["manji", "nije broj", "Error", "Nema izlaza"], [2]),
        kviz("Unesi šta će biti izlaz sledećeg koda.",
             r'''s = 0
for x in ["4", "b", "6", None]:
    try:
        s += int(x)
    except ValueError:
        s += 1
    except TypeError:
        s += 10
print(s)''',
             None, "21"),
    ],
}

CODE = {
    # ---- 1. Osnovni elementi ----
    1: [
        # izvor: DZ01
        zadatak("Izračunaj vrednost izraza 2.5^4 - 3 / (1 + 1 / (5 - 2/3)) i ispiši je zaokruženu na 4 decimale.",
                "",
                "print(round(2.5 ** 4 - 3 / (1 + 1 / (5 - 2 / 3)), 4))",
                "36.625"),
        # izvor: DZ01
        zadatak(r'''Mala Fermaova teorema: ako je p prost i ne deli a, ostatak pri deljenju a^(p-1) sa p je 1.
Ispiši u jednom redu taj ostatak i da li je jednak 1.''',
                r'''a = 2
p = 7
''',
                r'''a = 2
p = 7
ostatak = a ** (p - 1) % p
print(ostatak, ostatak == 1)''',
                "1 True"),
        # izvor: DZ01
        zadatak("Za jednocifren broj n izračunaj n + nn + nnn (za n = 4 to je 4 + 44 + 444). Koristi samo računske operacije, bez stringova, i ispiši rezultat.",
                r'''n = 4
''',
                r'''n = 4
print(n + 11 * n + 111 * n)''',
                "492"),
        # izvor: cas 02
        zadatak("Trajanje snimka je t sekundi. Pomoću // i % ispiši u jednom redu koliko je to celih sati, minuta i sekundi.",
                r'''t = 9875
''',
                r'''t = 9875
print(t // 3600, t % 3600 // 60, t % 60)''',
                "2 44 35"),
        # izvor: cas 02
        zadatak("Dat je trocifren broj n. Pomoću // i % ispiši u jednom redu zbir njegovih cifara i broj napisan obrnutim redosledom cifara.",
                r'''n = 583
''',
                r'''n = 583
a = n // 100
b = n // 10 % 10
c = n % 10
print(a + b + c, c * 100 + b * 10 + a)''',
                "16 385"),
        # izvor: Case study 1
        zadatak(r'''Kandidat ima proseke 8.7, 9.1 i 9.2, a uslov je da ukupan prosek bude najmanje 9.
U prvom redu ispiši da li je (8.7 + 9.1 + 9.2) / 3 >= 9. U drugom redu proveri isto, ali sa celim brojevima: ocene u desetinama (87, 91, 92) uporedi sa 3 * 90.
Uporedi rezultate: zašto se razlikuju?''',
                "",
                r'''print((8.7 + 9.1 + 9.2) / 3 >= 9)
print(87 + 91 + 92 >= 3 * 90)''',
                r'''False
True'''),
    ],
    # ---- 2. Stringovi ----
    2: [
        # izvor: DZ01
        zadatak("Isecanjem izdvoji obe reči iz stringa s i ispiši ih, svaku u svom redu. Zatim u trećem redu ispiši naziv sa crticom umesto razmaka.",
                r'''s = "Operaciona istraživanja"
''',
                r'''s = "Operaciona istraživanja"
s1 = s[:10]
s2 = s[11:]
print(s1)
print(s2)
print(s1 + "-" + s2)''',
                r'''Operaciona
istraživanja
Operaciona-istraživanja'''),
        # izvor: DZ01
        zadatak("U jednom redu ispiši peti, šesti i sedmi karakter stringa s kao jedan string, pa ista tri karaktera obrnutim redosledom.",
                r'''s = "Operaciona istraživanja"
''',
                r'''s = "Operaciona istraživanja"
d = s[4:7]
print(d, d[::-1])''',
                "aci ica"),
        # izvor: DZ01
        zadatak(r'''Jednim pozivom funkcije print ispiši tačno ovu rečenicu:
Peter's sister's name's "Anna"''',
                "",
                r'''print('Peter\'s sister\'s name\'s "Anna"')''',
                r'''Peter's sister's name's "Anna"'''),
        # izvor: DZ01
        zadatak(r'''U jednoj liniji koda, jednim pozivom funkcije print, dobij ovaj ispis u tri reda:
"I'm"
""learning""
"""Python"""''',
                "",
                r'''print('"I\'m"\n""learning""\n"""Python"""')''',
                r'''"I'm"
""learning""
"""Python"""'''),
        # izvor: Case study 1
        zadatak("Za kandidata napravi inicijale oblika M.P. i šifru prijave: prva tri slova prezimena, broj ispita, poslednje slovo imena. Ispiši inicijale u prvom, a šifru u drugom redu.",
                r'''ime = "Marko"
prezime = "Petrovic"
ispiti = "9"
''',
                r'''ime = "Marko"
prezime = "Petrovic"
ispiti = "9"
print(ime[0] + "." + prezime[0] + ".")
print(prezime[:3] + ispiti + ime[-1])''',
                r'''M.P.
Pet9o'''),
        # izvor: Case study 1
        zadatak("Ispiši naslov, a ispod njega liniju od znakova = koja je iste dužine kao naslov. Dužinu ne broj ručno.",
                r'''naslov = "KARTICA KANDIDATA"
''',
                r'''naslov = "KARTICA KANDIDATA"
print(naslov)
print("=" * len(naslov))''',
                r'''KARTICA KANDIDATA
================='''),
    ],
    # ---- 3. Logičke i input ----
    3: [
        # izvor: Case study 1
        zadatak(r'''Korisnik je na pitanje o iskustvu ukucao tekst. Pretvori ga u pravu logičku vrednost: za "True" treba True, a za "False" treba False. U jednom redu ispiši vrednost i njen tip.
Pažnja: bool("False") je True.''',
                r'''iskustvo_str = "False"   # kao iskustvo_str = input()
''',
                r'''iskustvo_str = "False"   # kao iskustvo_str = input()
iskustvo = iskustvo_str == "True"
print(iskustvo, type(iskustvo))''',
                "False <class 'bool'>"),
        # izvor: Case study 1
        zadatak(r'''Kandidat se prima ako važi bar jedan uslov:
1) prosek je najmanje 9
2) ima najmanje 8 ispita i iskustvo
3) prosek je najmanje 8 i ima iskustvo
U jednom redu ispiši vrednost svakog uslova i konačnu odluku (četiri logičke vrednosti).''',
                r'''prosek = 8.2
ispiti = 5
iskustvo = True
''',
                r'''prosek = 8.2
ispiti = 5
iskustvo = True
u1 = prosek >= 9
u2 = ispiti >= 8 and iskustvo
u3 = prosek >= 8 and iskustvo
print(u1, u2, u3, u1 or u2 or u3)''',
                "False False True True"),
        # izvor: Case study 1
        zadatak("Rang-bodovi su 10 * prosek + 2 * broj ispita + 5 * iskustvo, gde se iskustvo računa kao 1 ili 0. Ispiši bodove. Nije potrebna nikakva konverzija.",
                r'''prosek = 7.6
ispiti = 9
iskustvo = True
''',
                r'''prosek = 7.6
ispiti = 9
iskustvo = True
print(10 * prosek + 2 * ispiti + 5 * iskustvo)''',
                "99.0"),
        # izvor: DZ01
        zadatak("Igrač 1 je zamislio broj, a igrač 2 pogađa. Oba unosa stižu kao tekst. U jednom redu ispiši da li je igrač 2 pogodio i za koliko je promašio (apsolutna razlika, funkcija abs).",
                r'''igrac1 = "5"   # kao input()
igrac2 = "12"
''',
                r'''igrac1 = "5"   # kao input()
igrac2 = "12"
a = int(igrac1)
b = int(igrac2)
print(a == b, abs(a - b))''',
                "False 7"),
        # izvor: DZ01
        zadatak("Korisnik je uneo cifru n kao tekst. Iskoristi množenje stringa da izračunaš n + nn + nnn i ispiši zbir.",
                r'''n = "4"   # kao input()
''',
                r'''n = "4"   # kao input()
print(int(n) + int(n * 2) + int(n * 3))''',
                "492"),
        # izvor: cas 04
        zadatak("Godina je prestupna ako je deljiva sa 4, a nije sa 100, ili ako je deljiva sa 400. Bez naredbe if ispiši u jednom redu da li su g1 i g2 prestupne.",
                r'''g1 = 1900
g2 = 2024
''',
                r'''g1 = 1900
g2 = 2024
print(g1 % 4 == 0 and g1 % 100 != 0 or g1 % 400 == 0, g2 % 4 == 0 and g2 % 100 != 0 or g2 % 400 == 0)''',
                "False True"),
    ],
    # ---- 4. Liste ----
    4: [
        # izvor: DZ02
        zadatak("Data je lista mesečnih prihoda. Isecanjem izdvoji prihode prvog i poslednjeg kvartala i ispiši ih, svaku listu u svom redu.",
                r'''prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]
''',
                r'''prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]
print(prihodi[:3])
print(prihodi[9:])''',
                r'''[120, 135, 128]
[149, 140, 190]'''),
        # izvor: DZ02
        zadatak("Izdvoji prihode za svaki drugi mesec počevši od februara. Ispiši tu listu, a u drugom redu istu listu obrnutim redosledom, bez metode reverse().",
                r'''prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]
''',
                r'''prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]
d = prihodi[1::2]
print(d)
print(d[::-1])''',
                r'''[135, 150, 158, 180, 149, 190]
[190, 149, 180, 158, 150, 135]'''),
        # izvor: DZ02
        zadatak("Napravi listu kvartali sa četiri podliste (po tri meseca). Ispiši je, a u drugom redu preko nje pristupi prihodu za avgust.",
                r'''prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]
''',
                r'''prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]
kvartali = [prihodi[0:3], prihodi[3:6], prihodi[6:9], prihodi[9:12]]
print(kvartali)
print(kvartali[2][1])''',
                r'''[[120, 135, 128], [150, 162, 158], [171, 180, 165], [149, 140, 190]]
180'''),
        # izvor: DZ02
        zadatak("Ispiši za koliko je prihod u drugoj polovini godine veći nego u prvoj.",
                r'''prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]
''',
                r'''prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]
print(sum(prihodi[6:]) - sum(prihodi[:6]))''',
                "142"),
        # izvor: DZ02
        zadatak("Ispiši ime meseca sa najvećim prihodom i taj prihod, u jednom redu. Koristi max i metodu index.",
                r'''prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]
meseci = ["jan", "feb", "mar", "apr", "maj", "jun", "jul", "avg", "sep", "okt", "nov", "dec"]
''',
                r'''prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]
meseci = ["jan", "feb", "mar", "apr", "maj", "jun", "jul", "avg", "sep", "okt", "nov", "dec"]
m = max(prihodi)
print(meseci[prihodi.index(m)], m)''',
                "dec 190"),
        # izvor: DZ02
        zadatak("U listi visina jedna vrednost je pogrešno uneta: 18.7 umesto 1.87. Nađi njen indeks odgovarajućom metodom i ispravi je. Zatim sortiraj listu opadajuće i ispiši je, a u drugom redu ispiši prosek zaokružen na 2 decimale.",
                r'''a = [1.63, 1.78, 1.86, 18.7, 2.03, 1.64, 1.91]
''',
                r'''a = [1.63, 1.78, 1.86, 18.7, 2.03, 1.64, 1.91]
a[a.index(18.7)] = 1.87
a.sort(reverse=True)
print(a)
print(round(sum(a) / len(a), 2))''',
                r'''[2.03, 1.91, 1.87, 1.86, 1.78, 1.64, 1.63]
1.82'''),
    ],
    # ---- 5. Stringovi i liste 2 ----
    5: [
        # izvor: DZ02
        zadatak(r'''Korisnik je sve uneo malim slovima. Ime, prezime i grad treba da počnu velikim slovom, a država da bude cela velikim slovima. Pomoću f-stringa ispiši:
Marija Novakovic putuje u Amsterdam, HOLANDIJA.''',
                r'''ime = "marija"
prezime = "novakovic"
grad = "amsterdam"
drzava = "holandija"
''',
                r'''ime = "marija"
prezime = "novakovic"
grad = "amsterdam"
drzava = "holandija"
print(f"{ime.capitalize()} {prezime.capitalize()} putuje u {grad.capitalize()}, {drzava.upper()}.")''',
                "Marija Novakovic putuje u Amsterdam, HOLANDIJA."),
        # izvor: Case study 2
        zadatak("Presretnut je signal pun šuma: na krajevima su razmaci i znaci #, slova su razdvojena crticama, a reč je napisana unazad. Očisti signal i ispiši reč malim slovima, u ispravnom redosledu.",
                r'''signal = "   ##  N-A-D-G-E-M-E-L-A-K  ##   "
''',
                r'''signal = "   ##  N-A-D-G-E-M-E-L-A-K  ##   "
cist = signal.strip().strip("#").strip()
print("".join(cist.split("-")).lower()[::-1])''',
                "kalemegdan"),
        # izvor: Case study 2
        zadatak("Pravo vreme su 4 cifre odmah iza oznake PRAVO_VREME=. Nađi ga pomoću find i len, tako da rešenje radi i ako se oznaka pomeri. U jednom redu ispiši indeks prve cifre i vreme.",
                r'''signal = "q7Zx#VREME:0815#lazna_dojava#PRAVO_VREME=2215#kraj-9d2"
oznaka = "PRAVO_VREME="
''',
                r'''signal = "q7Zx#VREME:0815#lazna_dojava#PRAVO_VREME=2215#kraj-9d2"
oznaka = "PRAVO_VREME="
p = signal.find(oznaka) + len(oznaka)
print(p, signal[p:p + 4])''',
                "41 2215"),
        # izvor: Case study 2
        zadatak("Šifra sefa ima 4 cifre: prve dve su koren, poslednje dve nzd. Jednocifren broj piše se sa nulom ispred. Napravi šifru tako da radi za bilo koja dva broja manja od 100 i ispiši je.",
                r'''koren = 42
nzd = 7
''',
                r'''koren = 42
nzd = 7
print(f"{koren:02d}{nzd:02d}")''',
                "4207"),
        # izvor: Case study 2
        zadatak('Originalni dokazi ne smeju da se promene. Napravi duboku kopiju radna, iz nje ukloni [50, "TEST"], osobi Maric povećaj iznos za 5000 i na kraj dodaj [1200, "Nikolic"]. Ispiši dokazi, pa u drugom redu radna.',
                r'''import copy
dokazi = [[4200, "Petrovic"], [300, "Maric"], [50, "TEST"]]
''',
                r'''import copy
dokazi = [[4200, "Petrovic"], [300, "Maric"], [50, "TEST"]]
radna = copy.deepcopy(dokazi)
radna.remove([50, "TEST"])
radna[radna.index([300, "Maric"])][0] += 5000
radna.append([1200, "Nikolic"])
print(dokazi)
print(radna)''',
                r'''[[4200, 'Petrovic'], [300, 'Maric'], [50, 'TEST']]
[[4200, 'Petrovic'], [5300, 'Maric'], [1200, 'Nikolic']]'''),
        # izvor: DZ02
        zadatak("Od teksta napravi listu reci: mala slova, bez tačaka i zareza. U prvom redu ispiši reči spojene crticom, a u drugom broj reči i najdužu reč (max sa parametrom key).",
                r'''tekst = "Simulacija meri rizik. Optimizacija trazi najbolje resenje, a podaci odlucuju."
''',
                r'''tekst = "Simulacija meri rizik. Optimizacija trazi najbolje resenje, a podaci odlucuju."
reci = tekst.lower().replace(".", "").replace(",", "").split()
print("-".join(reci))
print(len(reci), max(reci, key=len))''',
                r'''simulacija-meri-rizik-optimizacija-trazi-najbolje-resenje-a-podaci-odlucuju
10 optimizacija'''),
    ],
    # ---- 6. Moduli ----
    6: [
        # izvor: DZ02
        zadatak(r'''Ramanudžanova formula za N = 0 glasi:
1/pi = 2 * sqrt(2) / 9801 * 1103
Izračunaj odatle pi i ispiši ga zaokruženog na 8 decimala. Uporedi sa math.pi.''',
                r'''import math
''',
                r'''import math
print(round(1 / (2 * math.sqrt(2) / 9801 * 1103), 8))''',
                "3.14159273"),
        # izvor: DZ02
        zadatak("U lotou se izvlači 7 od 39 kuglica. Broj kombinacija je 39! / (32! * 7!). Izračunaj ga pomoću factorial, kao ceo broj, pa u istom redu ispiši i proveru: da li je jednak math.comb(39, 7).",
                r'''import math
''',
                r'''import math
k = math.factorial(39) // (math.factorial(32) * math.factorial(7))
print(k, k == math.comb(39, 7))''',
                "15380937 True"),
        # izvor: DZ02
        zadatak("Ako jednom nedeljno (52 puta godišnje) uplatiš jedan loto tiket 7 od 39, koliko godina u proseku čekaš sedmicu? Ispiši zaokruženo na ceo broj.",
                r'''import math
''',
                r'''import math
print(round(math.comb(39, 7) / 52))''',
                "295787"),
        # izvor: Case study 2
        zadatak("Zagonetka sa papira: prvi broj je koren iz 1764 (kao ceo broj), a drugi najveći zajednički delilac brojeva 21 i 35. Ispiši ih u jednom redu.",
                r'''import math
''',
                r'''import math
print(int(math.sqrt(1764)), math.gcd(21, 35))''',
                "42 7"),
        # izvor: cas 07
        zadatak("Iz modula math uvezi samo exp i log. U jednom redu ispiši e na 2.5 i ln(3.45), oba zaokružena na 2 decimale.",
                "",
                r'''from math import exp, log
print(round(exp(2.5), 2), round(log(3.45), 2))''',
                "12.18 1.24"),
        # izvor: DZ02
        zadatak("Postavi random.seed(7), pa jednim pozivom random.sample izvuci 7 različitih brojeva od 1 do 39. Ispiši ih sortirane rastuće.",
                r'''import random
''',
                r'''import random
random.seed(7)
print(sorted(random.sample(range(1, 40), 7)))''',
                "[4, 5, 7, 10, 21, 24, 26]"),
    ],
    # ---- 7. Torke i rečnici ----
    7: [
        # izvor: Case study 3
        zadatak("Šifrarnik preslikava slovo u broj, a za dešifrovanje treba obrnuto. Napravi rečnik obrnut koji preslikava broj u slovo i ispiši ga. Pomoć: dict, zip, keys, values.",
                r'''sifrarnik = {"a": 17, "b": 42, "k": 5, "s": 44}
''',
                r'''sifrarnik = {"a": 17, "b": 42, "k": 5, "s": 44}
print(dict(zip(sifrarnik.values(), sifrarnik.keys())))''',
                "{17: 'a', 42: 'b', 5: 'k', 44: 's'}"),
        # izvor: Case study 3
        zadatak("Tri prostorije beleže ulaske kartica. Ispiši koliko je različitih kartica ukupno ušlo u bilo koju od njih.",
                r'''hodnik = ["K104", "K220", "K317", "K104", "K451", "K099"]
server = ["K317", "K220", "K777", "K220", "K451"]
sef = ["K317", "K451", "K220", "K999"]
''',
                r'''hodnik = ["K104", "K220", "K317", "K104", "K451", "K099"]
server = ["K317", "K220", "K777", "K220", "K451"]
sef = ["K317", "K451", "K220", "K999"]
print(len(set(hodnik) | set(server) | set(sef)))''',
                "7"),
        # izvor: Case study 3
        zadatak("Nađi karticu koja je bila u sve tri prostorije, a nije na spisku ovlašćenih. Ispiši samo njenu oznaku.",
                r'''hodnik = ["K104", "K220", "K317", "K104", "K451", "K099"]
server = ["K317", "K220", "K777", "K220", "K451"]
sef = ["K317", "K451", "K220", "K999"]
ovlasceni = {"K099", "K104", "K220", "K451"}
''',
                r'''hodnik = ["K104", "K220", "K317", "K104", "K451", "K099"]
server = ["K317", "K220", "K777", "K220", "K451"]
sef = ["K317", "K451", "K220", "K999"]
ovlasceni = {"K099", "K104", "K220", "K451"}
print((set(hodnik) & set(server) & set(sef) - ovlasceni).pop())''',
                "K317"),
        # izvor: DZ03
        zadatak("Dve osobe su ocenile države u koje bi putovale. Ispiši sortiranu listu država koje se nalaze kod obe.",
                r'''osoba1 = {"Spanija": 5, "Italija": 2, "Kuba": 3, "Grcka": 4}
osoba2 = {"Crna Gora": 4, "Grcka": 4, "Portugal": 5, "Spanija": 4}
''',
                r'''osoba1 = {"Spanija": 5, "Italija": 2, "Kuba": 3, "Grcka": 4}
osoba2 = {"Crna Gora": 4, "Grcka": 4, "Portugal": 5, "Spanija": 4}
print(sorted(set(osoba1) & set(osoba2)))''',
                "['Grcka', 'Spanija']"),
        # izvor: DZ03
        zadatak("Za Grčku i Španiju napravi rečnik ukupno, gde je vrednost zbir ocena obe osobe (prvo Grcka, pa Spanija), i ispiši ga. Ocene uzmi iz rečnika, ne prepisuj ih.",
                r'''osoba1 = {"Spanija": 5, "Italija": 2, "Kuba": 3, "Grcka": 4}
osoba2 = {"Crna Gora": 4, "Grcka": 4, "Portugal": 5, "Spanija": 4}
''',
                r'''osoba1 = {"Spanija": 5, "Italija": 2, "Kuba": 3, "Grcka": 4}
osoba2 = {"Crna Gora": 4, "Grcka": 4, "Portugal": 5, "Spanija": 4}
ukupno = {}
ukupno["Grcka"] = osoba1["Grcka"] + osoba2["Grcka"]
ukupno["Spanija"] = osoba1["Spanija"] + osoba2["Spanija"]
print(ukupno)''',
                "{'Grcka': 8, 'Spanija': 9}"),
        # izvor: Priprema 1
        zadatak("U rečniku su ocene studenata. Nikoli dodaj ocenu 8, dodaj studentkinju Iva sa ocenama [10, 9], a Marka obriši. Ispiši rečnik, a u drugom redu Anin prosek.",
                r'''ocene = {"Ana": [10, 9, 10, 8], "Marko": [7, 6, 8], "Nikola": [6, 7]}
''',
                r'''ocene = {"Ana": [10, 9, 10, 8], "Marko": [7, 6, 8], "Nikola": [6, 7]}
ocene["Nikola"].append(8)
ocene["Iva"] = [10, 9]
del ocene["Marko"]
print(ocene)
print(sum(ocene["Ana"]) / len(ocene["Ana"]))''',
                r'''{'Ana': [10, 9, 10, 8], 'Nikola': [6, 7, 8], 'Iva': [10, 9]}
9.25'''),
    ],
    # ---- 8. Naredbe grananja ----
    8: [
        # izvor: cas 13
        zadatak("Ako je temp za bar 5 stepeni veća od tražene, ispiši Toplo, ako je bar 5 stepeni manja, ispiši Hladno, a inače Normalno.",
                r'''temp = 17
trazena = 22
''',
                r'''temp = 17
trazena = 22
if temp - trazena >= 5:
    print("Toplo")
elif temp - trazena <= -5:
    print("Hladno")
else:
    print("Normalno")''',
                "Hladno"),
        # izvor: Priprema 1
        zadatak("Izračunaj BMI = masa / visina^2 (visina u metrima), zaokružen na jednu decimalu. Kategorije: manje od 18.5 pothranjenost, manje od 25 normalna, manje od 30 prekomerna, inače gojaznost. U jednom redu ispiši BMI i kategoriju.",
                r'''masa = 95
visina_cm = 180
''',
                r'''masa = 95
visina_cm = 180
bmi = round(masa / (visina_cm / 100) ** 2, 1)
if bmi < 18.5:
    k = "pothranjenost"
elif bmi < 25:
    k = "normalna"
elif bmi < 30:
    k = "prekomerna"
else:
    k = "gojaznost"
print(bmi, k)''',
                "29.3 prekomerna"),
        # izvor: cas 13
        zadatak("Ako string počinje malim slovom, promeni ga tako da počinje velikim, a ako počinje velikim, tako da počinje malim. Ostatak stringa ostaje isti. Ispiši rezultat.",
                r'''s = "ekonomija BEOGRAD"
''',
                r'''s = "ekonomija BEOGRAD"
if s[0] == s[0].lower():
    s = s[0].upper() + s[1:]
else:
    s = s[0].lower() + s[1:]
print(s)''',
                "Ekonomija BEOGRAD"),
        # izvor: cas 13
        zadatak("Zavisno od promenljive mera izračunaj površinu ili obim kruga poluprečnika r. Ispiši rezultat zaokružen na 2 decimale, a za bilo koju drugu meru ispiši Greska.",
                r'''import math
r = 3
mera = "obim"
''',
                r'''import math
r = 3
mera = "obim"
if mera == "povrsina":
    print(round(math.pi * r ** 2, 2))
elif mera == "obim":
    print(round(2 * math.pi * r, 2))
else:
    print("Greska")''',
                "18.85"),
        # izvor: Priprema 2
        zadatak("Grupa barkoda se određuje po početnim ciframa: 20 ili 21 je Alfa, 4 je Beta, od 501 do 549 je Gama, od 7000 do 7499 je Delta, a sve ostalo je nepoznata. Ispiši grupu za dati kod.",
                r'''kod = "7250123456786"
''',
                r'''kod = "7250123456786"
if kod[:2] in ("20", "21"):
    print("Alfa")
elif kod[0] == "4":
    print("Beta")
elif 501 <= int(kod[:3]) <= 549:
    print("Gama")
elif 7000 <= int(kod[:4]) <= 7499:
    print("Delta")
else:
    print("nepoznata")''',
                "Delta"),
        # izvor: Priprema 2
        zadatak(r'''Cena karte zavisi od sale (sala 1 je prva u listi). Ako sala ne postoji, ispiši Greska: sala. Ako broj karata nije veći od 0, ispiši Greska: karte. Inače ispiši ukupnu cenu.
Pazi: cene[-1] ne izaziva grešku.''',
                r'''cene = [400, 600, 800]
sala = 2
karata = 3
''',
                r'''cene = [400, 600, 800]
sala = 2
karata = 3
if sala < 1 or sala > len(cene):
    print("Greska: sala")
elif karata <= 0:
    print("Greska: karte")
else:
    print(cene[sala - 1] * karata)''',
                "1800"),
    ],
    # ---- 9. Petlje ----
    9: [
        # izvor: DZ03
        zadatak("Napravi rečnik u kome je ključ dužina reči, a vrednost broj reči te dužine u pasusu. Tačke i zarezi se ne računaju u dužinu. Ispiši rečnik sortiran po ključu.",
                r'''pasus = "The sight of a friendly face in London is a pleasant thing indeed, to a lonely man."
''',
                r'''pasus = "The sight of a friendly face in London is a pleasant thing indeed, to a lonely man."
recnik = {}
for rec in pasus.split():
    n = len(rec.strip(".,"))
    recnik[n] = recnik.get(n, 0) + 1
print(dict(sorted(recnik.items())))''',
                "{1: 3, 2: 4, 3: 2, 4: 1, 5: 2, 6: 3, 8: 2}"),
        # izvor: DZ03
        zadatak(r'''Broj je narcisoidan ako je jednak zbiru svojih cifara stepenovanih brojem cifara (153 = 1^3 + 5^3 + 3^3). Ispiši listu svih narcisoidnih brojeva iz date liste.
Pazi: stepen nije uvek 3.''',
                r'''brojevi = [153, 154, 370, 9474, 9475, 1741725]
''',
                r'''brojevi = [153, 154, 370, 9474, 9475, 1741725]
r = []
for b in brojevi:
    s = str(b)
    zbir = 0
    for c in s:
        zbir += int(c) ** len(s)
    if zbir == b:
        r.append(b)
print(r)''',
                "[153, 370, 9474, 1741725]"),
        # izvor: Case study 3
        zadatak("Kreni od n = 27. Ako je n paran, podeli ga sa 2, a ako je neparan, pomnoži ga sa 3 i dodaj 1. Stani kada n postane 1. U jednom redu ispiši broj koraka i najveći broj koji se pojavio.",
                r'''n = 27
''',
                r'''n = 27
koraci = 0
maks = n
while n != 1:
    if n % 2 == 0:
        n //= 2
    else:
        n = 3 * n + 1
    koraci += 1
    if n > maks:
        maks = n
print(koraci, maks)''',
                "111 9232"),
        # izvor: Case study 3
        zadatak("Prebroj slova u tekstu (veliko i malo slovo je isto, a sve što nije slovo se preskače). U jednom redu ispiši najčešće slovo i broj pojavljivanja.",
                r'''dnevnik = "Eksperiment 117 je uspeo. Uzorak je stabilan, a kapija se otvara tek kada se svi elementi poklope!"
''',
                r'''dnevnik = "Eksperiment 117 je uspeo. Uzorak je stabilan, a kapija se otvara tek kada se svi elementi poklope!"
brojac = {}
for z in dnevnik.lower():
    if z.isalpha():
        brojac[z] = brojac.get(z, 0) + 1
naj = max(brojac, key=brojac.get)
print(naj, brojac[naj])''',
                "e 13"),
        # izvor: Case study 5
        zadatak("Sat je vedar ako je oblačnost strogo manja od praga. Ispiši dužinu najdužeg niza uzastopnih vedrih sati. Pazi na niz koji traje do kraja liste.",
                r'''oblacnost = [80, 20, 10, 30, 5, 0, 15, 90, 10, 25, 5, 0]
prag = 30
''',
                r'''oblacnost = [80, 20, 10, 30, 5, 0, 15, 90, 10, 25, 5, 0]
prag = 30
naj = 0
tek = 0
for o in oblacnost:
    if o < prag:
        tek += 1
        naj = max(naj, tek)
    else:
        tek = 0
print(naj)''',
                "4"),
        # izvor: DZ03
        zadatak("Izraz (1 + 1/n)^n teži broju e. Ispiši najmanje n za koje je greška (razlika od math.e) manja od 0.0001.",
                r'''import math
''',
                r'''import math
n = 1
while math.e - (1 + 1 / n) ** n >= 0.0001:
    n += 1
print(n)''',
                "13591"),
    ],
    # ---- 10. Funkcije ----
    10: [
        # izvor: Priprema 1
        zadatak("Napiši funkciju je_prost(n) koja vraća True ako je n prost broj, a inače False. Brojevi manji od 2 nisu prosti.",
                r'''def je_prost(n):
    # tvoj kod ide ovde
    pass

print([n for n in range(-3, 50) if je_prost(n)])
''',
                r'''def je_prost(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True

print([n for n in range(-3, 50) if je_prost(n)])''',
                "[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]"),
        # izvor: DZ04
        zadatak("Napiši funkciju najblizi_broj(lista, n) koja vraća skup elemenata liste koji su najbliži broju n.",
                r'''def najblizi_broj(lista, n):
    # tvoj kod ide ovde
    pass

print(sorted(najblizi_broj([2, 3, 11, 9, 11, 14, 18], 10)))
print(sorted(najblizi_broj([5, 1, 7], 4)))
''',
                r'''def najblizi_broj(lista, n):
    d = min([abs(x - n) for x in lista])
    return {x for x in lista if abs(x - n) == d}

print(sorted(najblizi_broj([2, 3, 11, 9, 11, 14, 18], 10)))
print(sorted(najblizi_broj([5, 1, 7], 4)))''',
                r'''[9, 11]
[5]'''),
        # izvor: DZ04
        zadatak(r'''Džinijev koeficijent za sortirane prihode x1 <= ... <= xn je
G = 2 * (1*x1 + 2*x2 + ... + n*xn) / (n * zbir) - (n + 1) / n
Napiši funkciju dzini koja prima proizvoljan broj prihoda, u bilo kom redosledu.''',
                r'''def dzini(*prihodi):
    # tvoj kod ide ovde
    pass

print(round(dzini(40, 10, 30, 20), 4))
print(round(dzini(0, 0, 0, 10), 4))
''',
                r'''def dzini(*prihodi):
    x = sorted(prihodi)
    n = len(x)
    b = 0
    for i in range(n):
        b += (i + 1) * x[i]
    return 2 * b / (n * sum(x)) - (n + 1) / n

print(round(dzini(40, 10, 30, 20), 4))
print(round(dzini(0, 0, 0, 10), 4))''',
                r'''0.25
0.75'''),
        # izvor: Dodatni zadaci
        zadatak("Napiši funkciju kusur(racun, uplata) koja vraća rečnik: ključ je novčanica, a vrednost koliko se takvih novčanica vraća. Uvek se prvo daje najveća moguća. Novčanice koje nisu potrebne ne ulaze u rečnik.",
                r'''novcanice = [5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]

def kusur(racun, uplata):
    # tvoj kod ide ovde
    pass

print(kusur(11001, 15000))
print(kusur(500, 500))
''',
                r'''novcanice = [5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]

def kusur(racun, uplata):
    iznos = uplata - racun
    r = {}
    for n in novcanice:
        if iznos // n > 0:
            r[n] = iznos // n
            iznos %= n
    return r

print(kusur(11001, 15000))
print(kusur(500, 500))''',
                r'''{2000: 1, 1000: 1, 500: 1, 200: 2, 50: 1, 20: 2, 5: 1, 2: 2}
{}'''),
        # izvor: Priprema 2
        zadatak("U jednom koraku broj se zamenjuje zbirom svojih cifara, dok ne postane jednocifren. Napiši funkciju cifre_koraci(n) koja vraća torku (broj koraka, lista svih brojeva od n do kraja).",
                r'''def cifre_koraci(n):
    # tvoj kod ide ovde
    pass

print(cifre_koraci(9875))
print(cifre_koraci(7))
''',
                r'''def cifre_koraci(n):
    putanja = [n]
    while n >= 10:
        n = sum([int(c) for c in str(n)])
        putanja.append(n)
    return len(putanja) - 1, putanja

print(cifre_koraci(9875))
print(cifre_koraci(7))''',
                r'''(3, [9875, 29, 11, 2])
(0, [7])'''),
        # izvor: Dodatni zadaci
        zadatak("Trapezno pravilo: integral funkcije f od a do b približno je h/2 * (f(a) + 2 * (zbir f u unutrašnjim tačkama) + f(b)), gde je h = (b - a) / n, a unutrašnje tačke su a + k*h za k od 1 do n - 1. Napiši funkciju pravilo_trapez(f, a, b, n).",
                r'''def pravilo_trapez(f, a, b, n):
    # tvoj kod ide ovde
    pass

print(round(pravilo_trapez(lambda x: 2 * x, 0, 2, 10), 4))
print(round(pravilo_trapez(lambda x: x ** 2, 0, 3, 10), 4))
''',
                r'''def pravilo_trapez(f, a, b, n):
    h = (b - a) / n
    z = f(a) + f(b)
    for k in range(1, n):
        z += 2 * f(a + k * h)
    return h / 2 * z

print(round(pravilo_trapez(lambda x: 2 * x, 0, 2, 10), 4))
print(round(pravilo_trapez(lambda x: x ** 2, 0, 3, 10), 4))''',
                r'''4.0
9.045'''),
    ],
    # ---- 11. Upravljanje greškama ----
    11: [
        # izvor: Priprema 1
        zadatak("Napiši funkciju logaritmuj(lista) koja vraća novu listu prirodnih logaritama zaokruženih na 4 decimale. Gde logaritam ne može da se izračuna (nula, negativan broj, tekst) stavi None. Koristi try/except, bez provere sa if.",
                r'''import math

def logaritmuj(lista):
    # tvoj kod ide ovde
    pass

print(logaritmuj([1, 10, 0.5, -5, 0, 100, "abc", 1000]))
''',
                r'''import math

def logaritmuj(lista):
    nova = []
    for x in lista:
        try:
            nova.append(round(math.log(x), 4))
        except (ValueError, TypeError):
            nova.append(None)
    return nova

print(logaritmuj([1, 10, 0.5, -5, 0, 100, "abc", 1000]))''',
                "[0.0, 2.3026, -0.6931, None, None, 4.6052, None, 6.9078]"),
        # izvor: Priprema 2
        zadatak("Napiši funkciju prosek_ispravnih(zapisi) koja vraća prosek stringova koji mogu da se pretvore u ceo broj, a ostale preskače pomoću try/except. Ako nema nijednog ispravnog, funkcija podiže ValueError.",
                r'''def prosek_ispravnih(zapisi):
    # tvoj kod ide ovde
    pass

print(prosek_ispravnih(["10", "x", "20", "5.5"]))
try:
    print(prosek_ispravnih(["a", "b"]))
except ValueError:
    print("nema citljivih zapisa")
''',
                r'''def prosek_ispravnih(zapisi):
    b = []
    for z in zapisi:
        try:
            b.append(int(z))
        except ValueError:
            pass
    if not b:
        raise ValueError("nema zapisa")
    return sum(b) / len(b)

print(prosek_ispravnih(["10", "x", "20", "5.5"]))
try:
    print(prosek_ispravnih(["a", "b"]))
except ValueError:
    print("nema citljivih zapisa")''',
                r'''15.0
nema citljivih zapisa'''),
        # izvor: Case study 4
        zadatak("Funkcija prava_cena(zapis) vraća torku (najveća cifra, broj koji ostaje kada se izbace sva njena pojavljivanja). Ako ne ostane nijedna cifra, drugi broj je 0. Za negativan zapis funkcija podiže ValueError.",
                r'''def prava_cena(zapis):
    # tvoj kod ide ovde
    pass

for z in [7391948, 3929, 777, -5]:
    try:
        print(prava_cena(z))
    except ValueError:
        print("Greska")
''',
                r'''def prava_cena(zapis):
    if zapis < 0:
        raise ValueError("negativan zapis")
    t = str(zapis)
    m = max(t)
    o = t.replace(m, "")
    return int(m), int(o) if o else 0

for z in [7391948, 3929, 777, -5]:
    try:
        print(prava_cena(z))
    except ValueError:
        print("Greska")''',
                r'''(9, 73148)
(9, 32)
(7, 0)
Greska'''),
        # izvor: Case study 4
        zadatak(r'''Lunov algoritam: cifre se čitaju zdesna nalevo i svaka druga se udvostručuje. Ako je rezultat veći od 9, oduzima se 9. Kartica je ispravna ako je zbir svih cifara deljiv sa 10.
Napiši kartica_validna(broj). Ako broj nema od 13 do 19 znakova ili nisu sve cifre, funkcija podiže ValueError.''',
                r'''def kartica_validna(broj):
    # tvoj kod ide ovde
    pass

for b in ["4000123412341234", "4000123412341235", "12345", "4000123412a41234"]:
    try:
        print(kartica_validna(b))
    except ValueError:
        print("Greska")
''',
                r'''def kartica_validna(broj):
    if not 13 <= len(broj) <= 19 or not broj.isdigit():
        raise ValueError("los broj")
    zbir = 0
    for i, z in enumerate(broj[::-1]):
        c = int(z)
        if i % 2 == 1:
            c *= 2
            if c > 9:
                c -= 9
        zbir += c
    return zbir % 10 == 0

for b in ["4000123412341234", "4000123412341235", "12345", "4000123412a41234"]:
    try:
        print(kartica_validna(b))
    except ValueError:
        print("Greska")''',
                r'''True
False
Greska
Greska'''),
        # izvor: DZ04
        zadatak("Napiši razdvoji_datum(datum) koja za tekst oblika gggg-mm-dd vraća torku celih brojeva (godina, mesec, dan). Ako nema tri dela, delovi nisu brojevi, mesec nije od 1 do 12 ili dan nije od 1 do 31, podiže ValueError.",
                r'''def razdvoji_datum(datum):
    # tvoj kod ide ovde
    pass

for t in ["2022-11-04", "04.11.2022", "2022-13-04", "2022-aa-04"]:
    try:
        print(razdvoji_datum(t))
    except ValueError:
        print("Greska")
''',
                r'''def razdvoji_datum(datum):
    delovi = datum.split("-")
    if len(delovi) != 3:
        raise ValueError("oblik")
    g, m, d = int(delovi[0]), int(delovi[1]), int(delovi[2])
    if not (1 <= m <= 12 and 1 <= d <= 31):
        raise ValueError("opseg")
    return g, m, d

for t in ["2022-11-04", "04.11.2022", "2022-13-04", "2022-aa-04"]:
    try:
        print(razdvoji_datum(t))
    except ValueError:
        print("Greska")''',
                r'''(2022, 11, 4)
Greska
Greska
Greska'''),
        # izvor: Case study 5
        zadatak(r'''Snimanje traje 5400 sekundi. Za svaki unos ispiši jedan red:
- broj celih snimaka (5400 // ekspozicija) ako je unos ispravan
- Greska: nula ako je unos 0 (uhvati ZeroDivisionError)
- Greska: unos ako nije ceo broj, negativan je ili veći od 5400 (ValueError, za opseg koristi raise)''',
                r'''unosi = ["dva minuta", "-30", "0", "6000", "120"]
''',
                r'''unosi = ["dva minuta", "-30", "0", "6000", "120"]
for u in unosi:
    try:
        e = int(u)
        if e < 0 or e > 5400:
            raise ValueError
        print(5400 // e)
    except ZeroDivisionError:
        print("Greska: nula")
    except ValueError:
        print("Greska: unos")''',
                r'''Greska: unos
Greska: unos
Greska: nula
Greska: unos
45'''),
    ],
    # ---- 12. NumPy ----
    12: [
        # izvor: NumPy
        zadatak("Napravi niz od 5 vrednosti ravnomerno raspoređenih od 1 do 20, uključujući obe granice (np.linspace), i ispiši ga.",
                r'''import numpy as np
''',
                r'''import numpy as np
print(np.linspace(1, 20, 5))''',
                "[ 1.    5.75 10.5  15.25 20.  ]"),
        # izvor: NumPy
        zadatak("Od brojeva 1 do 6 napravi matricu M oblika (2, 3), a od brojeva 1 do 3 niz a. Ispiši M + a, pa u novom redu oblik rezultata. Koje pravilo emitovanja je ovde primenjeno?",
                r'''import numpy as np
''',
                r'''import numpy as np
M = np.arange(1, 7).reshape(2, 3)
a = np.arange(1, 4)
print(M + a)
print((M + a).shape)''',
                r'''[[2 4 6]
 [5 7 9]]
(2, 3)'''),
        # izvor: DZ04
        zadatak("Napiši funkciju obrnuta_jedinicna(n) koja vraća celobrojnu matricu n x n sa jedinicama na sporednoj dijagonali, a nulama svuda ostalo.",
                r'''import numpy as np

def obrnuta_jedinicna(n):
    # tvoj kod ide ovde
    pass

print(obrnuta_jedinicna(5))
''',
                r'''import numpy as np

def obrnuta_jedinicna(n):
    return np.eye(n, dtype=int)[::-1]

print(obrnuta_jedinicna(5))''',
                r'''[[0 0 0 0 1]
 [0 0 0 1 0]
 [0 0 1 0 0]
 [0 1 0 0 0]
 [1 0 0 0 0]]'''),
        # izvor: Priprema 1
        zadatak("Vrednost je ekstremna ako je manja od Q1 - 1.5 * IQR ili veća od Q3 + 1.5 * IQR, gde je IQR = Q3 - Q1. Napiši funkciju ekstremne(lista) koja vraća sortiranu listu takvih vrednosti. Kvartile računaj sa np.percentile.",
                r'''import numpy as np

def ekstremne(lista):
    # tvoj kod ide ovde
    pass

print(ekstremne([12, 15, 14, 10, 13, 16, 14, 15, 35, 13, 11, 14, -8, 15]))
print(ekstremne([5, 7, 6, 8, 7, 6, 5, 7]))
''',
                r'''import numpy as np

def ekstremne(lista):
    q1 = np.percentile(lista, 25)
    q3 = np.percentile(lista, 75)
    d = 1.5 * (q3 - q1)
    return sorted([x for x in lista if x < q1 - d or x > q3 + d])

print(ekstremne([12, 15, 14, 10, 13, 16, 14, 15, 35, 13, 11, 14, -8, 15]))
print(ekstremne([5, 7, 6, 8, 7, 6, 5, 7]))''',
                r'''[-8, 35]
[]'''),
        # izvor: Priprema OI
        zadatak("Za mesečnu prodaju kompresora ispiši u jednom redu prosek, medijanu i standardnu devijaciju uzorka (ddof=1), sve zaokruženo na 2 decimale.",
                r'''import numpy as np
prodaja = np.array([135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120])
''',
                r'''import numpy as np
prodaja = np.array([135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120])
print(round(prodaja.mean(), 2), round(np.median(prodaja), 2), round(prodaja.std(ddof=1), 2))''',
                "164.58 152.5 56.55"),
        # izvor: Priprema OI
        zadatak("U jednom redu ispiši mesec sa najvećom i mesec sa najmanjom prodajom. Koristi argmax i argmin.",
                r'''import numpy as np
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = np.array([135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120])
''',
                r'''import numpy as np
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = np.array([135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120])
print(meseci[prodaja.argmax()], meseci[prodaja.argmin()])''',
                "Mar Nov"),
        # izvor: Priprema OI
        zadatak("Izračunaj stopu promene prodaje u odnosu na prethodni mesec, u procentima. U prvom redu ispiši mesec sa najvećim rastom i stopu, a u drugom mesec sa najvećim padom i stopu (na 2 decimale).",
                r'''import numpy as np
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = np.array([135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120])
''',
                r'''import numpy as np
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = np.array([135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120])
s = np.diff(prodaja) / prodaja[:-1] * 100
print(meseci[s.argmax() + 1], round(s.max(), 2))
print(meseci[s.argmin() + 1], round(s.min(), 2))''',
                r'''Mar 120.69
Apr -43.75'''),
        # izvor: Case study 6
        zadatak("Matrica P je dnevna proizvodnja: redovi su mašine 1 do 4, a kolone dani od ponedeljka do petka. U prvom redu ispiši ukupnu proizvodnju po mašini, u drugom po danu, a u trećem broj najbolje mašine.",
                r'''import numpy as np
P = np.array([[50, 48, 52, 47, 53],
              [61, 60, 58, 62, 59],
              [45, 49, 47, 44, 50],
              [55, 57, 54, 56, 58]])
''',
                r'''import numpy as np
P = np.array([[50, 48, 52, 47, 53],
              [61, 60, 58, 62, 59],
              [45, 49, 47, 44, 50],
              [55, 57, 54, 56, 58]])
print(P.sum(axis=1))
print(P.sum(axis=0))
print(P.sum(axis=1).argmax() + 1)''',
                r'''[250 300 235 280]
[211 214 211 209 220]
2'''),
        # izvor: Case study 6
        zadatak("Senzor upisuje -999 kada ne radi. Pomoću maske izračunaj prosek ispravnih očitavanja, pa neispravna zameni tim prosekom. Ispiši broj neispravnih očitavanja, a u drugom redu popravljen niz.",
                r'''import numpy as np
x = np.array([21.5, -999, 22.5, 23.0, -999, 21.0])
''',
                r'''import numpy as np
x = np.array([21.5, -999, 22.5, 23.0, -999, 21.0])
lose = x == -999
x[lose] = x[~lose].mean()
print(lose.sum())
print(x)''',
                r'''2
[21.5 22.  22.5 23.  22.  21. ]'''),
        # izvor: DZ05
        zadatak("Izračunaj vrednosti f(x) = 4x / (4 + x^2) u 201 ravnomerno raspoređenoj tački na [-5, 5]. Ispiši u jednom redu tačku x u kojoj je f najveće i tu najveću vrednost, na 2 decimale. Bez petlje.",
                r'''import numpy as np
''',
                r'''import numpy as np
x = np.linspace(-5, 5, 201)
f = 4 * x / (4 + x ** 2)
print(round(x[f.argmax()], 2), round(f.max(), 2))''',
                "2.0 1.0"),
        # izvor: NumPy
        zadatak("Redovi matrice su studenti, a kolone predmeti. Od svake ocene oduzmi prosek njene kolone (bez petlje) i ispiši dobijenu matricu.",
                r'''import numpy as np
O = np.array([[10, 8, 6],
              [8, 6, 9],
              [6, 7, 9]])
''',
                r'''import numpy as np
O = np.array([[10, 8, 6],
              [8, 6, 9],
              [6, 7, 9]])
print(O - O.mean(axis=0))''',
                r'''[[ 2.  1. -2.]
 [ 0. -1.  1.]
 [-2.  0.  1.]]'''),
        # izvor: NumPy
        zadatak("Fabrika troši sve sate: 2x + y = 100 na krojenju i x + 3y = 150 na šivenju. Reši sistem pomoću np.linalg.solve i ispiši x i y u jednom redu, zaokruženo na 2 decimale.",
                r'''import numpy as np
''',
                r'''import numpy as np
r = np.linalg.solve([[2, 1], [1, 3]], [100, 150])
print(round(r[0], 2), round(r[1], 2))''',
                "30.0 40.0"),
    ],
    # ---- 13. Matplotlib ----
    13: [
        # izvor: DZ05
        zadatak(r'''Nacrtaj f(x) = e^(-x^2 / 2) za 200 tačaka na [-4, 4] i stavi naslov Gausova kriva. Na kraju ispiši naslov i broj tačaka:
print(plt.gca().get_title(), len(plt.gca().lines[0].get_xdata()))''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
x = np.linspace(-4, 4, 200)
plt.plot(x, np.exp(-x ** 2 / 2))
plt.title('Gausova kriva')
print(plt.gca().get_title(), len(plt.gca().lines[0].get_xdata()))''',
                "Gausova kriva 200"),
        # izvor: DZ05
        zadatak(r'''Nacrtaj cenu po godinama. Označi x-osu sa Godina, a y-osu sa Cena. Na kraju ispiši:
print(plt.gca().get_xlabel(), plt.gca().get_ylabel(), len(plt.gca().lines))''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
godine = [2019, 2020, 2021, 2022]
cene = [2.6, 2.2, 3.0, 4.0]
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
godine = [2019, 2020, 2021, 2022]
cene = [2.6, 2.2, 3.0, 4.0]
plt.plot(godine, cene)
plt.xlabel('Godina')
plt.ylabel('Cena')
print(plt.gca().get_xlabel(), plt.gca().get_ylabel(), len(plt.gca().lines))''',
                "Godina Cena 1"),
        # izvor: DZ05
        zadatak(r'''Na intervalu od -2pi do 2pi nacrtaj arctg(x) i -arctg(x) na istom grafiku, sa legendom arctg i -arctg (tim redom). Na kraju ispiši:
print([t.get_text() for t in plt.gca().get_legend().get_texts()])''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
x = np.linspace(-2 * np.pi, 2 * np.pi, 200)
plt.plot(x, np.arctan(x), label='arctg')
plt.plot(x, -np.arctan(x), label='-arctg')
plt.legend()
print([t.get_text() for t in plt.gca().get_legend().get_texts()])''',
                "['arctg', '-arctg']"),
        # izvor: DZ05
        zadatak(r'''Nacrtaj krivu y i pomoću plt.fill_between oboji površinu između krive i x-ose, sa providnošću alpha=0.3. Na kraju ispiši:
print(len(plt.gca().lines), plt.gca().collections[0].get_alpha())''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
x = np.linspace(0, 3, 100)
y = x ** 2
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
x = np.linspace(0, 3, 100)
y = x ** 2
plt.plot(x, y)
plt.fill_between(x, y, alpha=0.3)
print(len(plt.gca().lines), plt.gca().collections[0].get_alpha())''',
                "1 0.3"),
        # izvor: Priprema OI
        zadatak(r'''Prikaži prodaju po mesecima stubičastim dijagramom sa naslovom Prodaja po mesecima. Na kraju ispiši:
print(len(plt.gca().patches), plt.gca().get_title())''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]
plt.bar(meseci, prodaja)
plt.title('Prodaja po mesecima')
print(len(plt.gca().patches), plt.gca().get_title())''',
                "12 Prodaja po mesecima"),
        # izvor: Priprema OI
        zadatak(r'''Nacrtaj stubiće prodaje i preko njih isprekidanu horizontalnu liniju na visini proseka (plt.axhline). Na kraju ispiši:
linija = plt.gca().lines[0]
print(round(linija.get_ydata()[0], 2), linija.get_linestyle())''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]
plt.bar(meseci, prodaja)
plt.axhline(np.mean(prodaja), linestyle='--')
linija = plt.gca().lines[0]
print(round(linija.get_ydata()[0], 2), linija.get_linestyle())''',
                "164.58 --"),
        # izvor: Priprema OI
        zadatak("Napravi listu boja u kojoj je svaki stubić lightgray, a samo mesec sa najvećom prodajom navy. Nacrtaj stubiće tim bojama i na kraju ispiši listu boje.",
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]
boje = ['lightgray'] * 12
boje[int(np.argmax(prodaja))] = 'navy'
plt.bar(meseci, prodaja, color=boje)
print(boje)''',
                "['lightgray', 'lightgray', 'navy', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray']"),
        # izvor: DZ05
        zadatak("Uzorak je iz normalne raspodele N(12, 3.1). Nacrtaj njegov histogram sa 20 stubića. Funkcija plt.hist vraća tri vrednosti, a prva su visine stubića. Na kraju ispiši broj stubića i zbir visina kao ceo broj.",
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
np.random.seed(2026)
uzorak = np.random.normal(12, 3.1, 1000)
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
np.random.seed(2026)
uzorak = np.random.normal(12, 3.1, 1000)
visine, granice, _ = plt.hist(uzorak, bins=20)
print(len(visine), int(visine.sum()))''',
                "20 1000"),
        # izvor: DZ05
        zadatak(r'''Napravi tri grafikona jedan pored drugog (plt.subplots(1, 3)). U svakom nacrtaj histogram uzorka iz N(12, 3.1) veličine 10, 100 i 1000, a na x-osi ispiši n = 10, n = 100 i n = 1000. Na kraju ispiši oznake (ose su drugi rezultat funkcije subplots):
print([o.get_xlabel() for o in ose])''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
np.random.seed(2026)
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
np.random.seed(2026)
fig, ose = plt.subplots(1, 3)
for o, n in zip(ose, [10, 100, 1000]):
    o.hist(np.random.normal(12, 3.1, n))
    o.set_xlabel(f'n = {n}')
print([o.get_xlabel() for o in ose])''',
                "['n = 10', 'n = 100', 'n = 1000']"),
        # izvor: Priprema OI
        zadatak(r'''Prikaži prodaju dijagramom rasturanja (plt.scatter): na x-osi su redni brojevi meseci od 1 do 12. Na kraju ispiši broj tačaka i poslednju tačku:
t = plt.gca().collections[0].get_offsets()
print(len(t), t[-1].tolist())''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
meseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]
prodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]
plt.scatter(range(1, 13), prodaja)
t = plt.gca().collections[0].get_offsets()
print(len(t), t[-1].tolist())''',
                "12 [12.0, 120.0]"),
        # izvor: pandas
        zadatak(r'''Nacrtaj dve serije: SAD plavom (tab:blue) i Kanadu narandžastom bojom (tab:orange), obe sa tačkama (marker='o'), i prikaži x-osu od 0 do 5. Na kraju ispiši:
print([l.get_color() for l in plt.gca().lines], *plt.gca().get_xlim())''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
sad = [1.2, 1.4, 1.9, 2.3]
kanada = [1.9, 2.0, 2.4, 2.9]
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
sad = [1.2, 1.4, 1.9, 2.3]
kanada = [1.9, 2.0, 2.4, 2.9]
plt.plot(sad, color='tab:blue', marker='o')
plt.plot(kanada, color='tab:orange', marker='o')
plt.xlim(0, 5)
print([l.get_color() for l in plt.gca().lines], *plt.gca().get_xlim())''',
                "['tab:blue', 'tab:orange'] 0.0 5.0"),
        # izvor: Priprema OI
        zadatak(r'''Uporedi empirijske i teorijske verovatnoće zbira dve kockice grupisanim stubićima: empirijske pomeri za -0.2, teorijske za +0.2, oba niza širine 0.4, sa legendom simulacija i teorija. Na kraju ispiši:
print(len(plt.gca().patches), [t.get_text() for t in plt.gca().get_legend().get_texts()])''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
zbir = np.arange(2, 13)
emp = np.array([3, 5, 9, 11, 14, 16, 14, 12, 8, 5, 3])
teo = np.array([1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]) / 36 * 100
''',
                r'''import numpy as np
import matplotlib.pyplot as plt
plt.close('all')
zbir = np.arange(2, 13)
emp = np.array([3, 5, 9, 11, 14, 16, 14, 12, 8, 5, 3])
teo = np.array([1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]) / 36 * 100
plt.bar(zbir - 0.2, emp, width=0.4, label='simulacija')
plt.bar(zbir + 0.2, teo, width=0.4, label='teorija')
plt.legend()
print(len(plt.gca().patches), [t.get_text() for t in plt.gca().get_legend().get_texts()])''',
                "22 ['simulacija', 'teorija']"),
    ],
    # ---- 14. Pandas ----
    14: [
        # izvor: pandas
        zadatak("Od rečnika napravi DataFrame. U prvom redu ispiši njegov oblik, a u drugom listu imena kolona.",
                r'''import pandas as pd
podaci = {"grad": ["Beograd", "Nis", "Novi Sad"], "temp": [21, 24, 19]}
''',
                r'''import pandas as pd
podaci = {"grad": ["Beograd", "Nis", "Novi Sad"], "temp": [21, 24, 19]}
df = pd.DataFrame(podaci)
print(df.shape)
print(df.columns.tolist())''',
                r'''(3, 2)
['grad', 'temp']'''),
        # izvor: pandas
        zadatak("U prvom redu ispiši temperaturu u četvrtak (loc, preko imena), a u drugom vlažnost iz poslednjeg reda tabele (iloc, preko pozicije).",
                r'''import pandas as pd
df = pd.DataFrame({
    "Temperatura": [12, 15, 9, 7, 14],
    "Vlaznost": [40, 55, 70, 80, 45],
    "Vreme": ["Suncano", "Kisno", "Kisno", "Oblacno", "Suncano"],
}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])
''',
                r'''import pandas as pd
df = pd.DataFrame({
    "Temperatura": [12, 15, 9, 7, 14],
    "Vlaznost": [40, 55, 70, 80, 45],
    "Vreme": ["Suncano", "Kisno", "Kisno", "Oblacno", "Suncano"],
}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])
print(df.loc["Cet", "Temperatura"])
print(df.iloc[-1, 1])''',
                r'''7
45'''),
        # izvor: pandas
        zadatak("Pomoću maske izdvoji dane kada je vlažnost veća od 50 i vreme kišno. Ispiši listu tih dana (index).",
                r'''import pandas as pd
df = pd.DataFrame({
    "Temperatura": [12, 15, 9, 7, 14],
    "Vlaznost": [40, 55, 70, 80, 45],
    "Vreme": ["Suncano", "Kisno", "Kisno", "Oblacno", "Suncano"],
}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])
''',
                r'''import pandas as pd
df = pd.DataFrame({
    "Temperatura": [12, 15, 9, 7, 14],
    "Vlaznost": [40, 55, 70, 80, 45],
    "Vreme": ["Suncano", "Kisno", "Kisno", "Oblacno", "Suncano"],
}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])
maska = (df["Vlaznost"] > 50) & (df["Vreme"] == "Kisno")
print(df[maska].index.tolist())''',
                "['Uto', 'Sre']"),
        # izvor: pandas
        zadatak("Sortiraj tabelu po vremenu rastuće, a unutar istog vremena po temperaturi opadajuće. Ispiši listu dana u tom redosledu.",
                r'''import pandas as pd
df = pd.DataFrame({
    "Temperatura": [12, 15, 9, 7, 14],
    "Vlaznost": [40, 55, 70, 80, 45],
    "Vreme": ["Suncano", "Kisno", "Kisno", "Oblacno", "Suncano"],
}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])
''',
                r'''import pandas as pd
df = pd.DataFrame({
    "Temperatura": [12, 15, 9, 7, 14],
    "Vlaznost": [40, 55, 70, 80, 45],
    "Vreme": ["Suncano", "Kisno", "Kisno", "Oblacno", "Suncano"],
}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])
print(df.sort_values(by=["Vreme", "Temperatura"], ascending=[True, False]).index.tolist())''',
                "['Uto', 'Sre', 'Cet', 'Pet', 'Pon']"),
        # izvor: Defekti
        zadatak("Izračunaj ukupan broj defekata po mašini i ispiši ga kao rečnik (to_dict). Pazi: kolona broj je već broj defekata, pa se sabira, a ne broje se redovi.",
                r'''import pandas as pd
defekti = pd.DataFrame({
    "smena":  ["A", "A", "B", "B", "A", "A", "B", "B", "A", "B"],
    "masina": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],
    "dan":    ["Pon", "Pon", "Pon", "Pon", "Sre", "Sre", "Sre", "Sre", "Pet", "Pet"],
    "tip":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],
    "broj":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],
})
''',
                r'''import pandas as pd
defekti = pd.DataFrame({
    "smena":  ["A", "A", "B", "B", "A", "A", "B", "B", "A", "B"],
    "masina": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],
    "dan":    ["Pon", "Pon", "Pon", "Pon", "Sre", "Sre", "Sre", "Sre", "Pet", "Pet"],
    "tip":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],
    "broj":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],
})
print(defekti.groupby("masina")["broj"].sum().to_dict())''',
                "{1: 20, 2: 10, 3: 13, 4: 7}"),
        # izvor: Defekti
        zadatak("Izračunaj koliki procenat svih defekata nosi svaki tip, zaokruženo na jednu decimalu. Ispiši listu procenata redom za tip 1, 2 i 3.",
                r'''import pandas as pd
defekti = pd.DataFrame({
    "smena":  ["A", "A", "B", "B", "A", "A", "B", "B", "A", "B"],
    "masina": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],
    "dan":    ["Pon", "Pon", "Pon", "Pon", "Sre", "Sre", "Sre", "Sre", "Pet", "Pet"],
    "tip":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],
    "broj":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],
})
''',
                r'''import pandas as pd
defekti = pd.DataFrame({
    "smena":  ["A", "A", "B", "B", "A", "A", "B", "B", "A", "B"],
    "masina": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],
    "dan":    ["Pon", "Pon", "Pon", "Pon", "Sre", "Sre", "Sre", "Sre", "Pet", "Pet"],
    "tip":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],
    "broj":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],
})
p = defekti.groupby("tip")["broj"].sum()
print((p / p.sum() * 100).round(1).tolist())''',
                "[40.0, 50.0, 10.0]"),
        # izvor: Defekti
        zadatak("Ispiši u jednom redu dan sa najviše defekata, broj defekata tog dana i procenat u odnosu na sve defekte (na jednu decimalu).",
                r'''import pandas as pd
defekti = pd.DataFrame({
    "smena":  ["A", "A", "B", "B", "A", "A", "B", "B", "A", "B"],
    "masina": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],
    "dan":    ["Pon", "Pon", "Pon", "Pon", "Sre", "Sre", "Sre", "Sre", "Pet", "Pet"],
    "tip":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],
    "broj":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],
})
''',
                r'''import pandas as pd
defekti = pd.DataFrame({
    "smena":  ["A", "A", "B", "B", "A", "A", "B", "B", "A", "B"],
    "masina": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],
    "dan":    ["Pon", "Pon", "Pon", "Pon", "Sre", "Sre", "Sre", "Sre", "Pet", "Pet"],
    "tip":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],
    "broj":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],
})
p = defekti.groupby("dan")["broj"].sum()
print(p.idxmax(), p.max(), round(p.max() / p.sum() * 100, 1))''',
                "Sre 27 54.0"),
        # izvor: Defekti
        zadatak(r'''Napravi pivot tabelu: redovi su dani, kolone mašine, a vrednosti zbir kolone broj, sa nulom gde nema podataka. Sačuvaj je kao tabela i ispiši:
print(tabela.index.tolist())
print(tabela.astype(int).values.tolist())''',
                r'''import pandas as pd
defekti = pd.DataFrame({
    "smena":  ["A", "A", "B", "B", "A", "A", "B", "B", "A", "B"],
    "masina": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],
    "dan":    ["Pon", "Pon", "Pon", "Pon", "Sre", "Sre", "Sre", "Sre", "Pet", "Pet"],
    "tip":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],
    "broj":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],
})
''',
                r'''import pandas as pd
defekti = pd.DataFrame({
    "smena":  ["A", "A", "B", "B", "A", "A", "B", "B", "A", "B"],
    "masina": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],
    "dan":    ["Pon", "Pon", "Pon", "Pon", "Sre", "Sre", "Sre", "Sre", "Pet", "Pet"],
    "tip":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],
    "broj":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],
})
tabela = defekti.pivot_table("broj", index="dan", columns="masina", aggfunc="sum", fill_value=0)
print(tabela.index.tolist())
print(tabela.astype(int).values.tolist())''',
                r'''['Pet', 'Pon', 'Sre']
[[5, 0, 3, 0], [6, 3, 4, 2], [9, 7, 6, 5]]'''),
        # izvor: Priprema OI
        zadatak(r'''Za svaki pol izračunaj minimalan, prosečan i maksimalan broj poseta (agg), zaokruženo na 2 decimale. Rezultat sačuvaj kao r i ispiši:
print(r.index.tolist())
print(r.values.tolist())''',
                r'''import pandas as pd
df = pd.DataFrame({
    "Pol":    ["M", "Z", "M", "Z", "M", "Z", "M", "Z"],
    "Prihod": [20, 35, 60, 80, 45, 24, 90, 55],
    "Posete": [5, 3, 4, 1, 4, 6, 2, 3],
})
''',
                r'''import pandas as pd
df = pd.DataFrame({
    "Pol":    ["M", "Z", "M", "Z", "M", "Z", "M", "Z"],
    "Prihod": [20, 35, 60, 80, 45, 24, 90, 55],
    "Posete": [5, 3, 4, 1, 4, 6, 2, 3],
})
r = df.groupby("Pol")["Posete"].agg(["min", "mean", "max"]).round(2)
print(r.index.tolist())
print(r.values.tolist())''',
                r'''['M', 'Z']
[[2.0, 3.75, 5.0], [1.0, 3.25, 6.0]]'''),
        # izvor: Priprema OI
        zadatak("Pomoću pd.cut podeli prihod na kategorije Nizak (0, 25], Srednji (25, 50], Visok (50, 75] i Vrlo visok (75, 100]. Ispiši koliko kupaca ima u svakoj, kao listu tim redosledom.",
                r'''import pandas as pd
df = pd.DataFrame({
    "Pol":    ["M", "Z", "M", "Z", "M", "Z", "M", "Z"],
    "Prihod": [20, 35, 60, 80, 45, 24, 90, 55],
    "Posete": [5, 3, 4, 1, 4, 6, 2, 3],
})
''',
                r'''import pandas as pd
df = pd.DataFrame({
    "Pol":    ["M", "Z", "M", "Z", "M", "Z", "M", "Z"],
    "Prihod": [20, 35, 60, 80, 45, 24, 90, 55],
    "Posete": [5, 3, 4, 1, 4, 6, 2, 3],
})
k = pd.cut(df["Prihod"], bins=[0, 25, 50, 75, 100], labels=["Nizak", "Srednji", "Visok", "Vrlo visok"])
print(k.value_counts().sort_index().tolist())''',
                "[2, 2, 2, 2]"),
        # izvor: Case study 6
        zadatak("U koloni napojnica ima praznih vrednosti. U prvom redu ispiši koliko ih je, zatim ih zameni prosekom te kolone i u drugom redu ispiši kolonu kao listu.",
                r'''import pandas as pd
df = pd.DataFrame({"cena": [10.0, 8.0, 25.0, 12.0], "napojnica": [2.0, None, 4.0, None]})
''',
                r'''import pandas as pd
df = pd.DataFrame({"cena": [10.0, 8.0, 25.0, 12.0], "napojnica": [2.0, None, 4.0, None]})
print(df["napojnica"].isna().sum())
df["napojnica"] = df["napojnica"].fillna(df["napojnica"].mean())
print(df["napojnica"].tolist())''',
                r'''2
[2.0, 3.0, 4.0, 3.0]'''),
        # izvor: Case study 6
        zadatak("Dodaj kolonu procenat: napojnica kao procenat cene vožnje. Zatim ispiši prosečan procenat po načinu plaćanja kao rečnik, zaokruženo na 1 decimalu.",
                r'''import pandas as pd
voznje = pd.DataFrame({
    "placanje":  ["kartica", "kes", "kartica", "kes", "kartica"],
    "cena":      [10.0, 8.0, 25.0, 12.5, 20.0],
    "napojnica": [2.0, 0.0, 5.0, 0.5, 3.0],
})
''',
                r'''import pandas as pd
voznje = pd.DataFrame({
    "placanje":  ["kartica", "kes", "kartica", "kes", "kartica"],
    "cena":      [10.0, 8.0, 25.0, 12.5, 20.0],
    "napojnica": [2.0, 0.0, 5.0, 0.5, 3.0],
})
voznje["procenat"] = voznje["napojnica"] / voznje["cena"] * 100
print(voznje.groupby("placanje")["procenat"].mean().round(1).to_dict())''',
                "{'kartica': 18.3, 'kes': 2.0}"),
    ],
    # ---- 15. Monte Karlo ----
    15: [
        # izvor: Priprema OI
        zadatak("Matrica kocke ima 10000 redova, a svaki red su dve bačene kockice. Ispiši procenjenu verovatnoću da je zbir 7, na 3 decimale. Teorijska vrednost je 6/36.",
                r'''import numpy as np
np.random.seed(2026)
kocke = np.random.randint(1, 7, size=(10000, 2))
''',
                r'''import numpy as np
np.random.seed(2026)
kocke = np.random.randint(1, 7, size=(10000, 2))
print(round((kocke.sum(axis=1) == 7).mean(), 3))''',
                "0.168"),
        # izvor: DZ06
        zadatak("Chuck-a-Luck: biraš broj 3 i bacaju se tri kockice. Ako se broj ne pojavi, gubiš 1 dolar, a ako se pojavi k puta, dobijaš k dolara. Ispiši prosečan dobitak po igri na 3 decimale. Pomoć: np.where.",
                r'''import numpy as np
np.random.seed(2026)
kocke = np.random.randint(1, 7, size=(100000, 3))
''',
                r'''import numpy as np
np.random.seed(2026)
kocke = np.random.randint(1, 7, size=(100000, 3))
k = (kocke == 3).sum(axis=1)
print(round(np.where(k == 0, -1, k).mean(), 3))''',
                "-0.085"),
        # izvor: DZ06
        zadatak(r'''Novčić se baca dok razlika broja glava i pisama ne bude 3 (po apsolutnoj vrednosti). Napiši funkciju jedna_partija() koja vraća broj bacanja. Svako bacanje je jedan poziv np.random.randint(0, 2), gde je 1 glava.
Ako plaćaš 1 dolar po bacanju, a na kraju dobijaš 8, da li je igra isplativa?''',
                r'''import numpy as np
np.random.seed(2026)

def jedna_partija():
    # tvoj kod ide ovde
    pass

b = np.array([jedna_partija() for _ in range(2000)])
print(round((8 - b).mean(), 2), round((b < 8).mean(), 2))
''',
                r'''import numpy as np
np.random.seed(2026)

def jedna_partija():
    razlika = 0
    n = 0
    while abs(razlika) < 3:
        if np.random.randint(0, 2) == 1:
            razlika += 1
        else:
            razlika -= 1
        n += 1
    return n

b = np.array([jedna_partija() for _ in range(2000)])
print(round((8 - b).mean(), 2), round((b < 8).mean(), 2))''',
                "-1.12 0.56"),
        # izvor: DZ06
        zadatak("Guma traje u proseku 36500 km, sa standardnom devijacijom 5000. Za svakih 100 km ispod 30000 kompanija vraća kupcu 1 dolar (srazmerno). U jednom redu ispiši prosečan trošak po gumi i verovatnoću da je refundacija veća od 50 dolara, oba na 3 decimale. Pomoć: np.maximum.",
                r'''import numpy as np
np.random.seed(2026)
km = np.random.normal(36500, 5000, 100000)
''',
                r'''import numpy as np
np.random.seed(2026)
km = np.random.normal(36500, 5000, 100000)
r = np.maximum(30000 - km, 0) / 100
print(round(r.mean(), 3), round((r > 50).mean(), 3))''',
                "2.302 0.011"),
        # izvor: DZ06
        zadatak("Akcija danas vredi 39 dolara. Svaki red matrice p sadrži promene cene u četiri tromesečja jedne simulacije. U jednom redu ispiši prosečnu cenu i standardno odstupanje posle 12 meseci, na 2 decimale.",
                r'''import numpy as np
np.random.seed(2026)
promene = [-3, -2, 0, 1, 2, 3, 4]
ver = [0.05, 0.10, 0.25, 0.20, 0.20, 0.10, 0.10]
p = np.random.choice(promene, size=(50000, 4), p=ver)
''',
                r'''import numpy as np
np.random.seed(2026)
promene = [-3, -2, 0, 1, 2, 3, 4]
ver = [0.05, 0.10, 0.25, 0.20, 0.20, 0.10, 0.10]
p = np.random.choice(promene, size=(50000, 4), p=ver)
c = 39 + p.sum(axis=1)
print(round(c.mean(), 2), round(c.std(), 2))''',
                "42.79 3.73"),
        # izvor: Priprema OI
        zadatak("Nedeljnik se nabavlja za 100, prodaje za 250, a neprodat primerak vraća se za 30 dinara. Za svaku ponudu od 15, 20, 25, 30 i 35 primeraka izračunaj prosečan profit na istoj simuliranoj tražnji D. Ispiši ponudu sa najvećim prosečnim profitom. Pomoć: np.minimum, np.maximum.",
                r'''import numpy as np
np.random.seed(2026)
D = np.random.choice([15, 20, 25, 30, 35], size=20000, p=[0.10, 0.20, 0.30, 0.25, 0.15])
ponude = [15, 20, 25, 30, 35]
''',
                r'''import numpy as np
np.random.seed(2026)
D = np.random.choice([15, 20, 25, 30, 35], size=20000, p=[0.10, 0.20, 0.30, 0.25, 0.15])
ponude = [15, 20, 25, 30, 35]
pr = []
for q in ponude:
    profit = 250 * np.minimum(D, q) + 30 * np.maximum(q - D, 0) - 100 * q
    pr.append(profit.mean())
print(ponude[int(np.argmax(pr))])''',
                "30"),
        # izvor: DZ06
        zadatak("Monti Hol: iza jednih od troja vrata je automobil. Voditelj uvek otvara vrata sa kozom i nudi promenu izbora. U jednom redu ispiši verovatnoću dobitka ako takmičar zadrži izbor i ako ga promeni, na 2 decimale.",
                r'''import numpy as np
np.random.seed(2026)
auto = np.random.randint(0, 3, 100000)
izbor = np.random.randint(0, 3, 100000)
''',
                r'''import numpy as np
np.random.seed(2026)
auto = np.random.randint(0, 3, 100000)
izbor = np.random.randint(0, 3, 100000)
print(round((auto == izbor).mean(), 2), round((auto != izbor).mean(), 2))''',
                "0.34 0.66"),
        # izvor: cas 34-35
        zadatak("Vikrijeva aukcija: osobi A predmet vredi 110, a nudi 100 (hiljada dolara). Ponude osoba B i C su u nizovima. A dobija predmet ako je njena ponuda veća ili jednaka od obe, a plaća veću od te dve ponude. Inače je profit 0. U jednom redu ispiši prosečan profit i verovatnoću da A dobije predmet, na 2 decimale.",
                r'''import numpy as np
np.random.seed(2026)
B = np.random.uniform(90, 115, 50000)
C = np.random.uniform(80, 115, 50000)
''',
                r'''import numpy as np
np.random.seed(2026)
B = np.random.uniform(90, 115, 50000)
C = np.random.uniform(80, 115, 50000)
cena = np.maximum(B, C)
profit = np.where(cena <= 100, 110 - cena, 0)
print(round(profit.mean(), 2), round((cena <= 100).mean(), 2))''',
                "3.2 0.23"),
        # izvor: Rad na času
        zadatak("Napiši funkciju najduzi_niz(bacanja) koja vraća dužinu najdužeg niza uzastopnih glava (glava je 1). Test ispod računa i verovatnoću da u 100 bacanja postoji niz od bar 6 glava.",
                r'''import numpy as np
np.random.seed(2026)

def najduzi_niz(bacanja):
    # tvoj kod ide ovde
    pass

print(najduzi_niz([0, 0, 1, 1, 1, 0, 1, 1]))
serije = np.random.randint(0, 2, size=(2000, 100))
print(round(np.mean([najduzi_niz(s) >= 6 for s in serije]), 2))
''',
                r'''import numpy as np
np.random.seed(2026)

def najduzi_niz(bacanja):
    naj = 0
    tek = 0
    for b in bacanja:
        tek = tek + 1 if b == 1 else 0
        naj = max(naj, tek)
    return naj

print(najduzi_niz([0, 0, 1, 1, 1, 0, 1, 1]))
serije = np.random.randint(0, 2, size=(2000, 100))
print(round(np.mean([najduzi_niz(s) >= 6 for s in serije]), 2))''',
                r'''3
0.55'''),
        # izvor: Rad na času
        zadatak("Slučajne brojeve iz [0, 1] sabiramo dok zbir ne pređe 1. Napiši funkciju koliko() koja vraća koliko je brojeva sabrano. Svaki broj uzmi jednim pozivom np.random.random(). Na koju konstantu te podseća prosek?",
                r'''import numpy as np
np.random.seed(2026)

def koliko():
    # tvoj kod ide ovde
    pass

print(round(np.mean([koliko() for _ in range(20000)]), 2))
''',
                r'''import numpy as np
np.random.seed(2026)

def koliko():
    zbir = 0
    k = 0
    while zbir <= 1:
        zbir += np.random.random()
        k += 1
    return k

print(round(np.mean([koliko() for _ in range(20000)]), 2))''',
                "2.72"),
        # izvor: Rad na času
        zadatak("Kocka se baca dok ne padnu dve šestice zaredom. Napiši funkciju do_dve_sestice() koja vraća broj bacanja. Svako bacanje je jedan poziv np.random.randint(1, 7).",
                r'''import numpy as np
np.random.seed(2026)

def do_dve_sestice():
    # tvoj kod ide ovde
    pass

print(round(np.mean([do_dve_sestice() for _ in range(2000)]), 1))
''',
                r'''import numpy as np
np.random.seed(2026)

def do_dve_sestice():
    niz = 0
    n = 0
    while niz < 2:
        n += 1
        if np.random.randint(1, 7) == 6:
            niz += 1
        else:
            niz = 0
    return n

print(round(np.mean([do_dve_sestice() for _ in range(2000)]), 1))''',
                "42.0"),
        # izvor: Rad na času
        zadatak("Kockar ima 50 evra. U svakoj partiji ulaže 1 evro: dobija ga ako je np.random.random() < 0.49, a inače ga gubi. Igra dok ne dođe do 100 ili do 0. Napiši funkciju igra() koja vraća iznos na kraju (100 ili 0). Test ispisuje udeo igara u kojima je ostao bez novca.",
                r'''import numpy as np
np.random.seed(2026)

def igra():
    # tvoj kod ide ovde
    pass

print(round(np.mean([igra() == 0 for _ in range(200)]), 2))
''',
                r'''import numpy as np
np.random.seed(2026)

def igra():
    novac = 50
    while 0 < novac < 100:
        if np.random.random() < 0.49:
            novac += 1
        else:
            novac -= 1
    return novac

print(round(np.mean([igra() == 0 for _ in range(200)]), 2))''',
                "0.9"),
    ],
    # ---- 16. Optimizacija (LP) ----
    16: [
        # izvor: LP
        zadatak("Maksimizuj 40x + 30y uz uslove x + y <= 40 i 2x + y <= 60, x i y nenegativni. linprog uvek traži minimum, pa koeficijente funkcije cilja pomnoži sa -1. Ispiši x i y u jednom redu, na 1 decimalu.",
                r'''from scipy.optimize import linprog
''',
                r'''from scipy.optimize import linprog
r = linprog([-40, -30], A_ub=[[1, 1], [2, 1]], b_ub=[40, 60])
print(round(r.x[0], 1), round(r.x[1], 1))''',
                "20.0 20.0",
                lp_crtez([(1, 1, 40), (2, 1, 60)], (40, 30), True, (45, 65))),
        # izvor: LP
        zadatak("Fabrika pravi stolove (dobit 30) i stolice (dobit 50). Sto traži 1 h na mašini A i 3 h na mašini C, a stolica 2 h na mašini B i 2 h na mašini C. Mašine A, B i C rade najviše 4, 12 i 18 sati. Ispiši samo najveću ukupnu dobit, na 1 decimalu. Pazi na znak.",
                r'''from scipy.optimize import linprog
''',
                r'''from scipy.optimize import linprog
r = linprog([-30, -50], A_ub=[[1, 0], [0, 2], [3, 2]], b_ub=[4, 12, 18])
print(round(-r.fun, 1))''',
                "360.0",
                lp_crtez([(1, 0, 4), (0, 2, 12), (3, 2, 18)], (30, 50), True, (7, 10))),
        # izvor: LP
        zadatak("Problem ishrane: minimizuj trošak 0.60x + 0.35y uz uslove 5x + 7y >= 8, 4x + 2y >= 15 i 2x + y >= 3. linprog prima samo <=, pa uslove sa >= pomnoži sa -1. Ispiši najmanji trošak na 2 decimale.",
                r'''from scipy.optimize import linprog
''',
                r'''from scipy.optimize import linprog
r = linprog([0.60, 0.35], A_ub=[[-5, -7], [-4, -2], [-2, -1]], b_ub=[-8, -15, -3])
print(round(r.fun, 2))''',
                "2.25",
                lp_crtez([(-5, -7, -8), (-4, -2, -15), (-2, -1, -3)], (0.60, 0.35), False, (6, 9))),
        # izvor: LP
        zadatak("Ulažeš tačno 100 (hiljada evra) u obveznice (prinos 4%), akcije (9%) i štednju (2%). U akcije sme najviše 40, a u štednju mora bar 10. Uslov jednakosti ide u A_eq i b_eq, a ostalo u bounds. Ispiši ulaganja redom, na 1 decimalu, u jednom redu.",
                r'''from scipy.optimize import linprog
''',
                r'''from scipy.optimize import linprog
r = linprog([-0.04, -0.09, -0.02], A_eq=[[1, 1, 1]], b_eq=[100], bounds=[(0, None), (0, 40), (10, None)])
print(*[round(float(v), 1) for v in r.x])''',
                "50.0 40.0 10.0"),
        # izvor: Priprema OI
        zadatak(r'''Torba donosi 220, a novčanik 60 dolara. Torba traži 1.5 h krojenja, 0.9 h šivenja i 5 stopa kože, a novčanik 0.5 h, 0.3 h i 1.5 stopa. Na raspolaganju je 220 h krojenja, 160 h šivenja i 1500 stopa kože. Prekovremeni sat krojenja košta 18, a šivenja 12 dolara, ukupno najviše 250 sati. Mora se napraviti bar 150 torbi i 300 novčanika.
Postavi model i ispiši najveći profit na 1 decimalu.''',
                r'''from scipy.optimize import linprog
# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)
''',
                r'''from scipy.optimize import linprog
# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)
c = [-220, -60, 18, 12]
A = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]
gr = [(150, None), (300, None), (0, None), (0, None)]
r = linprog(c, A_ub=A, b_ub=[220, 160, 1500, 250], bounds=gr)
print(round(-r.fun, 1))''',
                "49707.5"),
        # izvor: Priprema OI
        zadatak("Isti model kao u prethodnom nivou, sada sa postavljenim podacima. Reši ga i u jednom redu ispiši optimalan broj torbi, novčanika i prekovremenih sati za krojenje i šivenje, na 1 decimalu.",
                r'''from scipy.optimize import linprog
# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)
c = [-220, -60, 18, 12]
A = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]
gr = [(150, None), (300, None), (0, None), (0, None)]
b = [220, 160, 1500, 250]
''',
                r'''from scipy.optimize import linprog
# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)
c = [-220, -60, 18, 12]
A = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]
gr = [(150, None), (300, None), (0, None), (0, None)]
b = [220, 160, 1500, 250]
r = linprog(c, A_ub=A, b_ub=b, bounds=gr)
print(*[round(float(v), 1) for v in r.x])''',
                "162.5 300.0 173.8 76.2"),
        # izvor: Priprema OI
        zadatak("Dualna cena: za koliko raste najveći profit ako se ukupan broj prekovremenih sati poveća sa 250 na 251? Reši oba modela i ispiši razliku na 1 decimalu.",
                r'''from scipy.optimize import linprog
# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)
c = [-220, -60, 18, 12]
A = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]
gr = [(150, None), (300, None), (0, None), (0, None)]
b = [220, 160, 1500, 250]
''',
                r'''from scipy.optimize import linprog
# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)
c = [-220, -60, 18, 12]
A = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]
gr = [(150, None), (300, None), (0, None), (0, None)]
b = [220, 160, 1500, 250]
r1 = linprog(c, A_ub=A, b_ub=b, bounds=gr)
r2 = linprog(c, A_ub=A, b_ub=[220, 160, 1500, 251], bounds=gr)
print(round(r1.fun - r2.fun, 1))''',
                "75.9"),
        # izvor: Priprema OI
        zadatak("Usko grlo: ograničenje je iskorišćeno do kraja kada mu je slack jednak 0. Reši model i ispiši listu imena ograničenja kojima je slack približno 0 (manji od 0.001).",
                r'''from scipy.optimize import linprog
# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)
c = [-220, -60, 18, 12]
A = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]
gr = [(150, None), (300, None), (0, None), (0, None)]
b = [220, 160, 1500, 250]
imena = ["krojenje", "sivenje", "koza", "prekovremeni"]
''',
                r'''from scipy.optimize import linprog
# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)
c = [-220, -60, 18, 12]
A = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]
gr = [(150, None), (300, None), (0, None), (0, None)]
b = [220, 160, 1500, 250]
imena = ["krojenje", "sivenje", "koza", "prekovremeni"]
r = linprog(c, A_ub=A, b_ub=b, bounds=gr)
print([i for i, s in zip(imena, r.slack) if s < 0.001])''',
                "['krojenje', 'sivenje', 'prekovremeni']"),
        # izvor: Priprema OI
        zadatak("Broj torbi i novčanika mora da bude ceo broj, a prekovremeni sati ne moraju. Dodaj parametar integrality i ispiši najveći profit na 1 decimalu. Zašto ne može da bude veći nego bez tog uslova?",
                r'''from scipy.optimize import linprog
# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)
c = [-220, -60, 18, 12]
A = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]
gr = [(150, None), (300, None), (0, None), (0, None)]
b = [220, 160, 1500, 250]
''',
                r'''from scipy.optimize import linprog
# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)
c = [-220, -60, 18, 12]
A = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]
gr = [(150, None), (300, None), (0, None), (0, None)]
b = [220, 160, 1500, 250]
r = linprog(c, A_ub=A, b_ub=b, bounds=gr, integrality=[1, 1, 0, 0])
print(round(-r.fun, 1))''',
                "49663.8"),
        # izvor: LP
        zadatak("Transportni problem: skladišta S1 i S2 imaju 80 i 70 jedinica, a prodavnice traže tačno 50, 60 i 40. Troškovi po jedinici su u matrici T (red je skladište). Promenljive poređaj kao x11, x12, x13, x21, x22, x23 i ispiši najmanji ukupan trošak na 1 decimalu.",
                r'''from scipy.optimize import linprog
T = [[4, 6, 9],
     [5, 3, 8]]
''',
                r'''from scipy.optimize import linprog
T = [[4, 6, 9],
     [5, 3, 8]]
c = T[0] + T[1]
A_eq = [[1, 0, 0, 1, 0, 0], [0, 1, 0, 0, 1, 0], [0, 0, 1, 0, 0, 1]]
A_ub = [[1, 1, 1, 0, 0, 0], [0, 0, 0, 1, 1, 1]]
r = linprog(c, A_ub=A_ub, b_ub=[80, 70], A_eq=A_eq, b_eq=[50, 60, 40])
print(round(r.fun, 1))''',
                "730.0"),
        # izvor: LP
        zadatak("Problem ranca: svaki projekat se ili bira ili ne (0 ili 1). Budžet je 10. Izaberi projekte sa najvećom ukupnom dobiti i ispiši listu njihovih imena. Pomoć: bounds=(0, 1) i integrality=1.",
                r'''from scipy.optimize import linprog
imena = ["A", "B", "C", "D"]
dobit = [10, 13, 7, 8]
cena = [5, 7, 3, 4]
''',
                r'''from scipy.optimize import linprog
imena = ["A", "B", "C", "D"]
dobit = [10, 13, 7, 8]
cena = [5, 7, 3, 4]
r = linprog([-d for d in dobit], A_ub=[cena], b_ub=[10], bounds=(0, 1), integrality=1)
print([i for i, v in zip(imena, r.x) if v > 0.5])''',
                "['B', 'C']"),
        # izvor: SciPy
        zadatak("Portfolio dve nezavisne akcije ima varijansu 0.04 * w1^2 + 0.09 * w2^2, a udeli moraju da zadovolje w1 + w2 = 1. Funkcija nije linearna, pa koristi minimize sa parametrom constraints. Ispiši w1 i w2 na 2 decimale, u jednom redu.",
                r'''from scipy.optimize import minimize
''',
                r'''from scipy.optimize import minimize
u = {"type": "eq", "fun": lambda w: w[0] + w[1] - 1}
r = minimize(lambda w: 0.04 * w[0] ** 2 + 0.09 * w[1] ** 2, x0=[0.5, 0.5], constraints=u)
print(round(r.x[0], 2), round(r.x[1], 2))''',
                "0.69 0.31"),
    ],
}


def get_task(floor, level):
    """Vraća zadatak za sprat i nivo (oba od 1)."""
    if floor in QUIZ:
        i, code_level = divmod(level - 1, 2)
        return CODE[floor][i] if code_level else QUIZ[floor][i]
    return CODE[floor][level - 1]
