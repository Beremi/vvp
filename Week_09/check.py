"""Kontroly pro chain.py. Tento soubor ponech beze změny."""

import numpy as np
from chain import chain_matrix
from numpy.testing import assert_allclose

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
assert_allclose(
    chain_matrix(3).toarray(), [[1.0, -1.0, 0.0], [-1.0, 2.0, -1.0], [0.0, -1.0, 1.0]], atol=1e-14
)
assert_allclose(chain_matrix(1).toarray(), [[0.0]], atol=1e-14)
assert_allclose(chain_matrix(8) @ np.ones(8), 0, atol=1e-14)
print("OK")
