"""Kontroly pro normalize.py. Tento soubor ponech beze změny."""

import numpy as np
from normalize import input_unchanged, normalize, normalize_fixed

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
assert not input_unchanged(normalize, np.array([3.0, 7.0, 5.0, 11.0])), (
    "Tvá kontrola má chybu v normalize odhalit."
)
assert input_unchanged(normalize_fixed, np.array([3.0, 7.0, 5.0, 11.0])), (
    "normalize_fixed nesmí měnit vstup."
)
np.testing.assert_allclose(normalize_fixed(np.array([3.0, 7.0, 5.0, 11.0])), [0.0, 0.5, 0.25, 1.0])
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
np.testing.assert_allclose(
    normalize_fixed(np.array([2, 4, 6])), [0.0, 0.5, 1.0], err_msg="Má fungovat i pro celá čísla."
)
print("OK")
