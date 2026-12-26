"""1. 🚫 Kolik paměti"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

gb = ...  # {"float64": velikost v GB, "float32": ..., "complex128": ...}
fits = ...  # {"float64": True/False, ...}
small = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
assert set(gb) == {"float64", "float32", "complex128"}, "Klíče slovníku gb mají být jména tří typů."
np.testing.assert_allclose(
    [gb["float64"], gb["float32"], gb["complex128"]],
    [3.2, 1.6, 6.4],
    rtol=1e-12,
    err_msg="Velikost = počet prvků × itemsize; 1 GB = 1e9 B.",
)
assert fits == {"float64": True, "float32": True, "complex128": True}, "Porovnej velikosti s 8 GB."
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
assert small.shape == (2000, 2000) and small.nbytes == 2000 * 2000 * 8, "small: 2000 × 2000 float64"
print("OK")
