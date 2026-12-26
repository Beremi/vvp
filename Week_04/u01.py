"""1. 🚫 Odhadni výstup"""

import contextlib
import io

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

predictions = {"1": "", "2": "", "3": "", "4": "", "5": "", "6": "", "7": "", "8": "", "9": ""}
raise NotImplementedError("TODO")

SNIPPETS = {
    "1": "def foo():\n    global x\n    x = 20\n\nx = 10\nprint(x)\nfoo()\nprint(x)",
    "2": "def foo():\n    y = 30\n    print(y)\n\ny = 20\nfoo()\nprint(y)",
    "3": "def foo1():\n    def foo2():\n        nonlocal z\n        z = 100\n    z = 50\n    print(z)\n    foo2()\n    print(z)\n\nfoo1()",
    "4": "x = 1\ndef foo1():\n    x = 2\n    def foo2():\n        global x\n        x = 3\n    print(x)\n    foo2()\n    print(x)\n\nfoo1()\nprint(x)",
    "5": "def foo1(a):\n    a = 40\n    print(a)\n\na = 30\nfoo1(a)\nprint(a)",
    "6": "def funkce():\n    x = 10\n\nx = 5\nprint(x)\nfunkce()\nprint(x)",
    "7": "x = 5\n\ndef vnejsi_funkce():\n    x = 10\n\n    def vnitrni_funkce():\n        print(x)\n\n    vnitrni_funkce()\n\nvnejsi_funkce()",
    "8": "x = 10\n\ndef funkce():\n    x += 1\n\nfunkce()\nprint(x)",
    "9": "x = 1\ndef foo4():\n    global x\n    x = 2\n    def vnitrni():\n        nonlocal x\n        x = 3\n    print(x)\n    vnitrni()\n    print(x)\n\nprint(x)\nfoo4()\nprint(x)",
}


# --- Kontrola ---
def run_snippet(src):
    # spustí úryvek v čerstvém prostoru jmen; vrátí výpis (+ jméno výjimky)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(src, "<úryvek>", "exec"), {})
    except Exception as exc:  # zachytíme i SyntaxError z compile()
        return " ".join(buf.getvalue().split() + [type(exc).__name__])
    return " ".join(buf.getvalue().split())


wrong = [k for k, src in SNIPPETS.items() if " ".join(predictions[k].split()) != run_snippet(src)]
assert not wrong, f"Tyto odhady nesedí: {wrong}. Spusť si je jednotlivě a přečti vysvětlení."
print("OK")
