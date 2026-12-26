"""9. 🚫 `+=` a datový typ"""

import numpy as np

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


predictions = {"a += 0.5": None, "a = a + 0.5": None}
raise NotImplementedError("TODO")

# --- Kontrola ---
truth = {}
a = np.arange(3)
try:
    a += 0.5
    truth["a += 0.5"] = a.dtype
except TypeError:
    truth["a += 0.5"] = "chyba"
a = np.arange(3)
a = a + 0.5
truth["a = a + 0.5"] = a.dtype
check_predictions(predictions, truth)
