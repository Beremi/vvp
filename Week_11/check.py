"""Kontroly pro moments.py. Tento soubor ponech beze změny."""

import numpy as np
import workload
from moments import fast_moments
from numpy.testing import assert_allclose

from vvp.bench import bench

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
# Vzdálenost prvních dvou bodů je 0.05, třetí je izolovaný.
known = [[0.0, 0.0, 0.0], [0.05, 0.0, 0.0], [5.0, 5.0, 5.0]]
expected = np.array([[1.0, 0.05, 0.0], [1.0, 0.05, 0.0], [0.0, 0.0, 0.0]])
result = fast_moments(known, 0.1)
assert isinstance(result, np.ndarray) and result.shape == (3, 3) and result.dtype == np.float64, (
    "Vrať pole float64 tvaru (n, 3)."
)
assert_allclose(
    result,
    expected,
    rtol=1e-10,
    atol=1e-12,
    err_msg="Nesouhlasí známé vzdálenosti nebo izolovaný bod.",
)
assert not np.shares_memory(result, fast_moments(known, 0.1)), "Každé volání má vracet nové pole."
print("OK")

# --- Kontrola ---
check_rng = np.random.default_rng(42)
for n, radius in ((1, 0.1), (2, 2.0), (50, 0.3), (400, 0.1)):
    points = check_rng.random((n, 3))
    result = fast_moments(points, radius)
    assert result.shape == (n, 3) and result.dtype == np.float64, "Zkontroluj tvar a dtype."
    assert_allclose(result, workload.slow_moments(points, radius), rtol=1e-10, atol=1e-12)
# Přesně na hranici se soused nepočítá; shodný jiný bod se naopak počítá.
edge = [[0.0, 0.0, 0.0], [0.5, 0.0, 0.0], [0.0, 0.0, 0.0]]
assert_allclose(
    fast_moments(edge, 0.5),
    [[1.0, 0.0, 0.0], [0.0, 0.0, 0.0], [1.0, 0.0, 0.0]],
    rtol=1e-10,
    atol=1e-12,
)
print("OK")

rng = np.random.default_rng(42)

P_task = rng.random((2000, 3))
ref_task = workload.slow_moments(P_task, 0.1)
t_slow = bench(workload.slow_moments, P_task, 0.1, repeat=3)
print(f"reference, n = 2000: {t_slow:.3f} s")

# --- Kontrola ---
assert_allclose(
    fast_moments(P_task, 0.1),
    ref_task,
    rtol=1e-10,
    atol=1e-12,
    err_msg="Výsledek se liší od reference.",
)
t_fast = bench(fast_moments, P_task, 0.1, repeat=3)
speedup_task = t_slow / t_fast
print(f"n = 2000: reference {t_slow:.3f} s, po kroku {t_fast:.4f} s, zrychlení {speedup_task:.1f}×")
assert speedup_task >= 10, "Cíl je aspoň 10×; zkontroluj profil, zahřátí a stejná data."
print("OK")
