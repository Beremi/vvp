"""Kontroly pro decay.py. Tento soubor ponech beze změny."""

import numpy as np
from decay import solve_decay
from numpy.testing import assert_allclose

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

sol_half, half_time = solve_decay()

# --- Kontrola ---
assert_allclose(half_time, np.log(2) / 0.1, rtol=1e-7)
assert_allclose(sol_half.y[0, -1], 0.5, atol=1e-9)
print("OK")
