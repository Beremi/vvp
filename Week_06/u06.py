"""6. 🚫 SVD správně"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

A = np.random.default_rng(42).normal(size=(8, 5))
U = S = Vh = A_rec = rank_k_errors = wrong_ok = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
np.testing.assert_allclose(A_rec, A, atol=1e-12, err_msg="Rekonstrukce: třetí výstup svd je už Vh.")
tail = np.array([np.sqrt((S[k:] ** 2).sum()) for k in range(1, 6)])
np.testing.assert_allclose(
    rank_k_errors, tail, rtol=1e-10, atol=1e-12, err_msg="chyba aproximace hodnosti k"
)
assert not wrong_ok, "Rekonstrukce s Vh.T nemá projít – proč?"
print("OK")
