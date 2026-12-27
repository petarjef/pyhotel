"""Skriveni primeri za CHECK.

Kad je ispis tacan, kod igraca se pokrece jos nekoliko puta, sa drugim podacima, pa
print(rezultat) vise ne prolazi. Vrste primera:

podaci(n="274", ispis=...)     pocetnoj promenljivoj n se zameni vrednost
poziv("kusur(1, 10000)", ...)  funkcija igraca se pozove sa drugim argumentima
stanje(opis, izraz, ...)       izraz posle koda igraca, npr. sta je stvarno nacrtano
zamena((2.5, 3.5), ispis=...)  svaki broj 2.5 u kodu igraca se zameni sa 3.5 (zadaci bez pocetnih podataka)

Nemaju ih samo zadaci iz NO_CHECKS, u kojima se otkucava zadata recenica. CHECKER radi i na desktopu i na
webu (ide u data.js). verify_tasks.py proverava da resenje prolazi sve primere, a da pocetni
kod sa print(rezultat) ne prolazi.
"""

import json

MARK = "@@CHECK@@"   # iza ove oznake je JSON sa ispisima, koji igrac ne vidi

CHECKER = r'''
import ast, io, json, sys

class _Stop(BaseException):
    pass

class _Buffer(io.StringIO):
    def write(self, s):
        if self.tell() > 100000:      # beskonacna petlja sa print-om
            raise _Stop
        return super().write(s)

def _values(data):
    """Vrednosti se racunaju ovde, da ne zavise od toga sta je igrac uvezao."""
    space = {}
    text = " ".join(data.values())
    if "np." in text:
        import numpy
        space["np"] = numpy
    if "pd." in text:
        import pandas
        space["pd"] = pandas
    return {name: eval(value, space) for name, value in data.items()}

def _one(code, test):
    space = {"__name__": "__main__"}
    try:
        shell = get_ipython()         # desktop: kod moze da ima %naredbe
        code = shell.transform_cell(code)
        space["get_ipython"] = get_ipython
    except NameError:
        pass
    tree = ast.parse(code)
    swap = dict(test.get("swap", []))
    numbers = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and type(n.value) in (int, float) and n.value in swap]
    if swap and not numbers:          # rezultat je prepisan, a ne izracunat
        return {"out": "", "missing": [str(old) for old in swap]}
    for node in numbers:
        node.value = swap[node.value]
    data = _values(test.get("data", {}))
    missing = set(data)
    for node in tree.body:            # menja se samo prva dodela svake promenljive
        target = node.targets[0] if isinstance(node, ast.Assign) and len(node.targets) == 1 else getattr(node, "target", None)
        name = getattr(target, "id", None)
        if isinstance(node, (ast.Assign, ast.AnnAssign)) and name in missing:
            missing.discard(name)
            space["_test_" + name] = data[name]
            node.value = ast.copy_location(ast.Name("_test_" + name, ast.Load()), target)
    if missing:
        return {"out": "", "missing": sorted(missing)}
    last = None
    if tree.body and isinstance(tree.body[-1], ast.Expr):   # kao Jupyter: poslednji izraz se ispisuje
        last = ast.Expression(tree.body.pop().value)
    plt = sys.modules.get("matplotlib.pyplot")
    if plt:                           # plt.show() bi zatvorio sliku pre provere
        show, plt.show = plt.show, lambda *a, **k: None
    old = sys.stdout
    sys.stdout = buffer = _Buffer()
    error = ""
    try:
        exec(compile(ast.fix_missing_locations(tree), "<code>", "exec"), space)
        if last is not None:
            value = eval(compile(ast.fix_missing_locations(last), "<code>", "eval"), space)
            if value is not None:
                print(repr(value))
        if "call" in test:
            sys.stdout = buffer = _Buffer()                 # vazi samo rezultat poziva
            print(eval(test["call"], space))
    except (Exception, SystemExit, _Stop) as e:
        error = "previše ispisa" if isinstance(e, _Stop) else type(e).__name__
    finally:
        sys.stdout = old
        if plt:
            plt.show = show
            plt.close("all")
    return {"out": buffer.getvalue()[:5000] + error}

def _all(text):
    code, tests = json.loads(text)
    print("@@CHECK@@" + json.dumps([_one(code, t) for t in tests]))
'''


def program(code, tests):
    """Program koji pusta kod igraca na svim primerima i ispisuje MARK i JSON (isto kao checkProgram u docs/app.js)."""
    data = json.dumps([code, tests])
    # biblioteke za primere; u browseru ih Pyodide ucitava po ovim redovima
    libs = "".join(f"import {lib}\n" for lib, short in (("numpy", "np."), ("pandas", "pd.")) if short in json.dumps(tests))
    return f"{libs}_check = {{}}\nexec({json.dumps(CHECKER)}, _check)\n_check['_all']({json.dumps(data)})\n"


def results(text):
    """Rezultati iz ispisa programa, ili None ako provera nije zavrsena (STOP, ugasen kernel).
    Trazi se MARK i zagrada, jer sam MARK stoji i u tragu greske.
    """
    if MARK + "[" not in text:
        return None
    return json.loads("[" + text.split(MARK + "[")[1].splitlines()[0])


def explain(test, result):
    """Sta pise igracu kad kod ne prodje primer (isto kao explainCheck u docs/app.js)."""
    if result.get("missing"):
        names = ", ".join(result["missing"])
        if "swap" in test:
            return ("Ispis je tačan, ali rezultat treba da izračunaš, a ne da ga prepišeš.\n"
                    f"U kodu nema brojeva iz zadatka: {names}")
        return (f"Ispis je tačan, ali CHECK proba i druge podatke, a nema početnog reda za: {names}\n"
                "Vrati taj red iz zadatka (npr. dugmetom BACK i ponovnim ulaskom), pa pritisni CHECK.")
    if "opis" in test:
        what = "Provereno: " + test["opis"]
    elif "call" in test:
        what = "Provereno: " + test["call"]
    elif "swap" in test:
        what = "Provereno sa drugim brojevima u tvom kodu:\n" + "\n".join(f"umesto {old} stoji {new}" for old, new in test["swap"])
    else:
        what = "Provereno sa:\n" + "\n".join(f"{k} = {v}" for k, v in test["data"].items())
    return f"Ispis za dati primer je tačan, ali za drugi primer nije.\n{what}\n\nTvoj rezultat:\n{result['out'].strip() or '(nema ispisa)'}"


def podaci(ispis, **data):
    return {"data": data, "expected": ispis}


def poziv(izraz, ispis):
    return {"call": izraz, "expected": ispis}


def stanje(opis, izraz, ispis):
    return {"opis": opis, "call": izraz, "expected": ispis}


def zamena(*brojevi, ispis):
    return {"swap": [list(par) for par in brojevi], "expected": ispis}


NO_CHECKS = {(2, 6), (2, 8)}   # igrac treba da otkuca zadatu recenicu, pa nema sta da se menja

CHECKS = {
    (1, 2): [
        zamena((2.5, 3.5), ispis='147.625'),
    ],
    (1, 4): [
        podaci(a='3', p='11', ispis='1 True'),
        podaci(a='5', p='13', ispis='1 True'),
        podaci(a='2', p='9', ispis='4 False'),
    ],
    (1, 6): [
        podaci(n='7', ispis='861'),
        podaci(n='1', ispis='123'),
        podaci(n='9', ispis='1107'),
    ],
    (1, 8): [
        podaci(t='59', ispis='0 0 59'),
        podaci(t='3600', ispis='1 0 0'),
        podaci(t='86399', ispis='23 59 59'),
    ],
    (1, 10): [
        podaci(n='274', ispis='13 472'),
        podaci(n='905', ispis='14 509'),
        podaci(n='118', ispis='10 811'),
    ],
    (1, 12): [
        zamena((9.1, 9.4), (87, 80), ispis='True\nFalse'),
    ],
    (2, 2): [
        podaci(s='"Statistika eksperimenti"', ispis='Statistika\neksperimenti\nStatistika-eksperimenti'),
    ],
    (2, 4): [
        podaci(s='"Statistika eksperimenti"', ispis='ist tsi'),
        podaci(s='"abcdefghijklmnopqrstuvw"', ispis='efg gfe'),
    ],
    (2, 10): [
        podaci(ime='"Ana"', prezime='"Jovanovic"', ispiti='"7"', ispis='A.J.\nJov7a'),
        podaci(ime='"Milica"', prezime='"Savic"', ispiti='"12"', ispis='M.S.\nSav12a'),
    ],
    (2, 12): [
        podaci(naslov='"RANG LISTA"', ispis='RANG LISTA\n=========='),
        podaci(naslov='"PLAN"', ispis='PLAN\n===='),
    ],
    (3, 2): [
        podaci(iskustvo_str='"True"', ispis="True <class 'bool'>"),
    ],
    (3, 4): [
        podaci(prosek='9.5', ispiti='3', iskustvo='False', ispis='True False False True'),
        podaci(prosek='7.0', ispiti='8', iskustvo='True', ispis='False True False True'),
        podaci(prosek='8.5', ispiti='2', iskustvo='False', ispis='False False False False'),
        podaci(prosek='9.0', ispiti='9', iskustvo='True', ispis='True True True True'),
    ],
    (3, 6): [
        podaci(prosek='9.0', ispiti='4', iskustvo='False', ispis='98.0'),
        podaci(prosek='6.5', ispiti='7', iskustvo='True', ispis='84.0'),
    ],
    (3, 8): [
        podaci(igrac1='"7"', igrac2='"7"', ispis='True 0'),
        podaci(igrac1='"20"', igrac2='"4"', ispis='False 16'),
    ],
    (3, 10): [
        podaci(n='"7"', ispis='861'),
        podaci(n='"2"', ispis='246'),
    ],
    (3, 12): [
        podaci(g1='2000', g2='2100', ispis='True False'),
        podaci(g1='2023', g2='1600', ispis='False True'),
        podaci(g1='1996', g2='1800', ispis='True False'),
    ],
    (4, 2): [
        podaci(prihodi='[100, 90, 95, 210, 205, 140, 130, 125, 160, 170, 180, 111]', ispis='[100, 90, 95]\n[170, 180, 111]'),
        podaci(prihodi='[7, 3, 9, 1, 4, 8, 2, 6, 5, 12, 10, 11]', ispis='[7, 3, 9]\n[12, 10, 11]'),
    ],
    (4, 4): [
        podaci(prihodi='[100, 90, 95, 210, 205, 140, 130, 125, 160, 170, 180, 111]', ispis='[90, 210, 140, 125, 170, 111]\n[111, 170, 125, 140, 210, 90]'),
        podaci(prihodi='[7, 3, 9, 1, 4, 8, 2, 6, 5, 12, 10, 11]', ispis='[3, 1, 8, 6, 12, 11]\n[11, 12, 6, 8, 1, 3]'),
    ],
    (4, 6): [
        podaci(prihodi='[100, 90, 95, 210, 205, 140, 130, 125, 160, 170, 180, 111]', ispis='[[100, 90, 95], [210, 205, 140], [130, 125, 160], [170, 180, 111]]\n125'),
        podaci(prihodi='[7, 3, 9, 1, 4, 8, 2, 6, 5, 12, 10, 11]', ispis='[[7, 3, 9], [1, 4, 8], [2, 6, 5], [12, 10, 11]]\n6'),
    ],
    (4, 8): [
        podaci(prihodi='[100, 90, 95, 210, 205, 140, 130, 125, 160, 170, 180, 111]', ispis='36'),
        podaci(prihodi='[7, 3, 9, 1, 4, 8, 2, 6, 5, 12, 10, 11]', ispis='14'),
    ],
    (4, 10): [
        podaci(prihodi='[100, 90, 95, 210, 205, 140, 130, 125, 160, 170, 180, 111]', ispis='apr 210'),
        podaci(prihodi='[7, 3, 9, 1, 4, 8, 2, 6, 5, 12, 10, 11]', ispis='okt 12'),
    ],
    (4, 12): [
        podaci(a='[1.7, 18.7, 1.9, 1.6]', ispis='[1.9, 1.87, 1.7, 1.6]\n1.77'),
        podaci(a='[18.7, 2.01, 1.66, 1.72, 1.8]', ispis='[2.01, 1.87, 1.8, 1.72, 1.66]\n1.81'),
    ],
    (5, 2): [
        podaci(ime='"petar"', prezime='"ilic"', grad='"rim"', drzava='"italija"', ispis='Petar Ilic putuje u Rim, ITALIJA.'),
        podaci(ime='"ana"', prezime='"savic"', grad='"bec"', drzava='"austrija"', ispis='Ana Savic putuje u Bec, AUSTRIJA.'),
    ],
    (5, 4): [
        podaci(signal='"  ####   D-A-R-G-O-E-B  #  "', ispis='beograd'),
        podaci(signal='" #  M-U-Z-E-J  ### "', ispis='jezum'),
    ],
    (5, 6): [
        podaci(signal='"ab#PRAVO_VREME=0930#x"', ispis='15 0930'),
        podaci(signal='"PRAVO_VREME=2359"', ispis='12 2359'),
        podaci(signal='"#VREME:1111#zz#VREME=2222#PRAVO_VREME=0701#1234"', ispis='38 0701'),
    ],
    (5, 8): [
        podaci(koren='5', nzd='12', ispis='0512'),
        podaci(koren='60', nzd='30', ispis='6030'),
        podaci(koren='3', nzd='0', ispis='0300'),
    ],
    (5, 10): [
        podaci(dokazi='[[900, "Savic"], [300, "Maric"], [50, "TEST"]]', ispis="[[900, 'Savic'], [300, 'Maric'], [50, 'TEST']]\n[[900, 'Savic'], [5300, 'Maric'], [1200, 'Nikolic']]"),
        podaci(dokazi='[[77, "Lukic"], [300, "Maric"], [50, "TEST"], [640, "Simic"]]', ispis="[[77, 'Lukic'], [300, 'Maric'], [50, 'TEST'], [640, 'Simic']]\n[[77, 'Lukic'], [5300, 'Maric'], [640, 'Simic'], [1200, 'Nikolic']]"),
    ],
    (5, 12): [
        podaci(tekst='"Danas ucimo Pajton, sutra pisemo program."', ispis='danas-ucimo-pajton-sutra-pisemo-program\n6 program'),
        podaci(tekst='"Model je dobar. Podaci, nazalost, nisu."', ispis='model-je-dobar-podaci-nazalost-nisu\n6 nazalost'),
    ],
    (6, 2): [
        zamena((1103, 1203), ispis='2.8804462'),
    ],
    (6, 4): [
        zamena((39, 40), (32, 33), ispis='18643560 True'),
    ],
    (6, 6): [
        zamena((52, 50), ispis='307619'),
    ],
    (6, 8): [
        zamena((1764, 1849), (35, 42), ispis='43 21'),
    ],
    (6, 10): [
        zamena((2.5, 1.5), (3.45, 5.45), ispis='4.48 1.7'),
    ],
    (6, 12): [
        zamena((7, 5), ispis='[2, 17, 23, 30, 34]'),
    ],
    (7, 2): [
        podaci(sifrarnik='{"x": 1, "y": 2}', ispis="{1: 'x', 2: 'y'}"),
        podaci(sifrarnik='{"m": 30, "a": 9, "t": 12, "e": 50, "z": 3}', ispis="{30: 'm', 9: 'a', 12: 't', 50: 'e', 3: 'z'}"),
    ],
    (7, 4): [
        podaci(hodnik='["K1", "K2", "K1"]', server='["K3"]', sef='["K2", "K3"]', ispis='3'),
        podaci(hodnik='["K5", "K6"]', server='["K7", "K8", "K7"]', sef='["K9"]', ispis='5'),
    ],
    (7, 6): [
        podaci(hodnik='["K1", "K2", "K3"]', server='["K3", "K1"]', sef='["K1", "K3", "K8"]', ovlasceni='{"K3", "K2"}', ispis='K1'),
        podaci(hodnik='["K7", "K5"]', server='["K5", "K6"]', sef='["K6", "K5"]', ovlasceni='{"K6"}', ispis='K5'),
    ],
    (7, 8): [
        podaci(osoba1='{"Malta": 3, "Kuba": 5, "Italija": 1}', osoba2='{"Kuba": 2, "Italija": 4, "Malta": 5}', ispis="['Italija', 'Kuba', 'Malta']"),
        podaci(osoba1='{"Kuba": 5}', osoba2='{"Malta": 1}', ispis='[]'),
    ],
    (7, 10): [
        podaci(osoba1='{"Spanija": 1, "Grcka": 2}', osoba2='{"Grcka": 5, "Kuba": 3, "Spanija": 3}', ispis="{'Grcka': 7, 'Spanija': 4}"),
    ],
    (7, 12): [
        podaci(ocene='{"Ana": [6, 7], "Marko": [10], "Nikola": [9]}', ispis="{'Ana': [6, 7], 'Nikola': [9, 8], 'Iva': [10, 9]}\n6.5"),
        podaci(ocene='{"Nikola": [], "Ana": [8, 8, 9, 10], "Marko": [5, 6], "Petar": [7]}', ispis="{'Nikola': [8], 'Ana': [8, 8, 9, 10], 'Petar': [7], 'Iva': [10, 9]}\n8.75"),
    ],
    (8, 2): [
        podaci(temp='30', trazena='22', ispis='Toplo'),
        podaci(temp='27', trazena='22', ispis='Toplo'),
        podaci(temp='24', trazena='22', ispis='Normalno'),
        podaci(temp='18', trazena='22', ispis='Normalno'),
        podaci(temp='3', trazena='20', ispis='Hladno'),
    ],
    (8, 4): [
        podaci(masa='50', visina_cm='180', ispis='15.4 pothranjenost'),
        podaci(masa='70', visina_cm='175', ispis='22.9 normalna'),
        podaci(masa='120', visina_cm='170', ispis='41.5 gojaznost'),
    ],
    (8, 6): [
        podaci(s='"Beograd je LEP"', ispis='beograd je LEP'),
        podaci(s='"python"', ispis='Python'),
        podaci(s='"X"', ispis='x'),
    ],
    (8, 8): [
        podaci(r='2', mera='"povrsina"', ispis='12.57'),
        podaci(r='5', mera='"obim"', ispis='31.42'),
        podaci(r='3', mera='"zapremina"', ispis='Greska'),
    ],
    (8, 10): [
        podaci(kod='"2112345678901"', ispis='Alfa'),
        podaci(kod='"4006381333931"', ispis='Beta'),
        podaci(kod='"5449000000996"', ispis='Gama'),
        podaci(kod='"5500000000000"', ispis='nepoznata'),
        podaci(kod='"7499000000000"', ispis='Delta'),
        podaci(kod='"7500000000000"', ispis='nepoznata'),
    ],
    (8, 12): [
        podaci(sala='0', karata='2', ispis='Greska: sala'),
        podaci(sala='4', karata='1', ispis='Greska: sala'),
        podaci(sala='-1', karata='2', ispis='Greska: sala'),
        podaci(sala='1', karata='0', ispis='Greska: karte'),
        podaci(sala='3', karata='5', ispis='4000'),
        podaci(cene='[350, 500]', sala='3', karata='2', ispis='Greska: sala'),
    ],
    (9, 2): [
        podaci(pasus='"To be, or not to be."', ispis='{2: 5, 3: 1}'),
        podaci(pasus='"Simple models, clear data, good decisions."', ispis='{4: 2, 5: 1, 6: 2, 9: 1}'),
    ],
    (9, 4): [
        podaci(brojevi='[1, 10, 407, 1634, 8208, 8209]', ispis='[1, 407, 1634, 8208]'),
        podaci(brojevi='[12, 100]', ispis='[]'),
        podaci(brojevi='[371, 54748, 54749]', ispis='[371, 54748]'),
    ],
    (9, 6): [
        podaci(n='6', ispis='8 16'),
        podaci(n='1', ispis='0 1'),
        podaci(n='97', ispis='118 9232'),
    ],
    (9, 8): [
        podaci(dnevnik='"Banana!"', ispis='a 3'),
        podaci(dnevnik='"Oko 100 osoba, OOO."', ispis='o 7'),
    ],
    (9, 10): [
        podaci(oblacnost='[90, 80, 70]', prag='30', ispis='0'),
        podaci(oblacnost='[5, 5, 90, 5, 5, 5]', prag='10', ispis='3'),
        podaci(oblacnost='[10, 20, 30, 40, 5]', prag='40', ispis='3'),
        podaci(oblacnost='[50, 50]', prag='50', ispis='0'),
    ],
    (9, 12): [
        zamena((0.0001, 0.001), ispis='1359'),
    ],
    (10, 2): [
        poziv('[bool(je_prost(n)) for n in (1, 2, 3, 4)]', ispis='[False, True, True, False]'),
        poziv('[bool(je_prost(n)) for n in (91, 97, 121, 169, 199)]', ispis='[False, True, False, False, True]'),
    ],
    (10, 4): [
        poziv('sorted(najblizi_broj([1, 2, 3], 2))', ispis='[2]'),
        poziv('sorted(najblizi_broj([4, 4, 8], 6))', ispis='[4, 8]'),
        poziv('sorted(najblizi_broj([-9, -5, 5], 0))', ispis='[-5, 5]'),
    ],
    (10, 6): [
        poziv('round(dzini(1, 2, 3, 4, 5), 4)', ispis='0.2667'),
        poziv('round(dzini(100, 50), 4)', ispis='0.1667'),
        poziv('round(dzini(7, 1, 1), 4)', ispis='0.4444'),
    ],
    (10, 8): [
        poziv('kusur(1, 10000)', ispis='{5000: 1, 2000: 2, 500: 1, 200: 2, 50: 1, 20: 2, 5: 1, 2: 2}'),
        poziv('kusur(0, 8888)', ispis='{5000: 1, 2000: 1, 1000: 1, 500: 1, 200: 1, 100: 1, 50: 1, 20: 1, 10: 1, 5: 1, 2: 1, 1: 1}'),
        poziv('kusur(99, 100)', ispis='{1: 1}'),
    ],
    (10, 10): [
        poziv('cifre_koraci(0)', ispis='(0, [0])'),
        poziv('cifre_koraci(19)', ispis='(2, [19, 10, 1])'),
        poziv('cifre_koraci(999999)', ispis='(2, [999999, 54, 9])'),
    ],
    (10, 12): [
        poziv('round(pravilo_trapez(lambda x: x ** 3, 0, 2, 4), 4)', ispis='4.25'),
        poziv('round(pravilo_trapez(lambda x: x + 1, 1, 3, 1), 4)', ispis='6.0'),
        poziv('round(pravilo_trapez(lambda x: x ** 2, -1, 2, 50), 4)', ispis='3.0018'),
    ],
    (11, 2): [
        poziv('logaritmuj([])', ispis='[]'),
        poziv('logaritmuj([None, "1", 2])', ispis='[None, None, 0.6931]'),
        poziv('logaritmuj([-1, 0.1, 0])', ispis='[None, -2.3026, None]'),
    ],
    (11, 4): [
        poziv('prosek_ispravnih(["7", "-3", "2"])', ispis='2.0'),
        poziv('prosek_ispravnih(["1.5"])', ispis='ValueError'),
        poziv('prosek_ispravnih([])', ispis='ValueError'),
        poziv('prosek_ispravnih(["a", "4", ""])', ispis='4.0'),
    ],
    (11, 6): [
        poziv('prava_cena(1000)', ispis='(1, 0)'),
        poziv('prava_cena(505)', ispis='(5, 0)'),
        poziv('prava_cena(98)', ispis='(9, 8)'),
        poziv('prava_cena(0)', ispis='(0, 0)'),
        poziv('prava_cena(-1)', ispis='ValueError'),
    ],
    (11, 8): [
        poziv('kartica_validna("4539578763621486")', ispis='True'),
        poziv('kartica_validna("79927398713" + "00")', ispis='True'),
        poziv('kartica_validna("1" * 20)', ispis='ValueError'),
        poziv('kartica_validna("")', ispis='ValueError'),
        poziv('kartica_validna("4222222222222")', ispis='True'),
    ],
    (11, 10): [
        poziv('razdvoji_datum("2024-12-31")', ispis='(2024, 12, 31)'),
        poziv('razdvoji_datum("2022-1-1-1")', ispis='ValueError'),
        poziv('razdvoji_datum("2022-00-10")', ispis='ValueError'),
        poziv('razdvoji_datum("2022-05-32")', ispis='ValueError'),
        poziv('razdvoji_datum("2022-05-00")', ispis='ValueError'),
    ],
    (11, 12): [
        podaci(unosi='["5400", "5401", "abc", "0", "1"]', ispis='1\nGreska: unos\nGreska: unos\nGreska: nula\n5400'),
        podaci(unosi='["60", "-1", "10.5", ""]', ispis='90\nGreska: unos\nGreska: unos\nGreska: unos'),
    ],
    (12, 1): [
        zamena((20, 41), ispis='[ 1. 11. 21. 31. 41.]'),
    ],
    (12, 2): [
        stanje('matrica M, niz a i njihov zbir', '[M.tolist(), a.tolist(), (M + a).tolist()]', ispis='[[[1, 2, 3], [4, 5, 6]], [1, 2, 3], [[2, 4, 6], [5, 7, 9]]]'),
    ],
    (12, 3): [
        poziv('obrnuta_jedinicna(1)', ispis='[[1]]'),
        poziv('obrnuta_jedinicna(3)', ispis='[[0 0 1]\n [0 1 0]\n [1 0 0]]'),
    ],
    (12, 4): [
        poziv('ekstremne([1, 2, 3, 4, 100])', ispis='[100]'),
        poziv('ekstremne([50, 10, 11, 12, 11, 10, -40, 12])', ispis='[-40, 50]'),
        poziv('ekstremne([1, 1, 1, 1])', ispis='[]'),
    ],
    (12, 5): [
        podaci(prodaja='np.array([200, 100, 110, 121, 130, 90, 95, 99, 300, 280, 270, 260])', ispis='171.25 125.5 83.96'),
        podaci(prodaja='np.array([50, 60, 66, 70, 71, 75, 80, 82, 90, 99, 20, 45])', ispis='67.33 70.5 21.46'),
    ],
    (12, 6): [
        podaci(prodaja='np.array([200, 100, 110, 121, 130, 90, 95, 99, 300, 280, 270, 260])', ispis='Sep Jun'),
        podaci(prodaja='np.array([50, 60, 66, 70, 71, 75, 80, 82, 90, 99, 20, 45])', ispis='Okt Nov'),
    ],
    (12, 7): [
        podaci(prodaja='np.array([200, 100, 110, 121, 130, 90, 95, 99, 300, 280, 270, 260])', ispis='Sep 203.03\nFeb -50.0'),
        podaci(prodaja='np.array([50, 60, 66, 70, 71, 75, 80, 82, 90, 99, 20, 45])', ispis='Dec 125.0\nNov -79.8'),
    ],
    (12, 8): [
        podaci(P='np.array([[1, 2, 3, 4, 5], [2, 2, 2, 2, 2], [9, 8, 7, 6, 5], [0, 1, 0, 1, 0]])', ispis='[15 10 35  2]\n[12 13 12 13 12]\n3'),
        podaci(P='np.array([[90, 91, 92, 93, 94], [80, 81, 82, 83, 84], [70, 71, 72, 73, 74], [60, 61, 62, 63, 64]])', ispis='[460 410 360 310]\n[300 304 308 312 316]\n1'),
    ],
    (12, 9): [
        podaci(x='np.array([-999, 10.5, 11.5])', ispis='1\n[11.  10.5 11.5]'),
        podaci(x='np.array([20.0, 21.0, 22.0, -999, -999, -999])', ispis='3\n[20. 21. 22. 21. 21. 21.]'),
    ],
    (12, 10): [
        zamena((4, 9), ispis='3.0 1.5'),
    ],
    (12, 11): [
        podaci(O='np.array([[6, 10, 7], [8, 10, 9], [10, 10, 8]])', ispis='[[-2.  0. -1.]\n [ 0.  0.  1.]\n [ 2.  0.  0.]]'),
        podaci(O='np.array([[5, 9, 6], [7, 5, 6], [9, 10, 9]])', ispis='[[-2.  1. -1.]\n [ 0. -3. -1.]\n [ 2.  2.  2.]]'),
    ],
    (12, 12): [
        zamena((100, 110), ispis='36.0 38.0'),
    ],
    (13, 1): [
        stanje('x od, x do i najveće y na krivoj', '[round(float(v), 1) for v in (min(plt.gca().lines[0].get_xdata()), max(plt.gca().lines[0].get_xdata()), max(plt.gca().lines[0].get_ydata()))]', ispis='[-4.0, 4.0, 1.0]'),
    ],
    (13, 2): [
        stanje('tačke nacrtane linije', '[[float(a), float(b)] for a, b in zip(plt.gca().lines[0].get_xdata(), plt.gca().lines[0].get_ydata())]', ispis='[[2019.0, 2.6], [2020.0, 2.2], [2021.0, 3.0], [2022.0, 4.0]]'),
    ],
    (13, 3): [
        stanje('krajnje vrednosti obe krive', '[round(float(k.get_ydata()[-1]), 2) for k in plt.gca().lines]', ispis='[1.41, -1.41]'),
    ],
    (13, 4): [
        stanje('poslednja tačka krive i broj obojenih površina', '[float(plt.gca().lines[0].get_ydata()[-1]), len(plt.gca().collections)]', ispis='[9.0, 1]'),
    ],
    (13, 5): [
        stanje('visine stubića', '[float(p.get_height()) for p in plt.gca().patches]', ispis='[135.0, 145.0, 320.0, 180.0, 160.0, 135.0, 210.0, 175.0, 160.0, 120.0, 115.0, 120.0]'),
    ],
    (13, 6): [
        stanje('visine stubića', '[float(p.get_height()) for p in plt.gca().patches]', ispis='[135.0, 145.0, 320.0, 180.0, 160.0, 135.0, 210.0, 175.0, 160.0, 120.0, 115.0, 120.0]'),
        podaci(prodaja='[100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 300]', ispis='162.5 --'),
    ],
    (13, 7): [
        stanje('boja stubića za Mar i Apr (RGB)', '[[round(float(c), 1) for c in p.get_facecolor()[:3]] for p in plt.gca().patches[2:4]]', ispis='[[0.0, 0.0, 0.5], [0.8, 0.8, 0.8]]'),
        podaci(prodaja='[100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 300]', ispis="['lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'navy']"),
    ],
    (13, 8): [
        stanje('broj i zbir visina nacrtanih stubića', '[len(plt.gca().patches), int(sum(p.get_height() for p in plt.gca().patches))]', ispis='[20, 1000]'),
    ],
    (13, 9): [
        stanje('da li svaki grafikon ima histogram', '[len(o.patches) > 0 for o in plt.gcf().axes]', ispis='[True, True, True]'),
    ],
    (13, 10): [
        stanje('prve tri nacrtane tačke', 'plt.gca().collections[0].get_offsets()[:3].tolist()', ispis='[[1.0, 135.0], [2.0, 145.0], [3.0, 320.0]]'),
    ],
    (13, 11): [
        stanje('marker i prva vrednost svake serije', '[[k.get_marker(), float(k.get_ydata()[0])] for k in plt.gca().lines]', ispis="[['o', 1.2], ['o', 1.9]]"),
    ],
    (13, 12): [
        stanje('visina prvog stubića iz oba niza', '[round(float(p.get_height()), 1) for p in plt.gca().patches][::11]', ispis='[3.0, 2.8]'),
    ],
    (14, 1): [
        podaci(podaci='{"grad": ["Rim"], "temp": [30]}', ispis="(1, 2)\n['grad', 'temp']"),
        podaci(podaci='{"ime": ["A", "B"], "ocena": [9, 10], "sprat": [1, 2]}', ispis="(2, 3)\n['ime', 'ocena', 'sprat']"),
    ],
    (14, 2): [
        podaci(df='pd.DataFrame({"Temperatura": [3, 8, 11, 20, 5], "Vlaznost": [90, 51, 50, 62, 33], "Vreme": ["Kisno", "Kisno", "Kisno", "Suncano", "Oblacno"]}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])', ispis='20\n33'),
        podaci(df='pd.DataFrame({"Temperatura": [25, 18, 22, -4, 30], "Vlaznost": [30, 45, 85, 60, 77], "Vreme": ["Oblacno", "Suncano", "Oblacno", "Kisno", "Kisno"]}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])', ispis='-4\n77'),
    ],
    (14, 3): [
        podaci(df='pd.DataFrame({"Temperatura": [3, 8, 11, 20, 5], "Vlaznost": [90, 51, 50, 62, 33], "Vreme": ["Kisno", "Kisno", "Kisno", "Suncano", "Oblacno"]}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])', ispis="['Pon', 'Uto']"),
        podaci(df='pd.DataFrame({"Temperatura": [25, 18, 22, -4, 30], "Vlaznost": [30, 45, 85, 60, 77], "Vreme": ["Oblacno", "Suncano", "Oblacno", "Kisno", "Kisno"]}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])', ispis="['Cet', 'Pet']"),
    ],
    (14, 4): [
        podaci(df='pd.DataFrame({"Temperatura": [3, 8, 11, 20, 5], "Vlaznost": [90, 51, 50, 62, 33], "Vreme": ["Kisno", "Kisno", "Kisno", "Suncano", "Oblacno"]}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])', ispis="['Sre', 'Uto', 'Pon', 'Pet', 'Cet']"),
        podaci(df='pd.DataFrame({"Temperatura": [25, 18, 22, -4, 30], "Vlaznost": [30, 45, 85, 60, 77], "Vreme": ["Oblacno", "Suncano", "Oblacno", "Kisno", "Kisno"]}, index=["Pon", "Uto", "Sre", "Cet", "Pet"])', ispis="['Pet', 'Cet', 'Pon', 'Sre', 'Uto']"),
    ],
    (14, 5): [
        podaci(defekti='pd.DataFrame({"smena": ["A", "B", "A", "B", "A", "B"], "masina": [2, 1, 4, 3, 2, 1], "dan": ["Uto", "Uto", "Cet", "Cet", "Pon", "Pon"], "tip": [3, 1, 2, 3, 1, 1], "broj": [8, 1, 2, 5, 3, 1]})', ispis='{1: 2, 2: 11, 3: 5, 4: 2}'),
        podaci(defekti='pd.DataFrame({"smena": ["B", "A", "A", "B", "A"], "masina": [1, 2, 3, 4, 4], "dan": ["Pet", "Pon", "Pet", "Sre", "Pet"], "tip": [2, 1, 3, 2, 1], "broj": [10, 4, 12, 9, 5]})', ispis='{1: 10, 2: 4, 3: 12, 4: 14}'),
    ],
    (14, 6): [
        podaci(defekti='pd.DataFrame({"smena": ["A", "B", "A", "B", "A", "B"], "masina": [2, 1, 4, 3, 2, 1], "dan": ["Uto", "Uto", "Cet", "Cet", "Pon", "Pon"], "tip": [3, 1, 2, 3, 1, 1], "broj": [8, 1, 2, 5, 3, 1]})', ispis='[25.0, 10.0, 65.0]'),
        podaci(defekti='pd.DataFrame({"smena": ["B", "A", "A", "B", "A"], "masina": [1, 2, 3, 4, 4], "dan": ["Pet", "Pon", "Pet", "Sre", "Pet"], "tip": [2, 1, 3, 2, 1], "broj": [10, 4, 12, 9, 5]})', ispis='[22.5, 47.5, 30.0]'),
    ],
    (14, 7): [
        podaci(defekti='pd.DataFrame({"smena": ["A", "B", "A", "B", "A", "B"], "masina": [2, 1, 4, 3, 2, 1], "dan": ["Uto", "Uto", "Cet", "Cet", "Pon", "Pon"], "tip": [3, 1, 2, 3, 1, 1], "broj": [8, 1, 2, 5, 3, 1]})', ispis='Uto 9 45.0'),
        podaci(defekti='pd.DataFrame({"smena": ["B", "A", "A", "B", "A"], "masina": [1, 2, 3, 4, 4], "dan": ["Pet", "Pon", "Pet", "Sre", "Pet"], "tip": [2, 1, 3, 2, 1], "broj": [10, 4, 12, 9, 5]})', ispis='Pet 27 67.5'),
    ],
    (14, 8): [
        podaci(defekti='pd.DataFrame({"smena": ["A", "B", "A", "B", "A", "B"], "masina": [2, 1, 4, 3, 2, 1], "dan": ["Uto", "Uto", "Cet", "Cet", "Pon", "Pon"], "tip": [3, 1, 2, 3, 1, 1], "broj": [8, 1, 2, 5, 3, 1]})', ispis="['Cet', 'Pon', 'Uto']\n[[0, 0, 5, 2], [1, 3, 0, 0], [1, 8, 0, 0]]"),
        podaci(defekti='pd.DataFrame({"smena": ["B", "A", "A", "B", "A"], "masina": [1, 2, 3, 4, 4], "dan": ["Pet", "Pon", "Pet", "Sre", "Pet"], "tip": [2, 1, 3, 2, 1], "broj": [10, 4, 12, 9, 5]})', ispis="['Pet', 'Pon', 'Sre']\n[[10, 0, 12, 5], [0, 4, 0, 0], [0, 0, 0, 9]]"),
    ],
    (14, 9): [
        podaci(df='pd.DataFrame({"Pol": ["Z", "M", "Z", "M", "Z"], "Prihod": [25, 26, 75, 100, 50], "Posete": [9, 2, 4, 8, 5]})', ispis="['M', 'Z']\n[[2.0, 5.0, 8.0], [4.0, 6.0, 9.0]]"),
        podaci(df='pd.DataFrame({"Pol": ["M", "M", "Z", "Z", "Z", "M"], "Prihod": [10, 15, 90, 95, 99, 51], "Posete": [1, 1, 7, 3, 2, 4]})', ispis="['M', 'Z']\n[[1.0, 2.0, 4.0], [2.0, 4.0, 7.0]]"),
    ],
    (14, 10): [
        podaci(df='pd.DataFrame({"Pol": ["Z", "M", "Z", "M", "Z"], "Prihod": [25, 26, 75, 100, 50], "Posete": [9, 2, 4, 8, 5]})', ispis='[1, 2, 1, 1]'),
        podaci(df='pd.DataFrame({"Pol": ["M", "M", "Z", "Z", "Z", "M"], "Prihod": [10, 15, 90, 95, 99, 51], "Posete": [1, 1, 7, 3, 2, 4]})', ispis='[2, 0, 1, 3]'),
    ],
    (14, 11): [
        podaci(df='pd.DataFrame({"cena": [5.0, 6.0, 7.0], "napojnica": [None, 1.0, 2.0]})', ispis='1\n[1.5, 1.0, 2.0]'),
        podaci(df='pd.DataFrame({"cena": [5.0, 6.0, 7.0, 8.0], "napojnica": [None, None, None, 6.0]})', ispis='3\n[6.0, 6.0, 6.0, 6.0]'),
    ],
    (14, 12): [
        podaci(voznje='pd.DataFrame({"placanje": ["kes", "kartica", "kes"], "cena": [10.0, 20.0, 40.0], "napojnica": [1.0, 5.0, 2.0]})', ispis="{'kartica': 25.0, 'kes': 7.5}"),
        podaci(voznje='pd.DataFrame({"placanje": ["kartica", "kartica", "cek"], "cena": [50.0, 10.0, 8.0], "napojnica": [5.0, 4.0, 2.0]})', ispis="{'cek': 25.0, 'kartica': 25.0}"),
    ],
    (15, 1): [
        podaci(kocke='np.random.RandomState(5).randint(1, 7, size=(10000, 2))', ispis='0.165'),
        podaci(kocke='np.random.RandomState(77).randint(1, 7, size=(10000, 2))', ispis='0.165'),
    ],
    (15, 2): [
        podaci(kocke='np.random.RandomState(5).randint(1, 7, size=(100000, 3))', ispis='-0.085'),
        podaci(kocke='np.random.RandomState(77).randint(1, 7, size=(100000, 3))', ispis='-0.079'),
    ],
    (15, 3): [
        stanje('jedna_partija() 8 puta, posle np.random.seed(5)', '(np.random.seed(5), [jedna_partija() for _ in range(8)])[1]', ispis='[15, 7, 7, 3, 19, 15, 13, 5]'),
    ],
    (15, 4): [
        podaci(km='np.random.RandomState(5).normal(32000, 6000, 100000)', ispis='15.232 0.122'),
    ],
    (15, 5): [
        podaci(p='np.random.RandomState(5).choice([-3, 0, 2, 4], size=(50000, 4))', ispis='41.99 5.15'),
    ],
    (15, 6): [
        podaci(D='np.random.RandomState(5).choice([15, 20], size=20000)', ispis='20'),
        podaci(D='np.random.RandomState(5).choice([30, 35], size=20000, p=[0.1, 0.9])', ispis='35'),
    ],
    (15, 7): [
        podaci(auto='np.random.RandomState(5).choice([0, 1, 2], size=100000, p=[0.6, 0.3, 0.1])', izbor='np.random.RandomState(6).choice([0, 1, 2], size=100000, p=[0.8, 0.1, 0.1])', ispis='0.52 0.48'),
    ],
    (15, 8): [
        podaci(B='np.random.RandomState(5).uniform(80, 105, 50000)', C='np.random.RandomState(6).uniform(70, 110, 50000)', ispis='10.68 0.6'),
    ],
    (15, 9): [
        poziv('najduzi_niz([0, 0])', ispis='0'),
        poziv('najduzi_niz([1, 1, 1, 1])', ispis='4'),
        poziv('najduzi_niz([1, 1, 0, 1, 1, 1])', ispis='3'),
    ],
    (15, 10): [
        stanje('koliko() 12 puta, posle np.random.seed(5)', '(np.random.seed(5), [koliko() for _ in range(12)])[1]', ispis='[2, 2, 2, 2, 4, 3, 4, 2, 4, 3, 2, 4]'),
    ],
    (15, 11): [
        stanje('do_dve_sestice() 6 puta, posle np.random.seed(5)', '(np.random.seed(5), [do_dve_sestice() for _ in range(6)])[1]', ispis='[215, 140, 4, 14, 17, 5]'),
    ],
    (15, 12): [
        stanje('igra() 6 puta, posle np.random.seed(5)', '(np.random.seed(5), [igra() for _ in range(6)])[1]', ispis='[0, 0, 100, 0, 0, 0]'),
    ],
    (16, 1): [
        zamena((60, 50), ispis='10.0 30.0'),
    ],
    (16, 2): [
        zamena((18, 15), ispis='330.0'),
    ],
    (16, 3): [
        zamena((15, 20), ispis='3.0'),
    ],
    (16, 4): [
        zamena((40, 30), ispis='60.0 30.0 10.0'),
    ],
    (16, 5): [
        zamena((250, 230), ispis='48189.2'),
    ],
    (16, 6): [
        podaci(b='[230, 170, 1500, 250]', ispis='170.8 300.0 176.2 73.8'),
        podaci(b='[220, 160, 1500, 230]', ispis='154.2 300.0 161.3 68.8'),
    ],
    (16, 7): [
        podaci(c='[-200, -60, 18, 12]', ispis='67.6'),
        podaci(c='[-240, -60, 20, 10]', ispis='83.8'),
    ],
    (16, 8): [
        podaci(c='[-220, -60, 18, 12]', b='[220, 160, 1300, 250]', ispis="['krojenje', 'sivenje', 'prekovremeni']"),
        podaci(c='[-220, -60, 18, 12]', b='[800, 160, 1500, 250]', ispis="['sivenje', 'koza']"),
    ],
    (16, 9): [
        podaci(b='[220, 160, 1500, 231]', ispis='48206.2'),
        podaci(c='[-210, -50, 18, 12]', b='[230, 170, 1500, 251]', ispis='46846.2'),
    ],
    (16, 10): [
        podaci(T='[[2, 7, 4], [3, 6, 1]]', ispis='530.0'),
        podaci(T='[[8, 2, 5], [1, 9, 7]]', ispis='410.0'),
    ],
    (16, 11): [
        podaci(dobit='[20, 5, 6, 7]', cena='[9, 3, 3, 4]', ispis="['A']"),
        podaci(dobit='[4, 9, 3, 8]', cena='[2, 6, 3, 4]', ispis="['B', 'D']"),
    ],
    (16, 12): [
        zamena((0.09, 0.16), ispis='0.8 0.2'),
    ],
}
