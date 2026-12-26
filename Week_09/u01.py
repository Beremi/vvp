"""1. 🚫 Předpověz tvar"""

import numpy as np
from scipy import sparse

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

predictions = {"matmul": None, "multiply": None, "nnz": None, "bytes": None}
raise NotImplementedError("TODO")

# --- Kontrola ---
A = sparse.diags_array([-1.0, 2.0, -1.0], offsets=[-1, 0, 1], shape=(4, 4), format="csr")
v = np.ones(4)
truth = {
    "matmul": (A @ v).shape,
    "multiply": (A * v).shape,
    "nnz": A.nnz,
    "bytes": A.toarray().nbytes,
}
wrong = [key for key in truth if predictions[key] != truth[key]]
assert not wrong, f"Zkontroluj předpovědi: {wrong}."
print("OK")
