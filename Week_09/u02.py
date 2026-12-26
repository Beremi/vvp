"""2. 🧑‍🏫 COO a opakované pozice"""

import numpy as np
from numpy.testing import assert_allclose
from scipy import sparse

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

row, col = [0, 0, 1, 2, 2], [0, 0, 1, 0, 2]
data = [1.0, 2.0, 4.0, -1.0, 5.0]
raise NotImplementedError("TODO")

# --- Kontrola ---
assert_allclose(C.toarray(), [[3.0, 0.0, 0.0], [0.0, 4.0, 0.0], [-1.0, 0.0, 5.0]], atol=1e-14)
assert_allclose(C @ np.array([1.0, 2.0, 3.0]), [3.0, 8.0, 14.0], atol=1e-14)
print("OK")
