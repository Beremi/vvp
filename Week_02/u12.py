"""12. 🚫 Hornerovo schéma"""

import math
import random
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

rng = random.Random(42)
coeffs_random = [rng.uniform(-1, 1) for _ in range(21)]
coeffs_binomial = [float(math.comb(20, k) * (-1) ** (20 - k)) for k in range(21)]  # (x - 1)^20


def naive_polyval(coeffs, x):
    """Naivně: součet c_k * x**k."""
    return sum(c * x**k for k, c in enumerate(coeffs))


def exact_polyval(coeffs, x):
    """Přesná hodnota polynomu ve zlomcích (orákulum)."""
    return sum(Fraction(c) * Fraction(x) ** k for k, c in enumerate(coeffs))


def polyval(coeffs, x):
    """Hodnota polynomu s koeficienty coeffs (od c_0) v bodě x, Hornerovým schématem."""
    raise NotImplementedError("TODO")


print(polyval([1, 2, 3], 2))  # 1 + 2·2 + 3·4 = 17

# --- Kontrola ---
assert polyval([1, 2, 3], 2) == 17, "polyval([1, 2, 3], 2) má být 1 + 2·2 + 3·4 = 17."
for coeffs, x in [(coeffs_random, 1000.0), (coeffs_binomial, 1.01)]:
    exact = exact_polyval(coeffs, x)
    for func in [polyval, naive_polyval]:
        value = func(coeffs, x)
        rel_err = abs(Fraction(value) - exact) / abs(exact)
        print(f"x = {x:7}  {func.__name__:14} {value: .6e}  relativní chyba {float(rel_err):.1e}")
exact_random = exact_polyval(coeffs_random, 1000.0)
assert abs(Fraction(polyval(coeffs_random, 1000.0)) - exact_random) < 1e-13 * abs(exact_random), (
    "Pro náhodné koeficienty a x = 1000 má být Horner přesný na ~1e-15 relativně."
)
print("OK")
