"""1. 🚫 Odhadni výstup"""

import contextlib
import io

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

predictions = {
    "a": "", "b": "", "c": "", "d": "", "e": "",
    "f": "", "g": "", "h": "", "i": "", "j": "",
}  # fmt: skip
raise NotImplementedError("TODO")
print(predictions)

# úryvky z tabulky a pomocná funkce pro kontrolu
SNIPPETS = {
    "a": "a = [1, 2]; b = a; b.append(3); print(a)",
    "b": "a = [1]; b = a; a += [1]; print(b)",
    "c": "t = (1, [2]); t[1].append(3); print(t)",
    "d": "a = [1, 2, 3]; s = a[:]; s[0] = 9; print(a)",
    "e": "print(type({}))",
    "f": "d = {(1, [2]): 1}; print(d)",
    "g": "print(0.1 + 0.2 == 0.3)",
    "h": "print(-7 // 2, -7 % 2)",
    "i": "print(round(0.5), round(1.5))",
    "j": "print(2**53 + 1 == 2**53, 2.0**53 + 1 == 2.0**53)",
}


def run_snippet(code):
    """Spustí úryvek a vrátí, co vypsal, případně název výjimky."""
    buffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(buffer):
            exec(code, {})
    except Exception as exc:
        return type(exc).__name__
    return buffer.getvalue().strip()


# --- Kontrola ---
wrong = [
    k
    for k, code in SNIPPETS.items()
    if predictions[k].replace(" ", "") != run_snippet(code).replace(" ", "")
]
assert not wrong, (
    f"Tyto předpovědi nesedí: {', '.join(wrong)}. Rozmysli je znovu, pak čti vysvětlení."
)
print("OK")
