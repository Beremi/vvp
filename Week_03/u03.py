"""3. 🚫 Druhá derivace a nejlepší krok"""

import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def d2_central(f, x, h):
    raise NotImplementedError("TODO")


best_k2 = None  # k s nejmenší chybou druhé derivace
raise NotImplementedError("TODO")

# --- Kontrola ---
assert isinstance(best_k2, int), "Ulož do best_k2 celé číslo."
assert 1e-5 <= 10.0**-best_k2 <= 1e-3, f"Nejlepší h = 1e-{best_k2} je mimo [1e-5, 1e-3]."
assert abs(d2_central(lambda t: t**2, 3.0, 1e-3) - 2.0) < 1e-6, "Pro f = x² má vyjít 2."
print("OK")
