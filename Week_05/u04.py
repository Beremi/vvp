"""4. 🚫 Transpozice a diagonála"""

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


a = np.zeros((3, 5))
t = a.T
A = np.arange(16.0).reshape(4, 4)
A1, A2 = A.copy(), A.copy()
predictions = {"t.base is a": None, "t.strides": None, "t.reshape(-1) sdílí": None, "diag": None}
raise NotImplementedError("TODO")

# --- Kontrola ---
try:
    d = np.diag(A.copy())
    d[0] = 100
    diag_truth = "změní A"
except ValueError:
    diag_truth = "chyba"
truth = {
    "t.base is a": t.base is a,
    "t.strides": t.strides,
    "t.reshape(-1) sdílí": np.shares_memory(a, t.reshape(-1)),
    "diag": diag_truth,
}
check_predictions(predictions, truth)
expected = A.copy()
expected[np.arange(4), np.arange(4)] = 100
np.testing.assert_array_equal(A1, expected, err_msg="A1: diagonála přes np.fill_diagonal")
np.testing.assert_array_equal(A2, expected, err_msg="A2: diagonála přes A2.flat[::krok]")
print("OK")
