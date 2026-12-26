"""1. 🤝 Vektorizuj"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def cauchy_loop(x, y):
    """Referenční Cauchyho matice."""
    return np.array([[1.0 / (xi - yj) for yj in y] for xi in x])


def to_polar_loop(P):
    """Referenční převod na polární souřadnice (r, φ)."""
    return np.array([[np.hypot(px, py), np.arctan2(py, px)] for px, py in P])


def standardize_loop(X):
    """Referenční standardizace sloupců."""
    Z = np.empty_like(X, dtype=np.float64)
    for j in range(X.shape[1]):
        col = X[:, j]
        Z[:, j] = (col - col.mean()) / col.std()
    return Z


def cauchy(x, y):
    """C[i, j] = 1 / (x[i] - y[j]) bez cyklů."""
    raise NotImplementedError("TODO")


def to_polar(P):
    """Polární souřadnice (r, φ) bodů P tvaru (n, 2) bez cyklů."""
    raise NotImplementedError("TODO")


def standardize(X):
    """Sloupce X posunuté na průměr 0 a vydělené směrodatnou odchylkou."""
    raise NotImplementedError("TODO")


def outer(a, b):
    """Vnější součin a[i] * b[j] přes broadcasting."""
    raise NotImplementedError("TODO")


# --- Kontrola ---
rng = np.random.default_rng(42)
x, y = rng.random(7) + 2, rng.random(5)
np.testing.assert_allclose(cauchy(x, y), cauchy_loop(x, y), rtol=1e-12, err_msg="(a) Cauchy")
Q = rng.normal(size=(50, 2))
np.testing.assert_allclose(
    to_polar(Q), to_polar_loop(Q), rtol=1e-12, err_msg="(b) polární souřadnice"
)
X = rng.normal([1.0, 50.0, -3.0], [2.0, 10.0, 0.5], size=(100, 3))
np.testing.assert_allclose(
    standardize(X), standardize_loop(X), rtol=1e-12, atol=1e-14, err_msg="(c) standardizace"
)
a, b = rng.random(4), rng.random(6)
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
np.testing.assert_allclose(outer(a, b), np.outer(a, b), rtol=1e-15, err_msg="(d) vnější součin")
print("OK")
