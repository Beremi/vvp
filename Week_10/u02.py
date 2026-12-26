"""2. 🚫 Kontrola z primitivní funkce"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def integrate_quadratic(n):
    raise NotImplementedError("TODO")


errors = None
raise NotImplementedError("TODO")

# --- Kontrola ---
# Pro x² vyjde chyba lichoběžníku přesně h²/6; očekávání nevolá naši funkci.
np.testing.assert_allclose(
    errors,
    [1 / 600, 1 / 2400],
    rtol=1e-11,
    err_msg="Porovnej s integrálem 1/3 a zkontroluj počet uzlů.",
)
np.testing.assert_allclose(errors[0] / errors[1], 4.0, rtol=1e-11)
print("OK")
