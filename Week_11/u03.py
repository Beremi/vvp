"""3. 🚫 `grad` jako orákulum pro ruční derivaci"""

import os

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

os.environ["JAX_PLATFORMS"] = "cpu"
import jax
import jax.numpy as jnp
import numpy as np
from numpy.testing import assert_allclose

jax.config.update("jax_enable_x64", True)


def g(x):
    return jnp.exp(jnp.sin(x)) / (1 + x**2)


X_TEST = jnp.array([-2.0, -0.5, 0.0, 0.8, 1.7, 3.0])


def dg_hand(x):
    raise NotImplementedError("TODO")


dg_ad = fd_errors = best_h = None
raise NotImplementedError("TODO")

# --- Kontrola ---
assert_allclose(
    dg_hand(X_TEST),
    jax.vmap(dg_ad)(X_TEST),
    rtol=1e-13,
    atol=1e-15,
    err_msg="Ruční derivace nesouhlasí s jax.grad – zkontroluj pravidlo pro podíl a řetízek.",
)
assert len(fd_errors) == 10 and 1e-6 <= best_h <= 1e-4, (
    f"Nejlepší krok {best_h:.0e} je mimo [1e-6, 1e-4]."
)
assert 1e-14 < min(fd_errors) < 1e-9, f"Nejmenší chyba diference {min(fd_errors):.1e} je podezřelá."
print(f"OK: ruční derivace = grad; nejlepší h = {best_h:.0e}, chyba diference {min(fd_errors):.1e}")
