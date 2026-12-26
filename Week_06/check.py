"""Kontroly pro reductions.py. Tento soubor ponech beze změny."""

import numpy as np
from reductions import summarize

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

rng = np.random.default_rng(42)
X = rng.normal(size=(6, 4))
s = rng.integers(0, 10, size=12).astype(float)

row_argmax, col_mean, col_std, running_mean, steps = summarize(X, s)

# --- Kontrola ---
np.testing.assert_array_equal(row_argmax, [max(range(4), key=lambda j: X[i, j]) for i in range(6)])
np.testing.assert_allclose(col_mean, [sum(X[:, j]) / 6 for j in range(4)], rtol=1e-12)
np.testing.assert_allclose(
    col_std,
    [np.sqrt(sum((X[:, j] - X[:, j].mean()) ** 2) / 5) for j in range(4)],
    rtol=1e-12,
    err_msg="col_std: výběrová odchylka dělí n - 1 (ddof=1)",
)
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
np.testing.assert_allclose(running_mean, [s[: k + 1].mean() for k in range(s.size)], rtol=1e-12)
np.testing.assert_allclose(steps, [s[k + 1] - s[k] for k in range(s.size - 1)])
print("OK")
