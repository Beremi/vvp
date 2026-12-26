"""12. 🚫 Řada pro $e$"""

import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def e_series(eps):
    raise NotImplementedError("TODO")


raise NotImplementedError("TODO")

# --- Kontrola ---
value, n_terms = e_series(1e-16)
assert math.isclose(value, math.e, rel_tol=1e-15), (
    "Součet se liší od math.e víc než o 1e-15 relativně."
)
assert e_series(1e-6)[1] == 10, "Pro eps = 1e-6 se sečte 10 členů (1/0! až 1/9!)."
print("OK")
