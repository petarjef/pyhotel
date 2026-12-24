// Python (Pyodide) radi u Web Worker-u, pa STOP moze da ga ugasi a stranica ostaje živa.
const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.27.2/full/";
try {
  importScripts(PYODIDE + "pyodide.js");
} catch (e) {
  postMessage({ t: "fatal", s: "ne mogu da dohvatim Python sa interneta. Proveri vezu i probaj ponovo." });
}

let py = null;
let stdinLines = [];
let runId;   // stranica po njemu odbacuje ispis koda sa prethodnog ekrana
const SETUP = `
import os, sys, warnings

# Beskonacna petlja sa print-om bi zatrpala stranicu, pa se program sam zaustavlja (isto i LIMIT u lab.py).
# BaseException: "except Exception" u kodu igraca ne moze da ga uhvati.
MAX_LINES, MAX_CHARS = 5000, 100000

class _TooMuch(BaseException):
    pass

class _Out:
    lines = chars = 0
    stopped = False
    # bez baferovanja: print(end="") i prompt od input() izlaze odmah
    encoding = "utf-8"
    errors = "strict"
    def write(self, s):
        if self.stopped:
            raise _TooMuch
        count = s.count("\\n")
        self.lines += count
        self.chars += len(s)
        if self.lines > MAX_LINES or self.chars > MAX_CHARS:
            self.stopped = True
            s = s[:len(s) - max(0, self.chars - MAX_CHARS)]      # prikazi deo koji staje
            s = "\\n".join(s.split("\\n")[:MAX_LINES - self.lines + count])
            _emit(f"{s}\\n[Program je zaustavljen: previše ispisa. Granica je {MAX_LINES} redova ili {MAX_CHARS} znakova. Ako petlja nema kraj, ispravi je. Ako je tabela velika, ispiši deo, npr. df.head().]\\n")
            raise _TooMuch
        _emit(s)
        return len(s)
    def flush(self):
        pass
    def isatty(self):
        return False

_out = sys.stdout = sys.stderr = _Out()
os.environ["MPLBACKEND"] = "AGG"
warnings.filterwarnings("ignore", message=".*non-interactive.*")
# poruka "building the font cache" bi inace usla u ispis i CHECK bi odbio tacno resenje
import logging
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

import ast, traceback, types
_host = sys.modules["__main__"]   # cuva ovaj modul dok ga _run zamenjuje

def _run(src, keep=False):
    # kao Jupyter: poslednji izraz se ispisuje; greske bez internih frejmova
    # svako pokretanje dobija nov, prazan __main__, da promenljive iz proslog ne ostanu (isto kao CLEAR_VARS u lab.py)
    # keep=True (notebook): celije dele isti __main__, pa promenljive ostaju
    _out.lines = _out.chars = 0
    _out.stopped = False
    main = sys.modules["__main__"]
    if not keep or main is _host:
        main = sys.modules["__main__"] = types.ModuleType("__main__")
    _ns = main.__dict__
    try:
        tree = ast.parse(src, "<code>", "exec")
        last = None
        if tree.body and isinstance(tree.body[-1], ast.Expr):
            last = ast.Expression(tree.body.pop().value)
        exec(compile(tree, "<code>", "exec"), _ns)
        if last is not None:
            v = eval(compile(last, "<code>", "eval"), _ns)
            if v is not None:
                print(repr(v))
        return True
    except SystemExit:
        return True
    except _TooMuch:
        return False
    except BaseException as e:
        tb = e.__traceback__.tb_next if e.__traceback__ else None
        if isinstance(e, SyntaxError):
            tb = None
        sys.stderr.write("".join(traceback.format_exception(type(e), e, tb)))
        return False

def __grab_figs():
    import sys, io, base64
    if "matplotlib.pyplot" not in sys.modules:
        return []
    plt = sys.modules["matplotlib.pyplot"]
    out = []
    for n in plt.get_fignums():
        buf = io.BytesIO()
        plt.figure(n).savefig(buf, format="png", dpi=80, bbox_inches="tight")
        out.append(base64.b64encode(buf.getvalue()).decode())
    plt.close("all")
    return out
`;

async function init() {
  postMessage({ t: "status", s: "Ucitavam Python (prvi put traje par sekundi)..." });
  py = await loadPyodide({ indexURL: PYODIDE });
  py.globals.set("_emit", (s) => postMessage({ t: "out", id: runId, s }));
  py.setStdin({
    stdin: () => {
      if (!stdinLines.length) return undefined;       // EOFError u Pythonu
      const line = stdinLines.shift();
      postMessage({ t: "out", id: runId, s: line + "\n" });       // kao u terminalu, ispisi sta je uneto
      return line;
    },
  });
  py.runPython(SETUP);
  postMessage({ t: "ready" });
}
const ready = (typeof loadPyodide === "function" ? init() : Promise.reject("Pyodide nije ucitan")).catch((e) => postMessage({ t: "fatal", s: String(e) }));

function cleanTrace(msg) {
  // izbaci interne Pyodide frejmove, ostavi samo korisnikov kod
  return msg.replace(/ {2}File "\/lib\/python[^"]*_pyodide[^"]*"[^\n]*\n(?: {4}[^\n]*\n)*/g, "");
}

// CSV fajlovi sa stranice: nov ili zamenjen se upise pored koda, a uklonjen se obrise.
// Ovo su kopije u memoriji ovog radnika; original je u IndexedDB (csv u app.js).
const HOME = "/home/pyodide/";
const written = new Map();
async function syncFiles(files) {
  const names = new Set(files.map((f) => f.name));
  for (const name of [...written.keys()]) {
    if (names.has(name)) continue;
    written.delete(name);
    try { py.FS.unlink(HOME + name); } catch (_) {}   // kod ga je mozda vec obrisao
  }
  for (const f of files) {
    const id = f.size + "/" + f.lastModified;
    if (written.get(f.name) === id) continue;
    let data;
    try { data = await f.arrayBuffer(); }
    catch (_) { throw new Error(`Fajl ${f.name} je u međuvremenu promenjen ili obrisan na računaru. Dodaj ga ponovo.`); }
    py.FS.writeFile(HOME + f.name, new Uint8Array(data));
    written.set(f.name, id);
  }
}

// pokretanja idu jedno za drugim, i kad novo stigne dok se za prethodno ucitavaju biblioteke
let last = Promise.resolve();
onmessage = (e) => { if (e.data.t === "run") last = last.then(() => runCode(e.data)); };

async function runCode(m) {
  await ready;
  if (!py) {
    postMessage({ t: "fatal", s: "Python se nije ucitao. Proveri internet vezu, osvezi stranicu i probaj ponovo." });
    return;
  }
  stdinLines = m.stdin || [];
  runId = m.id;
  let ok = false;
  try {
    await syncFiles(m.files || []);
    await py.loadPackagesFromImports(m.code, {
      messageCallback: (s) => postMessage({ t: "status", s }),
      errorCallback: (s) => postMessage({ t: "status", s }),
    });
    postMessage({ t: "status", s: "Radi..." });
    ok = py.globals.get("_run")(m.code, !!m.keep);
  } catch (err) {
    postMessage({ t: "out", id: runId, s: cleanTrace(String(err.message || err)) + "\n" });
  }
  try {
    const figs = py.globals.get("__grab_figs")().toJs();
    if (figs.length) postMessage({ t: "figs", id: runId, figs });
  } catch (_) {}
  postMessage({ t: "done", id: runId, ok });
}
