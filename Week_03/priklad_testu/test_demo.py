"""Ukázkové testy k modulu demo.py (týden 03: pytest jako uživatel)."""

import math

import pytest
from demo import d_central, newton_sqrt


def test_d_central_sin():
    approx = d_central(math.sin, 1.0, 1e-5)
    assert math.isclose(approx, math.cos(1.0), rel_tol=1e-9), "derivace sin v bodě 1 má být cos(1)"


def test_newton_sqrt_matches_math_sqrt():
    for a in [0.25, 2.0, 1e6]:
        assert math.isclose(newton_sqrt(a), math.sqrt(a), rel_tol=1e-12), (
            f"newton_sqrt({a}) se liší od math.sqrt({a})"
        )


def test_newton_sqrt_negative_raises():
    with pytest.raises(ValueError):
        newton_sqrt(-1.0)
