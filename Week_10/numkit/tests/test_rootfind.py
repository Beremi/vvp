"""Testy hledání kořenů v numkit."""

import math
from collections.abc import Callable

import pytest

from numkit import ConvergenceError, bisect, newton


@pytest.mark.parametrize(
    ("f", "a", "b", "root"),
    [
        (lambda x: x**2 - 2, 0.0, 2.0, math.sqrt(2)),
        (math.cos, 0.0, 3.0, math.pi / 2),
        (lambda x: x**3 - x - 2, 1.0, 2.0, 1.5213797068045676),  # Cardanův vzorec
    ],
    ids=["sqrt2", "cos", "cubic"],
)
def test_bisect_finds_known_root(
    f: Callable[[float], float], a: float, b: float, root: float
) -> None:
    x = bisect(f, a, b, tol=1e-12)
    assert abs(x - root) <= 1e-12


def test_bisect_result_is_bracketed() -> None:
    x = bisect(lambda x: x - 0.3, -1.0, 4.0, tol=1e-9)
    assert -1.0 <= x <= 4.0


def test_bisect_returns_exact_endpoint_root() -> None:
    assert bisect(lambda x: x, 0.0, 1.0) == 0.0


def test_bisect_requires_sign_change() -> None:
    with pytest.raises(ValueError, match="opačná znaménka"):
        bisect(lambda x: x**2 + 1, -1.0, 1.0)


def test_bisect_rejects_bad_interval() -> None:
    with pytest.raises(ValueError, match="a < b"):
        bisect(math.sin, 2.0, 1.0)


def test_bisect_raises_convergence_error_with_details() -> None:
    with pytest.raises(ConvergenceError) as excinfo:
        bisect(lambda x: x - 1 / 3, 0.0, 1.0, tol=1e-15, max_iter=5)
    err = excinfo.value
    assert err.iterations == 5
    assert abs(err.estimate - 1 / 3) < 2**-5  # po 5 půleních je interval dlouhý 2^-5


def test_newton_converges_quadratically_close_to_root() -> None:
    # Z x0 = 1 stačí na sqrt(2) s přesností 1e-15 pár iterací (kvadratická konvergence).
    x = newton(lambda x: x**2 - 2, lambda x: 2 * x, 1.0, max_iter=6)
    assert x == pytest.approx(math.sqrt(2), rel=1e-15)


def test_newton_zero_derivative_raises() -> None:
    with pytest.raises(ConvergenceError, match="Nulová derivace") as excinfo:
        newton(lambda x: x**2 + 1, lambda x: 2 * x, 0.0)
    assert excinfo.value.iterations == 1


def test_newton_cycle_raises() -> None:
    # Pro f(x) = x³ - 2x + 2 a x0 = 0 Newtonova metoda cyklí 0 → 1 → 0 → … (učebnicový příklad).
    with pytest.raises(ConvergenceError, match="nedokonvergovala") as excinfo:
        newton(lambda x: x**3 - 2 * x + 2, lambda x: 3 * x**2 - 2, 0.0, max_iter=20)
    assert excinfo.value.iterations == 20
