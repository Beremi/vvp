"""6. 🚫 Sémantika floatů"""

import warnings

import numpy as np  # noqa: F401 – výrazy v tabulce používají np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def check_predictions(predictions, truth):
    """Porovná odhady se skutečností; vypíše, které položky nesedí (správnou odpověď neprozradí)."""
    missing = [k for k in truth if predictions.get(k) is None]
    wrong = [k for k in truth if k not in missing and str(predictions[k]).strip() != str(truth[k])]
    for k in truth:
        status = "chybí" if k in missing else ("špatně" if k in wrong else "ok")
        print(f"{status:7} {k}")
    assert not missing, f"Nevyplněné položky: {missing}"
    assert not wrong, f"Špatně odhadnuto: {wrong}. Rozmysli si je znovu, pak si přečti vysvětlení."
    print("OK")


predictions = {
    "np.nan == np.nan": None,
    "0.3 == 3 * 0.1": None,
    "np.array(0) / 0": None,
    "np.array(0) // 0": None,
    "np.array([np.nan]).astype(int)": None,
    "np.inf - np.inf": None,
}
raise NotImplementedError("TODO")


# --- Kontrola ---
def outcome(expr):
    """Výsledek výrazu tak, jak ho vypíše print, a příznak varování."""
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        value = eval(expr)
    text = "nedefinováno" if "astype(int)" in expr else str(value)
    return text + (" + varování" if caught else "")


check_predictions(predictions, {expr: outcome(expr) for expr in predictions})
