window.HOTEL_DATA = {
 "lessons": [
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
  "Optimizacija (LP)"
 ],
 "quiz": {
  "1": [
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "print(38 // 7 * (3 ** 2))",
    "options": [
     "45",
     "0",
     "45.0",
     "48"
    ],
    "answer": [
     0
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "a = '4'\nb = 2.0\nprint(3 * a + b)",
    "options": [
     "446.0",
     "14.0",
     "4442.0",
     "Error"
    ],
    "answer": [
     3
    ]
   },
   {
    "question": "Unesi šta se dobija pokretanjem sledećeg koda.",
    "code": "x = 17; y = 6\ny = x % y\nx = -x // 3\ny -= x\nprint(x, y)",
    "options": null,
    "answer": "-6 11"
   },
   {
    "question": "Koji zapisi daju broj 3500.0? Dva odgovora su tačna.",
    "code": "",
    "options": [
     "3.5e3",
     "35*10^2",
     "35E2",
     "3.5E10**3"
    ],
    "answer": [
     0,
     2
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "x = -19 // 5\nz = 19 // 5\nprint(x + z, -19 % 5)",
    "options": [
     "0 1",
     "-1 4",
     "-1 1",
     "0 4"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Unesi šta se dobija pokretanjem sledećeg koda.",
    "code": "x = 7\ny = x\nx += 3\nz = y\ny = x * 2\nprint(x, y, z)",
    "options": null,
    "answer": "10 20 7"
   }
  ],
  "2": [
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "s = \"Ekonomski_Fakultet\"\nprint(s[::-3].endswith(\"E\"))",
    "options": [
     "tuaimo",
     "False",
     "True",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta se dobija pokretanjem sledećeg koda?",
    "code": "s = \"Beograd!\"\nprint(s[-20:20])",
    "options": [
     "Beograd!",
     "!dargoeB",
     "Error",
     "Ništa od navedenog"
    ],
    "answer": [
     0
    ]
   },
   {
    "question": "Unesi šta će biti izlaz sledećeg koda.",
    "code": "s = \"optimizacija\"\nprint(s[-1:-5] + s[-4:])",
    "options": null,
    "answer": "cija"
   },
   {
    "question": "Šta se dobija pokretanjem sledećeg koda?",
    "code": "v = 12\nprint(r\"Cena: \\t {v}\")",
    "options": [
     "Cena: \\t 12",
     "Cena: \\t {v}",
     "Cena:      12",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "s = \"Statistika\"\ns = s[0] + s[1:4] * 2\nprint(s, len(s))",
    "options": [
     "StatStat 8",
     "Stattat 7",
     "Stattat 10",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "print(len('a\\tb\\\\n'), len(r'a\\tb\\\\n'))",
    "options": [
     "7 7",
     "6 8",
     "5 5",
     "5 7"
    ],
    "answer": [
     3
    ]
   }
  ],
  "3": [
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "print(bool(\"False\"), bool(0.0), \"3\" * 2 == \"33\")",
    "options": [
     "True False False",
     "True False True",
     "False False True",
     "False True False"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "x = (5 < 3)\ny = 12 * x\nprint(y, type(y))",
    "options": [
     "False <class 'bool'>",
     "0 <class 'int'>",
     "0 <class 'bool'>",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Korisnik je na input() uneo 7. Šta će biti izlaz?",
    "code": "x = '7'   # isto kao x = input() kad korisnik unese 7\nprint(x * 3, int(x) * 3)",
    "options": [
     "21 21",
     "777 777",
     "777 21",
     "Error"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "print(int(float(\"4.7\")), float(\"4\"))",
    "options": [
     "4 4.0",
     "5 4.0",
     "4 4",
     "Error"
    ],
    "answer": [
     0
    ]
   },
   {
    "question": "Koji izrazi vraćaju True? Dva odgovora su tačna.",
    "code": "",
    "options": [
     "10 < 5 or not 1",
     "bool(0) or bool('')",
     "not (3 > 5) and 2 == 2.0",
     "bool('0')"
    ],
    "answer": [
     2,
     3
    ]
   },
   {
    "question": "Unesi šta se dobija pokretanjem sledećeg koda.",
    "code": "a = True\nb = False\nprint(a + a + b, not a or not b, a and 5)",
    "options": null,
    "answer": "2 True 5"
   }
  ],
  "4": [
   {
    "question": "Šta se dobija pokretanjem sledećeg koda?",
    "code": "a = [30, 5, 9]\nb = [28, 40, 50, 60]\nprint(a >= b)",
    "options": [
     "False",
     "None",
     "True",
     "Error"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "x = [1, 2]\ny = x.append(3)\nprint(x == y, y)",
    "options": [
     "True [1, 2, 3]",
     "False [1, 2, 3]",
     "False None",
     "Error"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "l = [[\"a\", \"b\"], [4, 5, 6], \"7\", 8]\nprint(l[1:3][1], l[-1:-3])",
    "options": [
     "7 []",
     "7 [8, '7']",
     "5 [8, '7']",
     "[4, 5, 6] []",
     "Error"
    ],
    "answer": [
     0
    ]
   },
   {
    "question": "Unesi šta će biti izlaz sledećeg koda.",
    "code": "a = [3, 1]\na.append([7, 8])\na.extend([7, 8])\na.pop()\nprint(len(a), 8 in a)",
    "options": null,
    "answer": "4 False"
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "lst = [5, 6, 7]\nlst.insert(-1, 9)\nlst.pop(0)\nprint(lst)",
    "options": [
     "[9, 6, 7]",
     "[6, 9, 7]",
     "[5, 6, 9]",
     "[6, 7, 9]",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Željeni izlaz je [2, 4, 6, 8]. Kako može da izgleda nepoznata linija koda? Dva odgovora su tačna.",
    "code": "a = [2, 4]\n# nepoznata linija koda\nprint(a)",
    "options": [
     "a = a.extend([6, 8])",
     "a += [6, 8]",
     "a.append([6, 8])",
     "a = a + [6] + [8]"
    ],
    "answer": [
     1,
     3
    ]
   }
  ],
  "5": [
   {
    "question": "Šta se dobija pokretanjem sledećeg koda?",
    "code": "t = \"Monte Karlo\"\nd = t[:5] + t[5:]\nm = \" \".join(t.split())\nprint(d == t, m is t, len(t.split(\"o\")))",
    "options": [
     "True False 2",
     "True False 3",
     "True True 3",
     "False False 3"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta se dobija pokretanjem sledećeg koda?",
    "code": "s = \"7;8 9;10\"\nprint(len(s), len(s.split(\";\")))",
    "options": [
     "4 3",
     "8 3",
     "8 4",
     "6 3",
     "Ništa od navedenog"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Isprati sledeće linije koda. Šta će biti izlaz?",
    "code": "r = \"ana voli banane\"\nprint(r.find(\"an\", r.find(\"an\") + 1))",
    "options": [
     "2",
     "-1",
     "10",
     "9",
     "0"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "m = [[0] * 3] * 2\nm[1][2] = 5\nprint(m)",
    "options": [
     "[[0, 5, 0], [0, 5, 0]]",
     "[[0, 0, 5], [0, 0, 5]]",
     "[[0, 0, 0], [0, 0, 5]]",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "import copy\nx = [[1], [2, 99]]\ny = copy.copy(x)\nz = copy.deepcopy(x)\nx[0][0] = 7\nx.append(3)\nprint(y, z)",
    "options": [
     "[[7], [2, 99]] [[7], [2, 99]]",
     "[[1], [2, 99]] [[1], [2, 99]]",
     "[[7], [2, 99]] [[1], [2, 99]]",
     "[[7], [2, 99], 3] [[1], [2, 99]]"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Unesi šta se dobija pokretanjem sledećeg koda.",
    "code": "s = \"  Poslovno-odlucivanje  \"\nprint(s.strip().split(\"-\")[1][:3].upper())",
    "options": null,
    "answer": "ODL"
   }
  ],
  "6": [
   {
    "question": "Šta se dobija pokretanjem sledećeg koda?",
    "code": "import math as m\nprint(math.floor(-2.5))",
    "options": [
     "-3",
     "-2.5",
     "-2",
     "Error"
    ],
    "answer": [
     3
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "import math\nprint(math.sqrt(49) == 7, math.floor(-3.2), math.ceil(3.2))",
    "options": [
     "True -4 4",
     "True -3 4",
     "False -4 4",
     "True -4 3"
    ],
    "answer": [
     0
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "from math import sqrt as koren\nprint(koren(81), round(2.5), round(3.5))",
    "options": [
     "9.0 2 4",
     "9.0 3 4",
     "9 2 4",
     "9 3 4",
     "Error"
    ],
    "answer": [
     0
    ]
   },
   {
    "question": "Unesi šta će biti izlaz sledećeg koda.",
    "code": "import math\nprint(math.gcd(24, 36), math.comb(5, 2), math.factorial(4) // math.factorial(2))",
    "options": null,
    "answer": "12 10 12"
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "from decimal import Decimal\nprint(0.1 + 0.2 == 0.3, Decimal(\"0.1\") + Decimal(\"0.2\") == Decimal(\"0.3\"))",
    "options": [
     "False False",
     "True False",
     "False True",
     "True True"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Šta vraća random.sample(range(1, 40), 7)?",
    "code": "",
    "options": [
     "Jedan broj između 7 i 39",
     "Listu od 7 brojeva od 1 do 40 koji mogu da se ponove",
     "Listu od 7 brojeva od 1 do 39 koji mogu da se ponove",
     "Listu od 7 različitih brojeva od 1 do 39"
    ],
    "answer": [
     3
    ]
   }
  ],
  "7": [
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "a = (\"tekst\")\nb = (\"tekst\",)\nprint(type(a).__name__, len(b))",
    "options": [
     "str 5",
     "tuple 1",
     "str 1",
     "tuple 5",
     "Error"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Šta se dobija pokretanjem sledećeg koda?",
    "code": "d = {1: False, 2: True}\nprint(True in d, True in d.values(), len(d))",
    "options": [
     "True True 4",
     "True True 2",
     "False True 2",
     "False False 2"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Unesi šta se dobija pokretanjem sledećeg koda.",
    "code": "print((1, 2) * 2 + (3,))",
    "options": null,
    "answer": "(1, 2, 1, 2, 3)"
   },
   {
    "question": "Kojom linijom koda pristupamo vrednosti 20 iz liste data?",
    "code": "data = [10, {'a': 5, 'b': {'m': 7, 'n': [10, 20, 30]}}, 'xyz']",
    "options": [
     "data[1]['n']['b'][1]",
     "data['b']['n'][1]",
     "data[1]['b']['n'][1]",
     "data[2]['b']['n'][2]"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Koje linije dodaju par 'Nis': 18 u rečnik d? Dva odgovora su tačna.",
    "code": "d = {'Beograd': 21}\n# nepoznata linija koda\nprint(d)",
    "options": [
     "d.append({'Nis': 18})",
     "d.add('Nis', 18)",
     "d['Nis'] = 18",
     "d.update({'Nis': 18})"
    ],
    "answer": [
     2,
     3
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "s1 = {1, 2, 3, 3}\ns2 = {3, 4}\nprint(len(s1), s1 - s2, s1 & s2, s2.issubset(s1))",
    "options": [
     "3 {1, 2} {3} False",
     "3 {1, 2} {3} True",
     "4 {1, 2} {3} False",
     "3 {4} {3} False",
     "Error"
    ],
    "answer": [
     0
    ]
   }
  ],
  "8": [
   {
    "question": "Koja će vrednost biti ispisana?",
    "code": "x = 7\nif x > 2:\n    y = 1\nelif x > 5:\n    y = 2\nelse:\n    y = 3\nprint(y)",
    "options": [
     "1",
     "2",
     "3",
     "Error"
    ],
    "answer": [
     0
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "x = 4\ny = -1\nif x > 2:\n    if y > 0:\n        z = x + y\n    else:\n        z = x * y\nelse:\n    z = 0\nprint(z)",
    "options": [
     "0",
     "-4",
     "3",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "x = 10\nif x % 2 == 0:\n    print(\"A\", end=\" \")\nif x % 5 == 0:\n    print(\"B\", end=\" \")\nelif x > 5:\n    print(\"C\", end=\" \")\nelse:\n    print(\"D\", end=\" \")",
    "options": [
     "A C",
     "A B",
     "A",
     "A B C"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "s = \"\"\nif s:\n    print(\"pun\")\nelif s == \" \":\n    print(\"razmak\")\nelse:\n    print(\"prazan\")",
    "options": [
     "razmak",
     "prazan",
     "pun",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta se dobija pokretanjem sledećeg koda?",
    "code": "a = 5\nif a = 5:\n    print('jednako')\nelse:\n    print('razlicito')",
    "options": [
     "True",
     "razlicito",
     "jednako",
     "Error"
    ],
    "answer": [
     3
    ]
   },
   {
    "question": "Unesi šta će biti izlaz sledećeg koda.",
    "code": "n = -3\nr = \"a\" if n > 0 else \"b\" if n > -3 else \"c\"\nprint(r, 1 < 3 < 2 or n)",
    "options": null,
    "answer": "c -3"
   }
  ],
  "9": [
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "for i in range(1, 6):\n    if i % 4 == 0:\n        break\n    print(i, end=\" \")\nelse:\n    print(\"kraj\")",
    "options": [
     "1 2 3 4",
     "1 2 3 kraj",
     "1 2 3",
     "1 2 3 5 kraj"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "d = {3: 1, 5: 3, 1: 5}\nx = d[3]\nfor i in range(len(d)):\n    x = d[x]\nprint(x)",
    "options": [
     "3",
     "1",
     "[1, 3, 5]",
     "5",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "s = 0\nfor i in range(2, 11, 4):\n    s += i\nprint(i, s)",
    "options": [
     "10 18",
     "11 18",
     "14 18",
     "6 8"
    ],
    "answer": [
     0
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "cifre = [7, 7, 7]\nfor c in cifre:\n    if c == 7:\n        cifre.remove(c)\nprint(cifre)",
    "options": [
     "[7, 7]",
     "[7]",
     "[]",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Unesi šta će biti izlaz sledećeg koda.",
    "code": "n = 20\nk = 0\nwhile n > 1:\n    n //= 3\n    k += 1\nprint(n, k)",
    "options": null,
    "answer": "0 3"
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "a = [\"x\", \"y\", \"z\"]\nfor i, (p, q) in enumerate(zip(a, [1, 2])):\n    print(i, p + str(q), end=\" \")",
    "options": [
     "1 x1 2 y2",
     "0 x1 1 y2 2 z",
     "0 x1 1 y2",
     "Error"
    ],
    "answer": [
     2
    ]
   }
  ],
  "10": [
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "def f(n):\n    if n > 10:\n        return \"veci\"\n\nprint(f(20), f(3))",
    "options": [
     "veci Error",
     "veci None",
     "veci",
     "veci False"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Unesi šta će biti izlaz sledećeg koda.",
    "code": "def g(a):\n    if a < 4:\n        return 1\n    else:\n        return a + g(a - 3)\n\nprint(g(10))",
    "options": null,
    "answer": "22"
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "x = 5\ndef f(y):\n    global x\n    x = x + y\n    return x\n\nprint(f(2), x)",
    "options": [
     "7 5",
     "7 7",
     "5 5",
     "Error"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "def f(a, b=3):\n    print(a * b)\n\nr = f(2)\nprint(r)",
    "options": [
     "6",
     "6\n6",
     "None",
     "6\nNone",
     "Error"
    ],
    "answer": [
     3
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "def dodaj(x, lista=[]):\n    lista.append(x)\n    return lista\n\nprint(dodaj(1), dodaj(2))",
    "options": [
     "[1] [2]",
     "[1] [1, 2]",
     "[1, 2] [1, 2]",
     "Error"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "def f(*args, **kwargs):\n    return len(args), list(kwargs)\n\nprint(f(1, [2, 3], a=4))",
    "options": [
     "(2, ['a'])",
     "(3, {'a': 4})",
     "(3, ['a'])",
     "(2, [4])",
     "Error"
    ],
    "answer": [
     0
    ]
   }
  ],
  "11": [
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "try:\n    x = int(\"12a\")\nexcept TypeError:\n    print(\"tip\")\nexcept ValueError:\n    print(\"vrednost\")\nfinally:\n    print(\"kraj\")",
    "options": [
     "tip\nkraj",
     "vrednost",
     "vrednost\nkraj",
     "kraj",
     "Error"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "try:\n    print(10 / 5)\nexcept ZeroDivisionError:\n    print(\"A\")\nelse:\n    print(\"B\")\nfinally:\n    print(\"C\")",
    "options": [
     "2.0\nB",
     "2.0",
     "2.0\nC",
     "A\nC",
     "2.0\nB\nC"
    ],
    "answer": [
     4
    ]
   },
   {
    "question": "Šta će biti izlaz prilikom pokretanja sledećeg koda?",
    "code": "def f():\n    try:\n        return 1\n    finally:\n        print(\"x\", end=\" \")\n\nprint(f())",
    "options": [
     "x None",
     "x 1",
     "1",
     "1 x"
    ],
    "answer": [
     1
    ]
   },
   {
    "question": "Koji izuzetak nastaje pokretanjem sledećeg koda?",
    "code": "d = {\"a\": 1}\nprint(d[\"b\"])",
    "options": [
     "IndexError",
     "ValueError",
     "KeyError",
     "NameError"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Šta se dobija pokretanjem sledećeg koda?",
    "code": "a = [2]\ntry:\n    if a <= 4:\n        print(\"manji\")\nexcept ValueError:\n    print(\"nije broj\")",
    "options": [
     "manji",
     "nije broj",
     "Error",
     "Nema izlaza"
    ],
    "answer": [
     2
    ]
   },
   {
    "question": "Unesi šta će biti izlaz sledećeg koda.",
    "code": "s = 0\nfor x in [\"4\", \"b\", \"6\", None]:\n    try:\n        s += int(x)\n    except ValueError:\n        s += 1\n    except TypeError:\n        s += 10\nprint(s)",
    "options": null,
    "answer": "21"
   }
  ]
 },
 "code": {
  "1": [
   {
    "text": "Izračunaj vrednost izraza 2.5^4 - 3 / (1 + 1 / (5 - 2/3)) i ispiši je zaokruženu na 4 decimale.",
    "expected": "36.625",
    "starter": ""
   },
   {
    "text": "Mala Fermaova teorema: ako je p prost i ne deli a, ostatak pri deljenju a^(p-1) sa p je 1.\nIspiši u jednom redu taj ostatak i da li je jednak 1.",
    "expected": "1 True",
    "starter": "a = 2\np = 7\n"
   },
   {
    "text": "Za jednocifren broj n izračunaj n + nn + nnn (za n = 4 to je 4 + 44 + 444). Koristi samo računske operacije, bez stringova, i ispiši rezultat.",
    "expected": "492",
    "starter": "n = 4\n"
   },
   {
    "text": "Trajanje snimka je t sekundi. Pomoću // i % ispiši u jednom redu koliko je to celih sati, minuta i sekundi.",
    "expected": "2 44 35",
    "starter": "t = 9875\n"
   },
   {
    "text": "Dat je trocifren broj n. Pomoću // i % ispiši u jednom redu zbir njegovih cifara i broj napisan obrnutim redosledom cifara.",
    "expected": "16 385",
    "starter": "n = 583\n"
   },
   {
    "text": "Kandidat ima proseke 8.7, 9.1 i 9.2, a uslov je da ukupan prosek bude najmanje 9.\nU prvom redu ispiši da li je (8.7 + 9.1 + 9.2) / 3 >= 9. U drugom redu proveri isto, ali sa celim brojevima: ocene u desetinama (87, 91, 92) uporedi sa 3 * 90.\nUporedi rezultate: zašto se razlikuju?",
    "expected": "False\nTrue",
    "starter": ""
   }
  ],
  "2": [
   {
    "text": "Isecanjem izdvoji obe reči iz stringa s i ispiši ih, svaku u svom redu. Zatim u trećem redu ispiši naziv sa crticom umesto razmaka.",
    "expected": "Operaciona\nistraživanja\nOperaciona-istraživanja",
    "starter": "s = \"Operaciona istraživanja\"\n"
   },
   {
    "text": "U jednom redu ispiši peti, šesti i sedmi karakter stringa s kao jedan string, pa ista tri karaktera obrnutim redosledom.",
    "expected": "aci ica",
    "starter": "s = \"Operaciona istraživanja\"\n"
   },
   {
    "text": "Jednim pozivom funkcije print ispiši tačno ovu rečenicu:\nPeter's sister's name's \"Anna\"",
    "expected": "Peter's sister's name's \"Anna\"",
    "starter": ""
   },
   {
    "text": "U jednoj liniji koda, jednim pozivom funkcije print, dobij ovaj ispis u tri reda:\n\"I'm\"\n\"\"learning\"\"\n\"\"\"Python\"\"\"",
    "expected": "\"I'm\"\n\"\"learning\"\"\n\"\"\"Python\"\"\"",
    "starter": ""
   },
   {
    "text": "Za kandidata napravi inicijale oblika M.P. i šifru prijave: prva tri slova prezimena, broj ispita, poslednje slovo imena. Ispiši inicijale u prvom, a šifru u drugom redu.",
    "expected": "M.P.\nPet9o",
    "starter": "ime = \"Marko\"\nprezime = \"Petrovic\"\nispiti = \"9\"\n"
   },
   {
    "text": "Ispiši naslov, a ispod njega liniju od znakova = koja je iste dužine kao naslov. Dužinu ne broj ručno.",
    "expected": "KARTICA KANDIDATA\n=================",
    "starter": "naslov = \"KARTICA KANDIDATA\"\n"
   }
  ],
  "3": [
   {
    "text": "Korisnik je na pitanje o iskustvu ukucao tekst. Pretvori ga u pravu logičku vrednost: za \"True\" treba True, a za \"False\" treba False. U jednom redu ispiši vrednost i njen tip.\nPažnja: bool(\"False\") je True.",
    "expected": "False <class 'bool'>",
    "starter": "iskustvo_str = \"False\"   # kao iskustvo_str = input()\n"
   },
   {
    "text": "Kandidat se prima ako važi bar jedan uslov:\n1) prosek je najmanje 9\n2) ima najmanje 8 ispita i iskustvo\n3) prosek je najmanje 8 i ima iskustvo\nU jednom redu ispiši vrednost svakog uslova i konačnu odluku (četiri logičke vrednosti).",
    "expected": "False False True True",
    "starter": "prosek = 8.2\nispiti = 5\niskustvo = True\n"
   },
   {
    "text": "Rang-bodovi su 10 * prosek + 2 * broj ispita + 5 * iskustvo, gde se iskustvo računa kao 1 ili 0. Ispiši bodove. Nije potrebna nikakva konverzija.",
    "expected": "99.0",
    "starter": "prosek = 7.6\nispiti = 9\niskustvo = True\n"
   },
   {
    "text": "Igrač 1 je zamislio broj, a igrač 2 pogađa. Oba unosa stižu kao tekst. U jednom redu ispiši da li je igrač 2 pogodio i za koliko je promašio (apsolutna razlika, funkcija abs).",
    "expected": "False 7",
    "starter": "igrac1 = \"5\"   # kao input()\nigrac2 = \"12\"\n"
   },
   {
    "text": "Korisnik je uneo cifru n kao tekst. Iskoristi množenje stringa da izračunaš n + nn + nnn i ispiši zbir.",
    "expected": "492",
    "starter": "n = \"4\"   # kao input()\n"
   },
   {
    "text": "Godina je prestupna ako je deljiva sa 4, a nije sa 100, ili ako je deljiva sa 400. Bez naredbe if ispiši u jednom redu da li su g1 i g2 prestupne.",
    "expected": "False True",
    "starter": "g1 = 1900\ng2 = 2024\n"
   }
  ],
  "4": [
   {
    "text": "Data je lista mesečnih prihoda. Isecanjem izdvoji prihode prvog i poslednjeg kvartala i ispiši ih, svaku listu u svom redu.",
    "expected": "[120, 135, 128]\n[149, 140, 190]",
    "starter": "prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]\n"
   },
   {
    "text": "Izdvoji prihode za svaki drugi mesec počevši od februara. Ispiši tu listu, a u drugom redu istu listu obrnutim redosledom, bez metode reverse().",
    "expected": "[135, 150, 158, 180, 149, 190]\n[190, 149, 180, 158, 150, 135]",
    "starter": "prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]\n"
   },
   {
    "text": "Napravi listu kvartali sa četiri podliste (po tri meseca). Ispiši je, a u drugom redu preko nje pristupi prihodu za avgust.",
    "expected": "[[120, 135, 128], [150, 162, 158], [171, 180, 165], [149, 140, 190]]\n180",
    "starter": "prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]\n"
   },
   {
    "text": "Ispiši za koliko je prihod u drugoj polovini godine veći nego u prvoj.",
    "expected": "142",
    "starter": "prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]\n"
   },
   {
    "text": "Ispiši ime meseca sa najvećim prihodom i taj prihod, u jednom redu. Koristi max i metodu index.",
    "expected": "dec 190",
    "starter": "prihodi = [120, 135, 128, 150, 162, 158, 171, 180, 165, 149, 140, 190]\nmeseci = [\"jan\", \"feb\", \"mar\", \"apr\", \"maj\", \"jun\", \"jul\", \"avg\", \"sep\", \"okt\", \"nov\", \"dec\"]\n"
   },
   {
    "text": "U listi visina jedna vrednost je pogrešno uneta: 18.7 umesto 1.87. Nađi njen indeks odgovarajućom metodom i ispravi je. Zatim sortiraj listu opadajuće i ispiši je, a u drugom redu ispiši prosek zaokružen na 2 decimale.",
    "expected": "[2.03, 1.91, 1.87, 1.86, 1.78, 1.64, 1.63]\n1.82",
    "starter": "a = [1.63, 1.78, 1.86, 18.7, 2.03, 1.64, 1.91]\n"
   }
  ],
  "5": [
   {
    "text": "Korisnik je sve uneo malim slovima. Ime, prezime i grad treba da počnu velikim slovom, a država da bude cela velikim slovima. Pomoću f-stringa ispiši:\nMarija Novakovic putuje u Amsterdam, HOLANDIJA.",
    "expected": "Marija Novakovic putuje u Amsterdam, HOLANDIJA.",
    "starter": "ime = \"marija\"\nprezime = \"novakovic\"\ngrad = \"amsterdam\"\ndrzava = \"holandija\"\n"
   },
   {
    "text": "Presretnut je signal pun šuma: na krajevima su razmaci i znaci #, slova su razdvojena crticama, a reč je napisana unazad. Očisti signal i ispiši reč malim slovima, u ispravnom redosledu.",
    "expected": "kalemegdan",
    "starter": "signal = \"   ##  N-A-D-G-E-M-E-L-A-K  ##   \"\n"
   },
   {
    "text": "Pravo vreme su 4 cifre odmah iza oznake PRAVO_VREME=. Nađi ga pomoću find i len, tako da rešenje radi i ako se oznaka pomeri. U jednom redu ispiši indeks prve cifre i vreme.",
    "expected": "41 2215",
    "starter": "signal = \"q7Zx#VREME:0815#lazna_dojava#PRAVO_VREME=2215#kraj-9d2\"\noznaka = \"PRAVO_VREME=\"\n"
   },
   {
    "text": "Šifra sefa ima 4 cifre: prve dve su koren, poslednje dve nzd. Jednocifren broj piše se sa nulom ispred. Napravi šifru tako da radi za bilo koja dva broja manja od 100 i ispiši je.",
    "expected": "4207",
    "starter": "koren = 42\nnzd = 7\n"
   },
   {
    "text": "Originalni dokazi ne smeju da se promene. Napravi duboku kopiju radna, iz nje ukloni [50, \"TEST\"], osobi Maric povećaj iznos za 5000 i na kraj dodaj [1200, \"Nikolic\"]. Ispiši dokazi, pa u drugom redu radna.",
    "expected": "[[4200, 'Petrovic'], [300, 'Maric'], [50, 'TEST']]\n[[4200, 'Petrovic'], [5300, 'Maric'], [1200, 'Nikolic']]",
    "starter": "import copy\ndokazi = [[4200, \"Petrovic\"], [300, \"Maric\"], [50, \"TEST\"]]\n"
   },
   {
    "text": "Od teksta napravi listu reci: mala slova, bez tačaka i zareza. U prvom redu ispiši reči spojene crticom, a u drugom broj reči i najdužu reč (max sa parametrom key).",
    "expected": "simulacija-meri-rizik-optimizacija-trazi-najbolje-resenje-a-podaci-odlucuju\n10 optimizacija",
    "starter": "tekst = \"Simulacija meri rizik. Optimizacija trazi najbolje resenje, a podaci odlucuju.\"\n"
   }
  ],
  "6": [
   {
    "text": "Ramanudžanova formula za N = 0 glasi:\n1/pi = 2 * sqrt(2) / 9801 * 1103\nIzračunaj odatle pi i ispiši ga zaokruženog na 8 decimala. Uporedi sa math.pi.",
    "expected": "3.14159273",
    "starter": "import math\n"
   },
   {
    "text": "U lotou se izvlači 7 od 39 kuglica. Broj kombinacija je 39! / (32! * 7!). Izračunaj ga pomoću factorial, kao ceo broj, pa u istom redu ispiši i proveru: da li je jednak math.comb(39, 7).",
    "expected": "15380937 True",
    "starter": "import math\n"
   },
   {
    "text": "Ako jednom nedeljno (52 puta godišnje) uplatiš jedan loto tiket 7 od 39, koliko godina u proseku čekaš sedmicu? Ispiši zaokruženo na ceo broj.",
    "expected": "295787",
    "starter": "import math\n"
   },
   {
    "text": "Zagonetka sa papira: prvi broj je koren iz 1764 (kao ceo broj), a drugi najveći zajednički delilac brojeva 21 i 35. Ispiši ih u jednom redu.",
    "expected": "42 7",
    "starter": "import math\n"
   },
   {
    "text": "Iz modula math uvezi samo exp i log. U jednom redu ispiši e na 2.5 i ln(3.45), oba zaokružena na 2 decimale.",
    "expected": "12.18 1.24",
    "starter": ""
   },
   {
    "text": "Postavi random.seed(7), pa jednim pozivom random.sample izvuci 7 različitih brojeva od 1 do 39. Ispiši ih sortirane rastuće.",
    "expected": "[4, 5, 7, 10, 21, 24, 26]",
    "starter": "import random\n"
   }
  ],
  "7": [
   {
    "text": "Šifrarnik preslikava slovo u broj, a za dešifrovanje treba obrnuto. Napravi rečnik obrnut koji preslikava broj u slovo i ispiši ga. Pomoć: dict, zip, keys, values.",
    "expected": "{17: 'a', 42: 'b', 5: 'k', 44: 's'}",
    "starter": "sifrarnik = {\"a\": 17, \"b\": 42, \"k\": 5, \"s\": 44}\n"
   },
   {
    "text": "Tri prostorije beleže ulaske kartica. Ispiši koliko je različitih kartica ukupno ušlo u bilo koju od njih.",
    "expected": "7",
    "starter": "hodnik = [\"K104\", \"K220\", \"K317\", \"K104\", \"K451\", \"K099\"]\nserver = [\"K317\", \"K220\", \"K777\", \"K220\", \"K451\"]\nsef = [\"K317\", \"K451\", \"K220\", \"K999\"]\n"
   },
   {
    "text": "Nađi karticu koja je bila u sve tri prostorije, a nije na spisku ovlašćenih. Ispiši samo njenu oznaku.",
    "expected": "K317",
    "starter": "hodnik = [\"K104\", \"K220\", \"K317\", \"K104\", \"K451\", \"K099\"]\nserver = [\"K317\", \"K220\", \"K777\", \"K220\", \"K451\"]\nsef = [\"K317\", \"K451\", \"K220\", \"K999\"]\novlasceni = {\"K099\", \"K104\", \"K220\", \"K451\"}\n"
   },
   {
    "text": "Dve osobe su ocenile države u koje bi putovale. Ispiši sortiranu listu država koje se nalaze kod obe.",
    "expected": "['Grcka', 'Spanija']",
    "starter": "osoba1 = {\"Spanija\": 5, \"Italija\": 2, \"Kuba\": 3, \"Grcka\": 4}\nosoba2 = {\"Crna Gora\": 4, \"Grcka\": 4, \"Portugal\": 5, \"Spanija\": 4}\n"
   },
   {
    "text": "Za Grčku i Španiju napravi rečnik ukupno, gde je vrednost zbir ocena obe osobe (prvo Grcka, pa Spanija), i ispiši ga. Ocene uzmi iz rečnika, ne prepisuj ih.",
    "expected": "{'Grcka': 8, 'Spanija': 9}",
    "starter": "osoba1 = {\"Spanija\": 5, \"Italija\": 2, \"Kuba\": 3, \"Grcka\": 4}\nosoba2 = {\"Crna Gora\": 4, \"Grcka\": 4, \"Portugal\": 5, \"Spanija\": 4}\n"
   },
   {
    "text": "U rečniku su ocene studenata. Nikoli dodaj ocenu 8, dodaj studentkinju Iva sa ocenama [10, 9], a Marka obriši. Ispiši rečnik, a u drugom redu Anin prosek.",
    "expected": "{'Ana': [10, 9, 10, 8], 'Nikola': [6, 7, 8], 'Iva': [10, 9]}\n9.25",
    "starter": "ocene = {\"Ana\": [10, 9, 10, 8], \"Marko\": [7, 6, 8], \"Nikola\": [6, 7]}\n"
   }
  ],
  "8": [
   {
    "text": "Ako je temp za bar 5 stepeni veća od tražene, ispiši Toplo, ako je bar 5 stepeni manja, ispiši Hladno, a inače Normalno.",
    "expected": "Hladno",
    "starter": "temp = 17\ntrazena = 22\n"
   },
   {
    "text": "Izračunaj BMI = masa / visina^2 (visina u metrima), zaokružen na jednu decimalu. Kategorije: manje od 18.5 pothranjenost, manje od 25 normalna, manje od 30 prekomerna, inače gojaznost. U jednom redu ispiši BMI i kategoriju.",
    "expected": "29.3 prekomerna",
    "starter": "masa = 95\nvisina_cm = 180\n"
   },
   {
    "text": "Ako string počinje malim slovom, promeni ga tako da počinje velikim, a ako počinje velikim, tako da počinje malim. Ostatak stringa ostaje isti. Ispiši rezultat.",
    "expected": "Ekonomija BEOGRAD",
    "starter": "s = \"ekonomija BEOGRAD\"\n"
   },
   {
    "text": "Zavisno od promenljive mera izračunaj površinu ili obim kruga poluprečnika r. Ispiši rezultat zaokružen na 2 decimale, a za bilo koju drugu meru ispiši Greska.",
    "expected": "18.85",
    "starter": "import math\nr = 3\nmera = \"obim\"\n"
   },
   {
    "text": "Grupa barkoda se određuje po početnim ciframa: 20 ili 21 je Alfa, 4 je Beta, od 501 do 549 je Gama, od 7000 do 7499 je Delta, a sve ostalo je nepoznata. Ispiši grupu za dati kod.",
    "expected": "Delta",
    "starter": "kod = \"7250123456786\"\n"
   },
   {
    "text": "Cena karte zavisi od sale (sala 1 je prva u listi). Ako sala ne postoji, ispiši Greska: sala. Ako broj karata nije veći od 0, ispiši Greska: karte. Inače ispiši ukupnu cenu.\nPazi: cene[-1] ne izaziva grešku.",
    "expected": "1800",
    "starter": "cene = [400, 600, 800]\nsala = 2\nkarata = 3\n"
   }
  ],
  "9": [
   {
    "text": "Napravi rečnik u kome je ključ dužina reči, a vrednost broj reči te dužine u pasusu. Tačke i zarezi se ne računaju u dužinu. Ispiši rečnik sortiran po ključu.",
    "expected": "{1: 3, 2: 4, 3: 2, 4: 1, 5: 2, 6: 3, 8: 2}",
    "starter": "pasus = \"The sight of a friendly face in London is a pleasant thing indeed, to a lonely man.\"\n"
   },
   {
    "text": "Broj je narcisoidan ako je jednak zbiru svojih cifara stepenovanih brojem cifara (153 = 1^3 + 5^3 + 3^3). Ispiši listu svih narcisoidnih brojeva iz date liste.\nPazi: stepen nije uvek 3.",
    "expected": "[153, 370, 9474, 1741725]",
    "starter": "brojevi = [153, 154, 370, 9474, 9475, 1741725]\n"
   },
   {
    "text": "Kreni od n = 27. Ako je n paran, podeli ga sa 2, a ako je neparan, pomnoži ga sa 3 i dodaj 1. Stani kada n postane 1. U jednom redu ispiši broj koraka i najveći broj koji se pojavio.",
    "expected": "111 9232",
    "starter": "n = 27\n"
   },
   {
    "text": "Prebroj slova u tekstu (veliko i malo slovo je isto, a sve što nije slovo se preskače). U jednom redu ispiši najčešće slovo i broj pojavljivanja.",
    "expected": "e 13",
    "starter": "dnevnik = \"Eksperiment 117 je uspeo. Uzorak je stabilan, a kapija se otvara tek kada se svi elementi poklope!\"\n"
   },
   {
    "text": "Sat je vedar ako je oblačnost strogo manja od praga. Ispiši dužinu najdužeg niza uzastopnih vedrih sati. Pazi na niz koji traje do kraja liste.",
    "expected": "4",
    "starter": "oblacnost = [80, 20, 10, 30, 5, 0, 15, 90, 10, 25, 5, 0]\nprag = 30\n"
   },
   {
    "text": "Izraz (1 + 1/n)^n teži broju e. Ispiši najmanje n za koje je greška (razlika od math.e) manja od 0.0001.",
    "expected": "13591",
    "starter": "import math\n"
   }
  ],
  "10": [
   {
    "text": "Napiši funkciju je_prost(n) koja vraća True ako je n prost broj, a inače False. Brojevi manji od 2 nisu prosti.",
    "expected": "[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]",
    "starter": "def je_prost(n):\n    # tvoj kod ide ovde\n    pass\n\nprint([n for n in range(-3, 50) if je_prost(n)])\n"
   },
   {
    "text": "Napiši funkciju najblizi_broj(lista, n) koja vraća skup elemenata liste koji su najbliži broju n.",
    "expected": "[9, 11]\n[5]",
    "starter": "def najblizi_broj(lista, n):\n    # tvoj kod ide ovde\n    pass\n\nprint(sorted(najblizi_broj([2, 3, 11, 9, 11, 14, 18], 10)))\nprint(sorted(najblizi_broj([5, 1, 7], 4)))\n"
   },
   {
    "text": "Džinijev koeficijent za sortirane prihode x1 <= ... <= xn je\nG = 2 * (1*x1 + 2*x2 + ... + n*xn) / (n * zbir) - (n + 1) / n\nNapiši funkciju dzini koja prima proizvoljan broj prihoda, u bilo kom redosledu.",
    "expected": "0.25\n0.75",
    "starter": "def dzini(*prihodi):\n    # tvoj kod ide ovde\n    pass\n\nprint(round(dzini(40, 10, 30, 20), 4))\nprint(round(dzini(0, 0, 0, 10), 4))\n"
   },
   {
    "text": "Napiši funkciju kusur(racun, uplata) koja vraća rečnik: ključ je novčanica, a vrednost koliko se takvih novčanica vraća. Uvek se prvo daje najveća moguća. Novčanice koje nisu potrebne ne ulaze u rečnik.",
    "expected": "{2000: 1, 1000: 1, 500: 1, 200: 2, 50: 1, 20: 2, 5: 1, 2: 2}\n{}",
    "starter": "novcanice = [5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]\n\ndef kusur(racun, uplata):\n    # tvoj kod ide ovde\n    pass\n\nprint(kusur(11001, 15000))\nprint(kusur(500, 500))\n"
   },
   {
    "text": "U jednom koraku broj se zamenjuje zbirom svojih cifara, dok ne postane jednocifren. Napiši funkciju cifre_koraci(n) koja vraća torku (broj koraka, lista svih brojeva od n do kraja).",
    "expected": "(3, [9875, 29, 11, 2])\n(0, [7])",
    "starter": "def cifre_koraci(n):\n    # tvoj kod ide ovde\n    pass\n\nprint(cifre_koraci(9875))\nprint(cifre_koraci(7))\n"
   },
   {
    "text": "Trapezno pravilo: integral funkcije f od a do b približno je h/2 * (f(a) + 2 * (zbir f u unutrašnjim tačkama) + f(b)), gde je h = (b - a) / n, a unutrašnje tačke su a + k*h za k od 1 do n - 1. Napiši funkciju pravilo_trapez(f, a, b, n).",
    "expected": "4.0\n9.045",
    "starter": "def pravilo_trapez(f, a, b, n):\n    # tvoj kod ide ovde\n    pass\n\nprint(round(pravilo_trapez(lambda x: 2 * x, 0, 2, 10), 4))\nprint(round(pravilo_trapez(lambda x: x ** 2, 0, 3, 10), 4))\n"
   }
  ],
  "11": [
   {
    "text": "Napiši funkciju logaritmuj(lista) koja vraća novu listu prirodnih logaritama zaokruženih na 4 decimale. Gde logaritam ne može da se izračuna (nula, negativan broj, tekst) stavi None. Koristi try/except, bez provere sa if.",
    "expected": "[0.0, 2.3026, -0.6931, None, None, 4.6052, None, 6.9078]",
    "starter": "import math\n\ndef logaritmuj(lista):\n    # tvoj kod ide ovde\n    pass\n\nprint(logaritmuj([1, 10, 0.5, -5, 0, 100, \"abc\", 1000]))\n"
   },
   {
    "text": "Napiši funkciju prosek_ispravnih(zapisi) koja vraća prosek stringova koji mogu da se pretvore u ceo broj, a ostale preskače pomoću try/except. Ako nema nijednog ispravnog, funkcija podiže ValueError.",
    "expected": "15.0\nnema citljivih zapisa",
    "starter": "def prosek_ispravnih(zapisi):\n    # tvoj kod ide ovde\n    pass\n\nprint(prosek_ispravnih([\"10\", \"x\", \"20\", \"5.5\"]))\ntry:\n    print(prosek_ispravnih([\"a\", \"b\"]))\nexcept ValueError:\n    print(\"nema citljivih zapisa\")\n"
   },
   {
    "text": "Funkcija prava_cena(zapis) vraća torku (najveća cifra, broj koji ostaje kada se izbace sva njena pojavljivanja). Ako ne ostane nijedna cifra, drugi broj je 0. Za negativan zapis funkcija podiže ValueError.",
    "expected": "(9, 73148)\n(9, 32)\n(7, 0)\nGreska",
    "starter": "def prava_cena(zapis):\n    # tvoj kod ide ovde\n    pass\n\nfor z in [7391948, 3929, 777, -5]:\n    try:\n        print(prava_cena(z))\n    except ValueError:\n        print(\"Greska\")\n"
   },
   {
    "text": "Lunov algoritam: cifre se čitaju zdesna nalevo i svaka druga se udvostručuje. Ako je rezultat veći od 9, oduzima se 9. Kartica je ispravna ako je zbir svih cifara deljiv sa 10.\nNapiši kartica_validna(broj). Ako broj nema od 13 do 19 znakova ili nisu sve cifre, funkcija podiže ValueError.",
    "expected": "True\nFalse\nGreska\nGreska",
    "starter": "def kartica_validna(broj):\n    # tvoj kod ide ovde\n    pass\n\nfor b in [\"4000123412341234\", \"4000123412341235\", \"12345\", \"4000123412a41234\"]:\n    try:\n        print(kartica_validna(b))\n    except ValueError:\n        print(\"Greska\")\n"
   },
   {
    "text": "Napiši razdvoji_datum(datum) koja za tekst oblika gggg-mm-dd vraća torku celih brojeva (godina, mesec, dan). Ako nema tri dela, delovi nisu brojevi, mesec nije od 1 do 12 ili dan nije od 1 do 31, podiže ValueError.",
    "expected": "(2022, 11, 4)\nGreska\nGreska\nGreska",
    "starter": "def razdvoji_datum(datum):\n    # tvoj kod ide ovde\n    pass\n\nfor t in [\"2022-11-04\", \"04.11.2022\", \"2022-13-04\", \"2022-aa-04\"]:\n    try:\n        print(razdvoji_datum(t))\n    except ValueError:\n        print(\"Greska\")\n"
   },
   {
    "text": "Snimanje traje 5400 sekundi. Za svaki unos ispiši jedan red:\n- broj celih snimaka (5400 // ekspozicija) ako je unos ispravan\n- Greska: nula ako je unos 0 (uhvati ZeroDivisionError)\n- Greska: unos ako nije ceo broj, negativan je ili veći od 5400 (ValueError, za opseg koristi raise)",
    "expected": "Greska: unos\nGreska: unos\nGreska: nula\nGreska: unos\n45",
    "starter": "unosi = [\"dva minuta\", \"-30\", \"0\", \"6000\", \"120\"]\n"
   }
  ],
  "12": [
   {
    "text": "Napravi niz od 5 vrednosti ravnomerno raspoređenih od 1 do 20, uključujući obe granice (np.linspace), i ispiši ga.",
    "expected": "[ 1.    5.75 10.5  15.25 20.  ]",
    "starter": "import numpy as np\n"
   },
   {
    "text": "Od brojeva 1 do 6 napravi matricu M oblika (2, 3), a od brojeva 1 do 3 niz a. Ispiši M + a, pa u novom redu oblik rezultata. Koje pravilo emitovanja je ovde primenjeno?",
    "expected": "[[2 4 6]\n [5 7 9]]\n(2, 3)",
    "starter": "import numpy as np\n"
   },
   {
    "text": "Napiši funkciju obrnuta_jedinicna(n) koja vraća celobrojnu matricu n x n sa jedinicama na sporednoj dijagonali, a nulama svuda ostalo.",
    "expected": "[[0 0 0 0 1]\n [0 0 0 1 0]\n [0 0 1 0 0]\n [0 1 0 0 0]\n [1 0 0 0 0]]",
    "starter": "import numpy as np\n\ndef obrnuta_jedinicna(n):\n    # tvoj kod ide ovde\n    pass\n\nprint(obrnuta_jedinicna(5))\n"
   },
   {
    "text": "Vrednost je ekstremna ako je manja od Q1 - 1.5 * IQR ili veća od Q3 + 1.5 * IQR, gde je IQR = Q3 - Q1. Napiši funkciju ekstremne(lista) koja vraća sortiranu listu takvih vrednosti. Kvartile računaj sa np.percentile.",
    "expected": "[-8, 35]\n[]",
    "starter": "import numpy as np\n\ndef ekstremne(lista):\n    # tvoj kod ide ovde\n    pass\n\nprint(ekstremne([12, 15, 14, 10, 13, 16, 14, 15, 35, 13, 11, 14, -8, 15]))\nprint(ekstremne([5, 7, 6, 8, 7, 6, 5, 7]))\n"
   },
   {
    "text": "Za mesečnu prodaju kompresora ispiši u jednom redu prosek, medijanu i standardnu devijaciju uzorka (ddof=1), sve zaokruženo na 2 decimale.",
    "expected": "164.58 152.5 56.55",
    "starter": "import numpy as np\nprodaja = np.array([135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120])\n"
   },
   {
    "text": "U jednom redu ispiši mesec sa najvećom i mesec sa najmanjom prodajom. Koristi argmax i argmin.",
    "expected": "Mar Nov",
    "starter": "import numpy as np\nmeseci = [\"Jan\", \"Feb\", \"Mar\", \"Apr\", \"Maj\", \"Jun\", \"Jul\", \"Avg\", \"Sep\", \"Okt\", \"Nov\", \"Dec\"]\nprodaja = np.array([135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120])\n"
   },
   {
    "text": "Izračunaj stopu promene prodaje u odnosu na prethodni mesec, u procentima. U prvom redu ispiši mesec sa najvećim rastom i stopu, a u drugom mesec sa najvećim padom i stopu (na 2 decimale).",
    "expected": "Mar 120.69\nApr -43.75",
    "starter": "import numpy as np\nmeseci = [\"Jan\", \"Feb\", \"Mar\", \"Apr\", \"Maj\", \"Jun\", \"Jul\", \"Avg\", \"Sep\", \"Okt\", \"Nov\", \"Dec\"]\nprodaja = np.array([135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120])\n"
   },
   {
    "text": "Matrica P je dnevna proizvodnja: redovi su mašine 1 do 4, a kolone dani od ponedeljka do petka. U prvom redu ispiši ukupnu proizvodnju po mašini, u drugom po danu, a u trećem broj najbolje mašine.",
    "expected": "[250 300 235 280]\n[211 214 211 209 220]\n2",
    "starter": "import numpy as np\nP = np.array([[50, 48, 52, 47, 53],\n              [61, 60, 58, 62, 59],\n              [45, 49, 47, 44, 50],\n              [55, 57, 54, 56, 58]])\n"
   },
   {
    "text": "Senzor upisuje -999 kada ne radi. Pomoću maske izračunaj prosek ispravnih očitavanja, pa neispravna zameni tim prosekom. Ispiši broj neispravnih očitavanja, a u drugom redu popravljen niz.",
    "expected": "2\n[21.5 22.  22.5 23.  22.  21. ]",
    "starter": "import numpy as np\nx = np.array([21.5, -999, 22.5, 23.0, -999, 21.0])\n"
   },
   {
    "text": "Izračunaj vrednosti f(x) = 4x / (4 + x^2) u 201 ravnomerno raspoređenoj tački na [-5, 5]. Ispiši u jednom redu tačku x u kojoj je f najveće i tu najveću vrednost, na 2 decimale. Bez petlje.",
    "expected": "2.0 1.0",
    "starter": "import numpy as np\n"
   },
   {
    "text": "Redovi matrice su studenti, a kolone predmeti. Od svake ocene oduzmi prosek njene kolone (bez petlje) i ispiši dobijenu matricu.",
    "expected": "[[ 2.  1. -2.]\n [ 0. -1.  1.]\n [-2.  0.  1.]]",
    "starter": "import numpy as np\nO = np.array([[10, 8, 6],\n              [8, 6, 9],\n              [6, 7, 9]])\n"
   },
   {
    "text": "Fabrika troši sve sate: 2x + y = 100 na krojenju i x + 3y = 150 na šivenju. Reši sistem pomoću np.linalg.solve i ispiši x i y u jednom redu, zaokruženo na 2 decimale.",
    "expected": "30.0 40.0",
    "starter": "import numpy as np\n"
   }
  ],
  "13": [
   {
    "text": "Nacrtaj f(x) = e^(-x^2 / 2) za 200 tačaka na [-4, 4] i stavi naslov Gausova kriva. Na kraju ispiši naslov i broj tačaka:\nprint(plt.gca().get_title(), len(plt.gca().lines[0].get_xdata()))",
    "expected": "Gausova kriva 200",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\n"
   },
   {
    "text": "Nacrtaj cenu po godinama. Označi x-osu sa Godina, a y-osu sa Cena. Na kraju ispiši:\nprint(plt.gca().get_xlabel(), plt.gca().get_ylabel(), len(plt.gca().lines))",
    "expected": "Godina Cena 1",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\ngodine = [2019, 2020, 2021, 2022]\ncene = [2.6, 2.2, 3.0, 4.0]\n"
   },
   {
    "text": "Na intervalu od -2pi do 2pi nacrtaj arctg(x) i -arctg(x) na istom grafiku, sa legendom arctg i -arctg (tim redom). Na kraju ispiši:\nprint([t.get_text() for t in plt.gca().get_legend().get_texts()])",
    "expected": "['arctg', '-arctg']",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\n"
   },
   {
    "text": "Nacrtaj krivu y i pomoću plt.fill_between oboji površinu između krive i x-ose, sa providnošću alpha=0.3. Na kraju ispiši:\nprint(len(plt.gca().lines), plt.gca().collections[0].get_alpha())",
    "expected": "1 0.3",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\nx = np.linspace(0, 3, 100)\ny = x ** 2\n"
   },
   {
    "text": "Prikaži prodaju po mesecima stubičastim dijagramom sa naslovom Prodaja po mesecima. Na kraju ispiši:\nprint(len(plt.gca().patches), plt.gca().get_title())",
    "expected": "12 Prodaja po mesecima",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\nmeseci = [\"Jan\", \"Feb\", \"Mar\", \"Apr\", \"Maj\", \"Jun\", \"Jul\", \"Avg\", \"Sep\", \"Okt\", \"Nov\", \"Dec\"]\nprodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]\n"
   },
   {
    "text": "Nacrtaj stubiće prodaje i preko njih isprekidanu horizontalnu liniju na visini proseka (plt.axhline). Na kraju ispiši:\nlinija = plt.gca().lines[0]\nprint(round(linija.get_ydata()[0], 2), linija.get_linestyle())",
    "expected": "164.58 --",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\nmeseci = [\"Jan\", \"Feb\", \"Mar\", \"Apr\", \"Maj\", \"Jun\", \"Jul\", \"Avg\", \"Sep\", \"Okt\", \"Nov\", \"Dec\"]\nprodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]\n"
   },
   {
    "text": "Napravi listu boja u kojoj je svaki stubić lightgray, a samo mesec sa najvećom prodajom navy. Nacrtaj stubiće tim bojama i na kraju ispiši listu boje.",
    "expected": "['lightgray', 'lightgray', 'navy', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray', 'lightgray']",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\nmeseci = [\"Jan\", \"Feb\", \"Mar\", \"Apr\", \"Maj\", \"Jun\", \"Jul\", \"Avg\", \"Sep\", \"Okt\", \"Nov\", \"Dec\"]\nprodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]\n"
   },
   {
    "text": "Uzorak je iz normalne raspodele N(12, 3.1). Nacrtaj njegov histogram sa 20 stubića. Funkcija plt.hist vraća tri vrednosti, a prva su visine stubića. Na kraju ispiši broj stubića i zbir visina kao ceo broj.",
    "expected": "20 1000",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\nnp.random.seed(2026)\nuzorak = np.random.normal(12, 3.1, 1000)\n"
   },
   {
    "text": "Napravi tri grafikona jedan pored drugog (plt.subplots(1, 3)). U svakom nacrtaj histogram uzorka iz N(12, 3.1) veličine 10, 100 i 1000, a na x-osi ispiši n = 10, n = 100 i n = 1000. Na kraju ispiši oznake (ose su drugi rezultat funkcije subplots):\nprint([o.get_xlabel() for o in ose])",
    "expected": "['n = 10', 'n = 100', 'n = 1000']",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\nnp.random.seed(2026)\n"
   },
   {
    "text": "Prikaži prodaju dijagramom rasturanja (plt.scatter): na x-osi su redni brojevi meseci od 1 do 12. Na kraju ispiši broj tačaka i poslednju tačku:\nt = plt.gca().collections[0].get_offsets()\nprint(len(t), t[-1].tolist())",
    "expected": "12 [12.0, 120.0]",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\nmeseci = [\"Jan\", \"Feb\", \"Mar\", \"Apr\", \"Maj\", \"Jun\", \"Jul\", \"Avg\", \"Sep\", \"Okt\", \"Nov\", \"Dec\"]\nprodaja = [135, 145, 320, 180, 160, 135, 210, 175, 160, 120, 115, 120]\n"
   },
   {
    "text": "Nacrtaj dve serije: SAD plavom (tab:blue) i Kanadu narandžastom bojom (tab:orange), obe sa tačkama (marker='o'), i prikaži x-osu od 0 do 5. Na kraju ispiši:\nprint([l.get_color() for l in plt.gca().lines], *plt.gca().get_xlim())",
    "expected": "['tab:blue', 'tab:orange'] 0.0 5.0",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\nsad = [1.2, 1.4, 1.9, 2.3]\nkanada = [1.9, 2.0, 2.4, 2.9]\n"
   },
   {
    "text": "Uporedi empirijske i teorijske verovatnoće zbira dve kockice grupisanim stubićima: empirijske pomeri za -0.2, teorijske za +0.2, oba niza širine 0.4, sa legendom simulacija i teorija. Na kraju ispiši:\nprint(len(plt.gca().patches), [t.get_text() for t in plt.gca().get_legend().get_texts()])",
    "expected": "22 ['simulacija', 'teorija']",
    "starter": "import numpy as np\nimport matplotlib.pyplot as plt\nplt.close('all')\nzbir = np.arange(2, 13)\nemp = np.array([3, 5, 9, 11, 14, 16, 14, 12, 8, 5, 3])\nteo = np.array([1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]) / 36 * 100\n"
   }
  ],
  "14": [
   {
    "text": "Od rečnika napravi DataFrame. U prvom redu ispiši njegov oblik, a u drugom listu imena kolona.",
    "expected": "(3, 2)\n['grad', 'temp']",
    "starter": "import pandas as pd\npodaci = {\"grad\": [\"Beograd\", \"Nis\", \"Novi Sad\"], \"temp\": [21, 24, 19]}\n"
   },
   {
    "text": "U prvom redu ispiši temperaturu u četvrtak (loc, preko imena), a u drugom vlažnost iz poslednjeg reda tabele (iloc, preko pozicije).",
    "expected": "7\n45",
    "starter": "import pandas as pd\ndf = pd.DataFrame({\n    \"Temperatura\": [12, 15, 9, 7, 14],\n    \"Vlaznost\": [40, 55, 70, 80, 45],\n    \"Vreme\": [\"Suncano\", \"Kisno\", \"Kisno\", \"Oblacno\", \"Suncano\"],\n}, index=[\"Pon\", \"Uto\", \"Sre\", \"Cet\", \"Pet\"])\n"
   },
   {
    "text": "Pomoću maske izdvoji dane kada je vlažnost veća od 50 i vreme kišno. Ispiši listu tih dana (index).",
    "expected": "['Uto', 'Sre']",
    "starter": "import pandas as pd\ndf = pd.DataFrame({\n    \"Temperatura\": [12, 15, 9, 7, 14],\n    \"Vlaznost\": [40, 55, 70, 80, 45],\n    \"Vreme\": [\"Suncano\", \"Kisno\", \"Kisno\", \"Oblacno\", \"Suncano\"],\n}, index=[\"Pon\", \"Uto\", \"Sre\", \"Cet\", \"Pet\"])\n"
   },
   {
    "text": "Sortiraj tabelu po vremenu rastuće, a unutar istog vremena po temperaturi opadajuće. Ispiši listu dana u tom redosledu.",
    "expected": "['Uto', 'Sre', 'Cet', 'Pet', 'Pon']",
    "starter": "import pandas as pd\ndf = pd.DataFrame({\n    \"Temperatura\": [12, 15, 9, 7, 14],\n    \"Vlaznost\": [40, 55, 70, 80, 45],\n    \"Vreme\": [\"Suncano\", \"Kisno\", \"Kisno\", \"Oblacno\", \"Suncano\"],\n}, index=[\"Pon\", \"Uto\", \"Sre\", \"Cet\", \"Pet\"])\n"
   },
   {
    "text": "Izračunaj ukupan broj defekata po mašini i ispiši ga kao rečnik (to_dict). Pazi: kolona broj je već broj defekata, pa se sabira, a ne broje se redovi.",
    "expected": "{1: 20, 2: 10, 3: 13, 4: 7}",
    "starter": "import pandas as pd\ndefekti = pd.DataFrame({\n    \"smena\":  [\"A\", \"A\", \"B\", \"B\", \"A\", \"A\", \"B\", \"B\", \"A\", \"B\"],\n    \"masina\": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],\n    \"dan\":    [\"Pon\", \"Pon\", \"Pon\", \"Pon\", \"Sre\", \"Sre\", \"Sre\", \"Sre\", \"Pet\", \"Pet\"],\n    \"tip\":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],\n    \"broj\":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],\n})\n"
   },
   {
    "text": "Izračunaj koliki procenat svih defekata nosi svaki tip, zaokruženo na jednu decimalu. Ispiši listu procenata redom za tip 1, 2 i 3.",
    "expected": "[40.0, 50.0, 10.0]",
    "starter": "import pandas as pd\ndefekti = pd.DataFrame({\n    \"smena\":  [\"A\", \"A\", \"B\", \"B\", \"A\", \"A\", \"B\", \"B\", \"A\", \"B\"],\n    \"masina\": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],\n    \"dan\":    [\"Pon\", \"Pon\", \"Pon\", \"Pon\", \"Sre\", \"Sre\", \"Sre\", \"Sre\", \"Pet\", \"Pet\"],\n    \"tip\":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],\n    \"broj\":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],\n})\n"
   },
   {
    "text": "Ispiši u jednom redu dan sa najviše defekata, broj defekata tog dana i procenat u odnosu na sve defekte (na jednu decimalu).",
    "expected": "Sre 27 54.0",
    "starter": "import pandas as pd\ndefekti = pd.DataFrame({\n    \"smena\":  [\"A\", \"A\", \"B\", \"B\", \"A\", \"A\", \"B\", \"B\", \"A\", \"B\"],\n    \"masina\": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],\n    \"dan\":    [\"Pon\", \"Pon\", \"Pon\", \"Pon\", \"Sre\", \"Sre\", \"Sre\", \"Sre\", \"Pet\", \"Pet\"],\n    \"tip\":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],\n    \"broj\":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],\n})\n"
   },
   {
    "text": "Napravi pivot tabelu: redovi su dani, kolone mašine, a vrednosti zbir kolone broj, sa nulom gde nema podataka. Sačuvaj je kao tabela i ispiši:\nprint(tabela.index.tolist())\nprint(tabela.astype(int).values.tolist())",
    "expected": "['Pet', 'Pon', 'Sre']\n[[5, 0, 3, 0], [6, 3, 4, 2], [9, 7, 6, 5]]",
    "starter": "import pandas as pd\ndefekti = pd.DataFrame({\n    \"smena\":  [\"A\", \"A\", \"B\", \"B\", \"A\", \"A\", \"B\", \"B\", \"A\", \"B\"],\n    \"masina\": [1, 2, 3, 4, 1, 2, 3, 4, 1, 3],\n    \"dan\":    [\"Pon\", \"Pon\", \"Pon\", \"Pon\", \"Sre\", \"Sre\", \"Sre\", \"Sre\", \"Pet\", \"Pet\"],\n    \"tip\":    [1, 2, 1, 3, 2, 2, 2, 1, 1, 3],\n    \"broj\":   [6, 3, 4, 2, 9, 7, 6, 5, 5, 3],\n})\n"
   },
   {
    "text": "Za svaki pol izračunaj minimalan, prosečan i maksimalan broj poseta (agg), zaokruženo na 2 decimale. Rezultat sačuvaj kao r i ispiši:\nprint(r.index.tolist())\nprint(r.values.tolist())",
    "expected": "['M', 'Z']\n[[2.0, 3.75, 5.0], [1.0, 3.25, 6.0]]",
    "starter": "import pandas as pd\ndf = pd.DataFrame({\n    \"Pol\":    [\"M\", \"Z\", \"M\", \"Z\", \"M\", \"Z\", \"M\", \"Z\"],\n    \"Prihod\": [20, 35, 60, 80, 45, 24, 90, 55],\n    \"Posete\": [5, 3, 4, 1, 4, 6, 2, 3],\n})\n"
   },
   {
    "text": "Pomoću pd.cut podeli prihod na kategorije Nizak (0, 25], Srednji (25, 50], Visok (50, 75] i Vrlo visok (75, 100]. Ispiši koliko kupaca ima u svakoj, kao listu tim redosledom.",
    "expected": "[2, 2, 2, 2]",
    "starter": "import pandas as pd\ndf = pd.DataFrame({\n    \"Pol\":    [\"M\", \"Z\", \"M\", \"Z\", \"M\", \"Z\", \"M\", \"Z\"],\n    \"Prihod\": [20, 35, 60, 80, 45, 24, 90, 55],\n    \"Posete\": [5, 3, 4, 1, 4, 6, 2, 3],\n})\n"
   },
   {
    "text": "U koloni napojnica ima praznih vrednosti. U prvom redu ispiši koliko ih je, zatim ih zameni prosekom te kolone i u drugom redu ispiši kolonu kao listu.",
    "expected": "2\n[2.0, 3.0, 4.0, 3.0]",
    "starter": "import pandas as pd\ndf = pd.DataFrame({\"cena\": [10.0, 8.0, 25.0, 12.0], \"napojnica\": [2.0, None, 4.0, None]})\n"
   },
   {
    "text": "Dodaj kolonu procenat: napojnica kao procenat cene vožnje. Zatim ispiši prosečan procenat po načinu plaćanja kao rečnik, zaokruženo na 1 decimalu.",
    "expected": "{'kartica': 18.3, 'kes': 2.0}",
    "starter": "import pandas as pd\nvoznje = pd.DataFrame({\n    \"placanje\":  [\"kartica\", \"kes\", \"kartica\", \"kes\", \"kartica\"],\n    \"cena\":      [10.0, 8.0, 25.0, 12.5, 20.0],\n    \"napojnica\": [2.0, 0.0, 5.0, 0.5, 3.0],\n})\n"
   }
  ],
  "15": [
   {
    "text": "Matrica kocke ima 10000 redova, a svaki red su dve bačene kockice. Ispiši procenjenu verovatnoću da je zbir 7, na 3 decimale. Teorijska vrednost je 6/36.",
    "expected": "0.168",
    "starter": "import numpy as np\nnp.random.seed(2026)\nkocke = np.random.randint(1, 7, size=(10000, 2))\n"
   },
   {
    "text": "Chuck-a-Luck: biraš broj 3 i bacaju se tri kockice. Ako se broj ne pojavi, gubiš 1 dolar, a ako se pojavi k puta, dobijaš k dolara. Ispiši prosečan dobitak po igri na 3 decimale. Pomoć: np.where.",
    "expected": "-0.085",
    "starter": "import numpy as np\nnp.random.seed(2026)\nkocke = np.random.randint(1, 7, size=(100000, 3))\n"
   },
   {
    "text": "Novčić se baca dok razlika broja glava i pisama ne bude 3 (po apsolutnoj vrednosti). Napiši funkciju jedna_partija() koja vraća broj bacanja. Svako bacanje je jedan poziv np.random.randint(0, 2), gde je 1 glava.\nAko plaćaš 1 dolar po bacanju, a na kraju dobijaš 8, da li je igra isplativa?",
    "expected": "-1.12 0.56",
    "starter": "import numpy as np\nnp.random.seed(2026)\n\ndef jedna_partija():\n    # tvoj kod ide ovde\n    pass\n\nb = np.array([jedna_partija() for _ in range(2000)])\nprint(round((8 - b).mean(), 2), round((b < 8).mean(), 2))\n"
   },
   {
    "text": "Guma traje u proseku 36500 km, sa standardnom devijacijom 5000. Za svakih 100 km ispod 30000 kompanija vraća kupcu 1 dolar (srazmerno). U jednom redu ispiši prosečan trošak po gumi i verovatnoću da je refundacija veća od 50 dolara, oba na 3 decimale. Pomoć: np.maximum.",
    "expected": "2.302 0.011",
    "starter": "import numpy as np\nnp.random.seed(2026)\nkm = np.random.normal(36500, 5000, 100000)\n"
   },
   {
    "text": "Akcija danas vredi 39 dolara. Svaki red matrice p sadrži promene cene u četiri tromesečja jedne simulacije. U jednom redu ispiši prosečnu cenu i standardno odstupanje posle 12 meseci, na 2 decimale.",
    "expected": "42.79 3.73",
    "starter": "import numpy as np\nnp.random.seed(2026)\npromene = [-3, -2, 0, 1, 2, 3, 4]\nver = [0.05, 0.10, 0.25, 0.20, 0.20, 0.10, 0.10]\np = np.random.choice(promene, size=(50000, 4), p=ver)\n"
   },
   {
    "text": "Nedeljnik se nabavlja za 100, prodaje za 250, a neprodat primerak vraća se za 30 dinara. Za svaku ponudu od 15, 20, 25, 30 i 35 primeraka izračunaj prosečan profit na istoj simuliranoj tražnji D. Ispiši ponudu sa najvećim prosečnim profitom. Pomoć: np.minimum, np.maximum.",
    "expected": "30",
    "starter": "import numpy as np\nnp.random.seed(2026)\nD = np.random.choice([15, 20, 25, 30, 35], size=20000, p=[0.10, 0.20, 0.30, 0.25, 0.15])\nponude = [15, 20, 25, 30, 35]\n"
   },
   {
    "text": "Monti Hol: iza jednih od troja vrata je automobil. Voditelj uvek otvara vrata sa kozom i nudi promenu izbora. U jednom redu ispiši verovatnoću dobitka ako takmičar zadrži izbor i ako ga promeni, na 2 decimale.",
    "expected": "0.34 0.66",
    "starter": "import numpy as np\nnp.random.seed(2026)\nauto = np.random.randint(0, 3, 100000)\nizbor = np.random.randint(0, 3, 100000)\n"
   },
   {
    "text": "Vikrijeva aukcija: osobi A predmet vredi 110, a nudi 100 (hiljada dolara). Ponude osoba B i C su u nizovima. A dobija predmet ako je njena ponuda veća ili jednaka od obe, a plaća veću od te dve ponude. Inače je profit 0. U jednom redu ispiši prosečan profit i verovatnoću da A dobije predmet, na 2 decimale.",
    "expected": "3.2 0.23",
    "starter": "import numpy as np\nnp.random.seed(2026)\nB = np.random.uniform(90, 115, 50000)\nC = np.random.uniform(80, 115, 50000)\n"
   },
   {
    "text": "Napiši funkciju najduzi_niz(bacanja) koja vraća dužinu najdužeg niza uzastopnih glava (glava je 1). Test ispod računa i verovatnoću da u 100 bacanja postoji niz od bar 6 glava.",
    "expected": "3\n0.55",
    "starter": "import numpy as np\nnp.random.seed(2026)\n\ndef najduzi_niz(bacanja):\n    # tvoj kod ide ovde\n    pass\n\nprint(najduzi_niz([0, 0, 1, 1, 1, 0, 1, 1]))\nserije = np.random.randint(0, 2, size=(2000, 100))\nprint(round(np.mean([najduzi_niz(s) >= 6 for s in serije]), 2))\n"
   },
   {
    "text": "Slučajne brojeve iz [0, 1] sabiramo dok zbir ne pređe 1. Napiši funkciju koliko() koja vraća koliko je brojeva sabrano. Svaki broj uzmi jednim pozivom np.random.random(). Na koju konstantu te podseća prosek?",
    "expected": "2.72",
    "starter": "import numpy as np\nnp.random.seed(2026)\n\ndef koliko():\n    # tvoj kod ide ovde\n    pass\n\nprint(round(np.mean([koliko() for _ in range(20000)]), 2))\n"
   },
   {
    "text": "Kocka se baca dok ne padnu dve šestice zaredom. Napiši funkciju do_dve_sestice() koja vraća broj bacanja. Svako bacanje je jedan poziv np.random.randint(1, 7).",
    "expected": "42.0",
    "starter": "import numpy as np\nnp.random.seed(2026)\n\ndef do_dve_sestice():\n    # tvoj kod ide ovde\n    pass\n\nprint(round(np.mean([do_dve_sestice() for _ in range(2000)]), 1))\n"
   },
   {
    "text": "Kockar ima 50 evra. U svakoj partiji ulaže 1 evro: dobija ga ako je np.random.random() < 0.49, a inače ga gubi. Igra dok ne dođe do 100 ili do 0. Napiši funkciju igra() koja vraća iznos na kraju (100 ili 0). Test ispisuje udeo igara u kojima je ostao bez novca.",
    "expected": "0.9",
    "starter": "import numpy as np\nnp.random.seed(2026)\n\ndef igra():\n    # tvoj kod ide ovde\n    pass\n\nprint(round(np.mean([igra() == 0 for _ in range(200)]), 2))\n"
   }
  ],
  "16": [
   {
    "text": "Maksimizuj 40x + 30y uz uslove x + y <= 40 i 2x + y <= 60, x i y nenegativni. linprog uvek traži minimum, pa koeficijente funkcije cilja pomnoži sa -1. Ispiši x i y u jednom redu, na 1 decimalu.",
    "expected": "20.0 20.0",
    "starter": "from scipy.optimize import linprog\n",
    "plot": "uslovi, cilj, maks, kraj = [(1, 1, 40), (2, 1, 60)], (40, 30), True, (45, 65)\nimport itertools\nimport numpy as np\nimport matplotlib.pyplot as plt\n\ndef naziv(a, b, c):\n    znak = \"<=\"\n    if a <= 0 and b <= 0:\n        a, b, c, znak = -a, -b, -c, \">=\"\n    clan = [(\"\" if k == 1 else f\"{k:g}\") + v for k, v in ((a, \"x\"), (b, \"y\")) if k]\n    return f\"{' + '.join(clan)} {znak} {c:g}\"\n\nsvi = uslovi + [(-1, 0, 0), (0, -1, 0)]\ntemena = []\nfor (a, b, c), (d, e, f) in itertools.combinations(svi, 2):\n    if a * e - b * d:\n        x, y = np.linalg.solve([[a, b], [d, e]], [c, f])\n        if all(p * x + q * y <= r + 1e-9 for p, q, r in svi):\n            temena.append((x + 0.0, y + 0.0))\nvrednost = lambda t: cilj[0] * t[0] + cilj[1] * t[1]\nox, oy = (max if maks else min)(temena, key=vrednost)\n\nfig, ax = plt.subplots(figsize=(4.6, 3.0))\ngx, gy = np.meshgrid(np.linspace(0, kraj[0], 500), np.linspace(0, kraj[1], 500))\nmoze = np.all([a * gx + b * gy <= c for a, b, c in uslovi], axis=0)\nax.contourf(gx, gy, moze, levels=[0.5, 1.5], colors=[\"#ffd43b\"], alpha=0.45)\nx = np.array([0, kraj[0]])\nfor (a, b, c), boja in zip(uslovi, [\"#3776ab\", \"#d6336c\", \"#2f7d3b\"]):\n    if b:\n        ax.plot(x, (c - a * x) / b, color=boja, label=naziv(a, b, c))\n    else:\n        ax.axvline(c / a, color=boja, label=naziv(a, b, c))\nax.plot(x, (vrednost((ox, oy)) - cilj[0] * x) / cilj[1], \"k--\", lw=1, label=\"funkcija cilja\")\nax.plot(ox, oy, \"o\", color=\"#101826\", ms=8, clip_on=False, zorder=5,\n        label=f\"optimum ({ox:g}, {oy:g}), cilj = {vrednost((ox, oy)):g}\")\nax.set(xlim=(0, kraj[0]), ylim=(0, kraj[1]), xlabel=\"x\", ylabel=\"y\", title=\"Dopustiva oblast i optimum\")\nax.legend(fontsize=7, loc=\"upper right\")\nfig.tight_layout()\n"
   },
   {
    "text": "Fabrika pravi stolove (dobit 30) i stolice (dobit 50). Sto traži 1 h na mašini A i 3 h na mašini C, a stolica 2 h na mašini B i 2 h na mašini C. Mašine A, B i C rade najviše 4, 12 i 18 sati. Ispiši samo najveću ukupnu dobit, na 1 decimalu. Pazi na znak.",
    "expected": "360.0",
    "starter": "from scipy.optimize import linprog\n",
    "plot": "uslovi, cilj, maks, kraj = [(1, 0, 4), (0, 2, 12), (3, 2, 18)], (30, 50), True, (7, 10)\nimport itertools\nimport numpy as np\nimport matplotlib.pyplot as plt\n\ndef naziv(a, b, c):\n    znak = \"<=\"\n    if a <= 0 and b <= 0:\n        a, b, c, znak = -a, -b, -c, \">=\"\n    clan = [(\"\" if k == 1 else f\"{k:g}\") + v for k, v in ((a, \"x\"), (b, \"y\")) if k]\n    return f\"{' + '.join(clan)} {znak} {c:g}\"\n\nsvi = uslovi + [(-1, 0, 0), (0, -1, 0)]\ntemena = []\nfor (a, b, c), (d, e, f) in itertools.combinations(svi, 2):\n    if a * e - b * d:\n        x, y = np.linalg.solve([[a, b], [d, e]], [c, f])\n        if all(p * x + q * y <= r + 1e-9 for p, q, r in svi):\n            temena.append((x + 0.0, y + 0.0))\nvrednost = lambda t: cilj[0] * t[0] + cilj[1] * t[1]\nox, oy = (max if maks else min)(temena, key=vrednost)\n\nfig, ax = plt.subplots(figsize=(4.6, 3.0))\ngx, gy = np.meshgrid(np.linspace(0, kraj[0], 500), np.linspace(0, kraj[1], 500))\nmoze = np.all([a * gx + b * gy <= c for a, b, c in uslovi], axis=0)\nax.contourf(gx, gy, moze, levels=[0.5, 1.5], colors=[\"#ffd43b\"], alpha=0.45)\nx = np.array([0, kraj[0]])\nfor (a, b, c), boja in zip(uslovi, [\"#3776ab\", \"#d6336c\", \"#2f7d3b\"]):\n    if b:\n        ax.plot(x, (c - a * x) / b, color=boja, label=naziv(a, b, c))\n    else:\n        ax.axvline(c / a, color=boja, label=naziv(a, b, c))\nax.plot(x, (vrednost((ox, oy)) - cilj[0] * x) / cilj[1], \"k--\", lw=1, label=\"funkcija cilja\")\nax.plot(ox, oy, \"o\", color=\"#101826\", ms=8, clip_on=False, zorder=5,\n        label=f\"optimum ({ox:g}, {oy:g}), cilj = {vrednost((ox, oy)):g}\")\nax.set(xlim=(0, kraj[0]), ylim=(0, kraj[1]), xlabel=\"x\", ylabel=\"y\", title=\"Dopustiva oblast i optimum\")\nax.legend(fontsize=7, loc=\"upper right\")\nfig.tight_layout()\n"
   },
   {
    "text": "Problem ishrane: minimizuj trošak 0.60x + 0.35y uz uslove 5x + 7y >= 8, 4x + 2y >= 15 i 2x + y >= 3. linprog prima samo <=, pa uslove sa >= pomnoži sa -1. Ispiši najmanji trošak na 2 decimale.",
    "expected": "2.25",
    "starter": "from scipy.optimize import linprog\n",
    "plot": "uslovi, cilj, maks, kraj = [(-5, -7, -8), (-4, -2, -15), (-2, -1, -3)], (0.6, 0.35), False, (6, 9)\nimport itertools\nimport numpy as np\nimport matplotlib.pyplot as plt\n\ndef naziv(a, b, c):\n    znak = \"<=\"\n    if a <= 0 and b <= 0:\n        a, b, c, znak = -a, -b, -c, \">=\"\n    clan = [(\"\" if k == 1 else f\"{k:g}\") + v for k, v in ((a, \"x\"), (b, \"y\")) if k]\n    return f\"{' + '.join(clan)} {znak} {c:g}\"\n\nsvi = uslovi + [(-1, 0, 0), (0, -1, 0)]\ntemena = []\nfor (a, b, c), (d, e, f) in itertools.combinations(svi, 2):\n    if a * e - b * d:\n        x, y = np.linalg.solve([[a, b], [d, e]], [c, f])\n        if all(p * x + q * y <= r + 1e-9 for p, q, r in svi):\n            temena.append((x + 0.0, y + 0.0))\nvrednost = lambda t: cilj[0] * t[0] + cilj[1] * t[1]\nox, oy = (max if maks else min)(temena, key=vrednost)\n\nfig, ax = plt.subplots(figsize=(4.6, 3.0))\ngx, gy = np.meshgrid(np.linspace(0, kraj[0], 500), np.linspace(0, kraj[1], 500))\nmoze = np.all([a * gx + b * gy <= c for a, b, c in uslovi], axis=0)\nax.contourf(gx, gy, moze, levels=[0.5, 1.5], colors=[\"#ffd43b\"], alpha=0.45)\nx = np.array([0, kraj[0]])\nfor (a, b, c), boja in zip(uslovi, [\"#3776ab\", \"#d6336c\", \"#2f7d3b\"]):\n    if b:\n        ax.plot(x, (c - a * x) / b, color=boja, label=naziv(a, b, c))\n    else:\n        ax.axvline(c / a, color=boja, label=naziv(a, b, c))\nax.plot(x, (vrednost((ox, oy)) - cilj[0] * x) / cilj[1], \"k--\", lw=1, label=\"funkcija cilja\")\nax.plot(ox, oy, \"o\", color=\"#101826\", ms=8, clip_on=False, zorder=5,\n        label=f\"optimum ({ox:g}, {oy:g}), cilj = {vrednost((ox, oy)):g}\")\nax.set(xlim=(0, kraj[0]), ylim=(0, kraj[1]), xlabel=\"x\", ylabel=\"y\", title=\"Dopustiva oblast i optimum\")\nax.legend(fontsize=7, loc=\"upper right\")\nfig.tight_layout()\n"
   },
   {
    "text": "Ulažeš tačno 100 (hiljada evra) u obveznice (prinos 4%), akcije (9%) i štednju (2%). U akcije sme najviše 40, a u štednju mora bar 10. Uslov jednakosti ide u A_eq i b_eq, a ostalo u bounds. Ispiši ulaganja redom, na 1 decimalu, u jednom redu.",
    "expected": "50.0 40.0 10.0",
    "starter": "from scipy.optimize import linprog\n"
   },
   {
    "text": "Torba donosi 220, a novčanik 60 dolara. Torba traži 1.5 h krojenja, 0.9 h šivenja i 5 stopa kože, a novčanik 0.5 h, 0.3 h i 1.5 stopa. Na raspolaganju je 220 h krojenja, 160 h šivenja i 1500 stopa kože. Prekovremeni sat krojenja košta 18, a šivenja 12 dolara, ukupno najviše 250 sati. Mora se napraviti bar 150 torbi i 300 novčanika.\nPostavi model i ispiši najveći profit na 1 decimalu.",
    "expected": "49707.5",
    "starter": "from scipy.optimize import linprog\n# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)\n"
   },
   {
    "text": "Isti model kao u prethodnom nivou, sada sa postavljenim podacima. Reši ga i u jednom redu ispiši optimalan broj torbi, novčanika i prekovremenih sati za krojenje i šivenje, na 1 decimalu.",
    "expected": "162.5 300.0 173.8 76.2",
    "starter": "from scipy.optimize import linprog\n# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)\nc = [-220, -60, 18, 12]\nA = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]\ngr = [(150, None), (300, None), (0, None), (0, None)]\nb = [220, 160, 1500, 250]\n"
   },
   {
    "text": "Dualna cena: za koliko raste najveći profit ako se ukupan broj prekovremenih sati poveća sa 250 na 251? Reši oba modela i ispiši razliku na 1 decimalu.",
    "expected": "75.9",
    "starter": "from scipy.optimize import linprog\n# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)\nc = [-220, -60, 18, 12]\nA = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]\ngr = [(150, None), (300, None), (0, None), (0, None)]\nb = [220, 160, 1500, 250]\n"
   },
   {
    "text": "Usko grlo: ograničenje je iskorišćeno do kraja kada mu je slack jednak 0. Reši model i ispiši listu imena ograničenja kojima je slack približno 0 (manji od 0.001).",
    "expected": "['krojenje', 'sivenje', 'prekovremeni']",
    "starter": "from scipy.optimize import linprog\n# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)\nc = [-220, -60, 18, 12]\nA = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]\ngr = [(150, None), (300, None), (0, None), (0, None)]\nb = [220, 160, 1500, 250]\nimena = [\"krojenje\", \"sivenje\", \"koza\", \"prekovremeni\"]\n"
   },
   {
    "text": "Broj torbi i novčanika mora da bude ceo broj, a prekovremeni sati ne moraju. Dodaj parametar integrality i ispiši najveći profit na 1 decimalu. Zašto ne može da bude veći nego bez tog uslova?",
    "expected": "49663.8",
    "starter": "from scipy.optimize import linprog\n# x1 torbe, x2 novcanici, z1 i z2 prekovremeni sati (krojenje, sivenje)\nc = [-220, -60, 18, 12]\nA = [[1.5, 0.5, -1, 0], [0.9, 0.3, 0, -1], [5, 1.5, 0, 0], [0, 0, 1, 1]]\ngr = [(150, None), (300, None), (0, None), (0, None)]\nb = [220, 160, 1500, 250]\n"
   },
   {
    "text": "Transportni problem: skladišta S1 i S2 imaju 80 i 70 jedinica, a prodavnice traže tačno 50, 60 i 40. Troškovi po jedinici su u matrici T (red je skladište). Promenljive poređaj kao x11, x12, x13, x21, x22, x23 i ispiši najmanji ukupan trošak na 1 decimalu.",
    "expected": "730.0",
    "starter": "from scipy.optimize import linprog\nT = [[4, 6, 9],\n     [5, 3, 8]]\n"
   },
   {
    "text": "Problem ranca: svaki projekat se ili bira ili ne (0 ili 1). Budžet je 10. Izaberi projekte sa najvećom ukupnom dobiti i ispiši listu njihovih imena. Pomoć: bounds=(0, 1) i integrality=1.",
    "expected": "['B', 'C']",
    "starter": "from scipy.optimize import linprog\nimena = [\"A\", \"B\", \"C\", \"D\"]\ndobit = [10, 13, 7, 8]\ncena = [5, 7, 3, 4]\n"
   },
   {
    "text": "Portfolio dve nezavisne akcije ima varijansu 0.04 * w1^2 + 0.09 * w2^2, a udeli moraju da zadovolje w1 + w2 = 1. Funkcija nije linearna, pa koristi minimize sa parametrom constraints. Ispiši w1 i w2 na 2 decimale, u jednom redu.",
    "expected": "0.69 0.31",
    "starter": "from scipy.optimize import minimize\n"
   }
  ]
 },
 "topics": [
  {
   "title": "Knjiga",
   "items": [
    {
     "file": "OI_25_00_uvod.html",
     "title": "Uvod"
    }
   ]
  },
  {
   "title": "Osnove Pajtona",
   "items": [
    {
     "file": "OI_25_01_Osnove.html",
     "title": "Osnove programiranja"
    },
    {
     "file": "OI_25_02_Python_instalacija.html",
     "title": "Pajton okruzenje"
    },
    {
     "file": "OI_25_03_Elementi_Pajtona.html",
     "title": "Osnovni elementi jezika"
    },
    {
     "file": "OI_25_04_logicke_input.html",
     "title": "Logicke promenljive"
    },
    {
     "file": "OI_25_05_stringovi.html",
     "title": "Stringovi"
    },
    {
     "file": "OI_25_06_liste_uvod.html",
     "title": "Liste"
    },
    {
     "file": "OI_25_07_stringovi_liste_napredno.html",
     "title": "Jos o stringovima i listama"
    },
    {
     "file": "OI_25_08_moduli.html",
     "title": "Moduli"
    },
    {
     "file": "OI_25_09_torke_skupovi_recnici.html",
     "title": "Torke, skupovi i recnici"
    },
    {
     "file": "OI_25_10_naredbe_grananja.html",
     "title": "Naredbe grananja"
    },
    {
     "file": "OI_25_11_petlje.html",
     "title": "Petlje"
    },
    {
     "file": "OI_25_12_funkcije.html",
     "title": "Funkcije"
    },
    {
     "file": "OI_25_14_rad_sa_datotekama.html",
     "title": "Rad sa datotekama"
    },
    {
     "file": "OI_25_15_upravljanje_greskama.html",
     "title": "Upravljanje greskama"
    },
    {
     "file": "OI_25_16_klase.html",
     "title": "Klase"
    },
    {
     "file": "OI_26_01_Regularni_izrazi.html",
     "title": "Regularni izrazi"
    }
   ]
  },
  {
   "title": "Poslovno odlucivanje",
   "items": [
    {
     "file": "OI_25_17_NumPy.html",
     "title": "Uvod u NumPy"
    },
    {
     "file": "OI_25_18_Matplotlib.html",
     "title": "Matplotlib"
    },
    {
     "file": "OI_25_19_Simulacije.html",
     "title": "Monte Karlo simulacije"
    },
    {
     "file": "OI_25_20_Pandas.html",
     "title": "Pandas"
    },
    {
     "file": "OI_25_21_SciPy.html",
     "title": "Optimizacija: SciPy"
    }
   ]
  },
  {
   "title": "Masinsko ucenje",
   "items": [
    {
     "file": "ML_25_01_Uvod_1.html",
     "title": "Uvod"
    },
    {
     "file": "ML_25_02_Nadgledano_ucenje.html",
     "title": "Nadgledano ucenje"
    },
    {
     "file": "ML_25_03_Naivni_Bajes.html",
     "title": "Naivni Bajesovi klasifikatori"
    },
    {
     "file": "ML_25_04_KNN.html",
     "title": "K najblizih suseda"
    },
    {
     "file": "ML_25_05_Stabla_odlucivanja.html",
     "title": "Stabla odlucivanja"
    },
    {
     "file": "ML_25_06_Ansambl_metode.html",
     "title": "Ansambl metode"
    }
   ]
  }
 ]
};
