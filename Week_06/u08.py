"""8. 🚫 `(n,)` vs `(n, 1)`"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


# Volitelná pomůcka k odhadu tvarů před výpočtem.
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


rng = np.random.default_rng(42)
measured = rng.random((50, 1))
model = measured.ravel() + rng.normal(0.0, 0.05, size=50)


def mae_naive(a, b):
    """Střední absolutní chyba (bez kontroly tvarů)."""
    return np.mean(np.abs(a - b))


print("naivní MAE:", mae_naive(measured, model))


def mae_fixed(a, b):
    """Střední absolutní chyba; obě pole musí mít stejný tvar."""
    raise NotImplementedError("TODO")


mae_correct = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
reference = sum(abs(float(t) - float(h)) for t, h in zip(measured.ravel(), model, strict=True)) / 50
np.testing.assert_allclose(
    mae_correct, reference, rtol=1e-12, err_msg="MAE nesedí s výpočtem v cyklu."
)
try:
    mae_fixed(measured, model)
except AssertionError:
    pass
else:
    raise AssertionError("mae_fixed má pro různé tvary skončit AssertionError.")
print("OK")
