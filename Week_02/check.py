"""Kontroly pro factorial.py. Tento soubor ponech beze změny."""

import math

from factorial import factorial_iter, factorial_rec

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
for n in range(21):
    assert factorial_iter(n) == math.factorial(n), f"factorial_iter({n}) nesedí (0! = 1?)."
    assert factorial_rec(n) == math.factorial(n), f"factorial_rec({n}) nesedí (základní případ?)."
for func in [factorial_iter, factorial_rec]:
    try:
        func(-1)
    except ValueError:
        pass
    else:
        raise AssertionError(f"{func.__name__}(-1) má vyvolat ValueError.")
print("OK")
