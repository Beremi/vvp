"""1. 🚫 Integrál se známou hodnotou"""

import numpy as np
from numpy.testing import assert_allclose
from scipy import integrate

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

raise NotImplementedError("TODO")

# --- Kontrola ---
assert_allclose(value, 1 / 3, rtol=1e-12)
assert abs(from_samples - 1 / 3) < 1e-3, "Na dané síti čekáme chybu pod 0,001."
print("OK")
