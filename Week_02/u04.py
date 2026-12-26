"""4. 🚫 Krácení v tabulce"""

import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

predicted_k = None  # tvůj odhad PŘED spuštěním


def naive(x):
    """(1 - cos x) / x² přímo podle vzorce."""
    raise NotImplementedError("TODO")


def stable(x):
    """Totéž přes identitu 1 - cos x = 2 sin²(x/2)."""
    raise NotImplementedError("TODO")


first_bad_k = None
raise NotImplementedError("TODO")
print("first_bad_k =", first_bad_k)

# --- Kontrola ---
assert math.isclose(stable(1e-08), 0.5, abs_tol=1e-12), "stable(1e-8) má být 0.5 s přesností 1e-12."
assert math.isclose(naive(0.1), (1 - math.cos(0.1)) / 0.01), (
    "naive(x) má počítat přímo (1 - cos x) / x²."
)
truth = next(k for k in range(1, 10) if abs(naive(10.0 ** (-k)) - 0.5) > 0.005)
assert first_bad_k == truth, (
    f"first_bad_k = {first_bad_k} nesedí s tabulkou: hledáš první k s chybou nad 1 %."
)
print("OK")
