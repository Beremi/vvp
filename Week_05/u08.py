"""8. 🚫 Poloha maxima ve 2-D"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

R = np.random.default_rng(42).random((6, 7))
pos = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
assert len(pos) == 2, "pos má být dvojice indexů"
assert R[pos] == R.max(), "Na pozici pos není maximum."
print("OK")
