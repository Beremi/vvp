"""12. 🚫 Vandermonde vs `Polynomial.fit`"""

import numpy as np
from numpy.polynomial import Polynomial

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

rng = np.random.default_rng(42)
x = np.linspace(0, 1000, 200)
y = np.sin(x / 150) + rng.normal(0.0, 0.01, size=x.size)
res_raw = res_fit = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
assert res_fit <= res_raw, "Polynomial.fit má dát menší (nebo stejné) reziduum."
assert res_fit < 0.2, "Reziduum Polynomial.fit je podezřele velké (šum má σ = 0.01, 200 bodů)."
print("OK")
