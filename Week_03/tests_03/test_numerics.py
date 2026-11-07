"""Testy ke společnému cvičení „modul numerics“ (blok 03, §4): modul tmp/numerics.py z notebooku.

Spuštění ze složky Week_03:  python -m pytest -q tests_03
"""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tmp"))
numerics = pytest.importorskip(
    "numerics", reason="Nejdřív spusť buňku %%writefile ve cvičení „modul numerics“ (vytvoří tmp/numerics.py)."
)


def test_values():
    assert math.isclose(numerics.d_central(math.sin, 1.0, 1e-5), math.cos(1.0), rel_tol=1e-9)
    assert math.isclose(numerics.newton_sqrt(2.0), math.sqrt(2.0), rel_tol=1e-12)
    assert numerics.newton_sqrt(0.0) == 0.0


def test_square_identity():
    for a in [1e-4, 0.5, 3.0, 1e6]:
        x = numerics.newton_sqrt(a, tol=1e-12 * a)
        assert math.isclose(x * x, a, rel_tol=1e-10), f"Pro a = {a} má výsledek x splňovat x² ≈ a."


def test_convergence_error():
    assert issubclass(numerics.ConvergenceError, RuntimeError)
    with pytest.raises(numerics.ConvergenceError):
        numerics.newton_sqrt(2.0, max_iter=1)


def test_negative_raises_value_error():
    with pytest.raises(ValueError):
        numerics.newton_sqrt(-1.0)
