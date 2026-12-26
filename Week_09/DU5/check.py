"""DU5 · Dodané kontroly. Tento soubor ponech beze změny."""

import numpy as np
from du5 import (
    assemble_loop,
    assemble_vectorized,
    evolution_study,
    matrix_study,
    n_solve,
    reference_3x3,
    solve_step,
    solve_study,
    u0,
)
from numpy.testing import assert_allclose
from scipy import sparse

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
A3 = assemble_loop(3, 0.1)
assert_allclose(A3.toarray(), reference_3x3(0.1), rtol=1e-12)
assert isinstance(A3, sparse.csr_array), "Vrať řídké pole CSR."
assert_allclose(assemble_loop(1, 0.7).toarray(), [[1.0]], atol=1e-14)
print("OK")

# --- Kontrola ---
for n in (1, 2, 5, 8):
    assert_allclose(
        assemble_vectorized(n, 0.3).toarray(),
        assemble_loop(n, 0.3).toarray(),
        rtol=1e-12,
        atol=1e-15,
    )
assert_allclose(assemble_vectorized(3, 0.1).toarray(), reference_3x3(0.1), rtol=1e-12)
print("OK")

n, A = matrix_study()
# --- Kontrola ---
assert abs(A - A.T).max() < 1e-15, "Zkontroluj obousměrné příspěvky sousedů."
assert_allclose(A.sum(axis=1), 1.0, rtol=1e-12)
assert A.nnz == n * n + 4 * n * (n - 1), "Počet vazeb nebo diagonálních hodnot nesedí."
print("OK")

x, relative_residual = solve_study()
# --- Kontrola ---
assert x.shape == u0.shape, "Řešení má mít tvar vstupní mřížky."
assert relative_residual < 1e-10, "Zkontroluj řešení soustavy."
b_small = np.arange(9.0)
assert_allclose(
    solve_step(assemble_vectorized(3, 0.5), b_small),
    np.linalg.solve(reference_3x3(0.5), b_small),
    rtol=1e-10,
    atol=1e-12,
)
print("OK")

history = evolution_study()
# --- Kontrola ---
assert history.shape == (31, n_solve, n_solve), "Zahrň i vstupní stav."
assert_allclose(history.sum(axis=(1, 2)), u0.sum(), rtol=1e-10)
assert np.all(np.diff(history.max(axis=(1, 2))) <= 1e-12) and np.all(
    np.diff(history.min(axis=(1, 2))) >= -1e-12
), "Zkontroluj rozsah hodnot."
print("OK")
