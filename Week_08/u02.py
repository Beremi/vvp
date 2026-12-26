"""2. 🧑‍🏫 Řešení a tolerance"""

import numpy as np
from numpy.testing import assert_allclose
from scipy import integrate

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

lam = 0.1
t_eval = np.linspace(0, 100, 201)
raise NotImplementedError("TODO")

# --- Kontrola ---
assert sol_decay.success
assert_allclose(sol_decay.t, t_eval)
assert_allclose(
    sol_decay.y[0],
    np.exp(-lam * t_eval),
    rtol=1e-5,
    err_msg="S rtol=1e-8 má být relativní chyba pod 1e-5.",
)
print("OK")
