"""Boje za Python kod u editorima (Code Lab, zadaci, notebook, kviz). Iste boje i pravila su u docs/app.js."""

import keyword
import re

from PySide6.QtGui import QColor, QSyntaxHighlighter, QTextCharFormat

COLORS = {"kw": "#ffd43b", "str": "#9be28f", "num": "#ffab7a", "com": "#8296b3", "fn": "#7cc7ff"}

BUILTINS = set(
    "abs all any bool dict enumerate filter float format input int isinstance len list map max min "
    "open print range reversed round set sorted str sum super tuple type zip".split())

TOKEN = re.compile(
    r"""(?P<com>\#.*)
      | (?P<str>[rbfuRBFU]{0,2}(?:(?P<triple>\"{3}|'{3})|"(?:\\.|[^"\\])*"?|'(?:\\.|[^'\\])*'?))
      | (?P<num>\b\d[\w.]*)
      | (?P<word>[^\W\d]\w*)""", re.X)


def _format(color):
    f = QTextCharFormat()
    f.setForeground(QColor(color))
    return f


class PythonHighlighter(QSyntaxHighlighter):
    """Boji red po red. Stanje bloka pamti da li je otvoren string sa tri navodnika."""
    STATES = {1: '"""', 2: "'''"}

    def __init__(self, document):
        super().__init__(document)
        self.formats = {k: _format(c) for k, c in COLORS.items()}

    def highlightBlock(self, text):
        self.setCurrentBlockState(0)
        pos = 0
        if self.previousBlockState() in self.STATES:
            pos = self._triple(text, 0, 0, self.previousBlockState())
        prev = ""
        while m := TOKEN.search(text, pos):
            pos, kind, word = m.end(), m.lastgroup, m.group()
            if m.group("triple"):
                pos = self._triple(text, m.start(), m.end(), 1 if m.group("triple") == '"""' else 2)
                continue
            if m.group("str"):
                kind = "str"
            elif kind == "word":
                kind = ("kw" if word in keyword.kwlist
                        else "fn" if word in BUILTINS or prev in ("def", "class") else None)
                prev = word
            if kind:
                self.setFormat(m.start(), m.end() - m.start(), self.formats[kind])

    def _triple(self, text, start, search_from, state):
        """Boji string sa tri navodnika do kraja (ili do kraja reda) i vraca gde se nastavlja."""
        end = text.find(self.STATES[state], search_from)
        if end < 0:
            self.setCurrentBlockState(state)
            end = len(text)
        else:
            end += 3
        self.setFormat(start, end - start, self.formats["str"])
        return end
