"""1. 🚫 Odhadni výstup"""

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

predictions = {"a": "", "b": "", "c": "", "d": "", "e": "", "f": ""}
raise NotImplementedError("TODO")


# --- Kontrola ---
def outcome(setup, expr):
    # vrátí repr výsledku, nebo jméno výjimky
    namespace = {}
    exec(setup, namespace)
    try:
        return repr(eval(expr, namespace))
    except Exception as exc:  # chceme zachytit cokoli a ukázat jméno
        return type(exc).__name__


cases = {
    "a": ("g = (x * x for x in range(3)); list(g)", "list(g)"),
    "b": ("", "all([])"),
    "c": ("", "list(zip([1, 2, 3], 'ab'))"),
    "d": ("", "sorted('bca')"),
    "e": ("", "{x % 3 for x in range(10)}"),
    "f": ("", "next(iter([]))"),
}


def normalize(s):
    return s.replace(" ", "").replace('"', "'")


wrong = [k for k, (s, e) in cases.items() if normalize(predictions[k]) != normalize(outcome(s, e))]
assert not wrong, f"Tyto odhady nesedí: {wrong}. Spusť si je a přečti vysvětlení níže."
print("OK")
