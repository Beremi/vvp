"""4. 🚫 Soustava a reziduum"""

import time

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

rng = np.random.default_rng(42)
n = 1000
M = rng.random((n, n))
b = rng.random(n)
A = x = rel_res = t_solve = t_inv = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
np.testing.assert_allclose(A, A.T, err_msg="A má být symetrická")
assert rel_res < 1e-12, f"Relativní reziduum {rel_res:.1e} je příliš velké."
np.testing.assert_allclose(A @ x, b, rtol=1e-10)
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
assert t_solve > 0 and t_inv > 0, "Ulož obě měřené doby (v sekundách)."
print("OK")
