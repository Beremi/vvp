"""Viditelné testy k úloze 1 v 11_ukoly: `fast_moments(points, r=0.1)` v `moments.py` (složka týdne).

Kontrakt:

- vstup: body tvaru `(n, 3)` (pole nebo seznam seznamů), poloměr `r`;
- výstup: pole float64 tvaru `(n, 3)` s řádky (počet sousedů ve vzdálenosti < r,
  průměrná vzdálenost, směrodatná odchylka vzdáleností); bod bez sousedů má (0, 0, 0);
- shoda s referencí `workload.slow_moments` (rtol 1e-10, atol 1e-12);
- aspoň 10× rychlejší než reference pro n = 2000.

Testy agent nesmí měnit. Spuštění ze složky týdne: `uv run pytest -q test_moments.py`
(nebo `python -m pytest -q test_moments.py`). Modul se hledá ve složce týdne, pak v `tmp/`.
"""

import sys
import time
from pathlib import Path

import numpy as np
import pytest

WEEK = Path(__file__).resolve().parent
for path in (WEEK / "tmp", WEEK):  # složka týdne skončí v sys.path první
    sys.path.insert(0, str(path))

from workload import slow_moments  # noqa: E402

moments = pytest.importorskip("moments", reason="moments.py zatím neexistuje (úloha 1)")

rng = np.random.default_rng(42)


@pytest.mark.parametrize(("n", "r"), [(1, 0.1), (2, 2.0), (50, 0.3), (400, 0.1)])
def test_matches_reference(n, r):
    points = rng.random((n, 3))
    result = moments.fast_moments(points, r)
    assert isinstance(result, np.ndarray) and result.shape == (n, 3), "Čekám pole tvaru (n, 3)."
    np.testing.assert_allclose(
        result, slow_moments(points, r), rtol=1e-10, atol=1e-12, err_msg="Liší se od reference."
    )


def test_list_input_and_isolated_points():
    points = [[0.0, 0.0, 0.0], [0.05, 0.0, 0.0], [5.0, 5.0, 5.0]]
    result = moments.fast_moments(points, 0.1)
    np.testing.assert_allclose(result, slow_moments(points, 0.1), rtol=1e-10, atol=1e-12)
    np.testing.assert_array_equal(result[2], [0.0, 0.0, 0.0])


def test_speedup_at_least_10x():
    points = rng.random((2000, 3))
    t0 = time.perf_counter()
    reference = slow_moments(points, 0.1)
    t_slow = time.perf_counter() - t0
    times = []
    for _ in range(3):
        t0 = time.perf_counter()
        result = moments.fast_moments(points, 0.1)
        times.append(time.perf_counter() - t0)
    np.testing.assert_allclose(result, reference, rtol=1e-10, atol=1e-12)
    speedup = t_slow / min(times)
    assert speedup >= 10, f"Zrychlení je jen {speedup:.1f}×, rozpočet je aspoň 10×."
