"""2. 🚫 Histogram součtů dvou kostek"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

rng = np.random.default_rng(42)
N = 100_000
counts_bincount = counts_at = expected = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
np.testing.assert_array_equal(
    counts_bincount, counts_at, err_msg="bincount a add.at musí dát totéž"
)
assert counts_bincount.shape == (13,) and counts_bincount.sum() == N, "13 četností, dohromady N"
assert counts_bincount[:2].sum() == 0, "Součet dvou kostek nemůže být 0 ani 1 – hází kostka 1–6?"
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
np.testing.assert_allclose(expected.sum(), N, err_msg="Očekávané četnosti mají dát dohromady N.")
sigma = np.sqrt(np.maximum(expected, 1.0))
assert np.all(np.abs(counts_bincount - expected) < 5 * sigma), "Četnosti se liší víc než o 5σ."
print("OK")
