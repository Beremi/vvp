"""5. 🧑‍🏫 Euler: co udělá menší krok"""

import numpy as np
from numpy.testing import assert_allclose

from vvp.verify import observed_order

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def euler_decay(n):
    raise NotImplementedError("TODO")


raise NotImplementedError("TODO")

# --- Kontrola ---
assert_allclose(euler_decay(20), (1 - 1 / 20) ** 20, rtol=1e-12)
assert np.all(np.diff(errors) < 0), "Při půlení kroku má zde chyba klesat."
print("OK")
