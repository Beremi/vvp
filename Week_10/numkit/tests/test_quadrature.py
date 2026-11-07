"""Testy kvadratury v numkit: ukázka všech typů numerických testů.

Testy pro ``simpson`` tu záměrně chybí – doplníš je ve společném cvičení bloku 10.
"""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy import integrate

from numkit import gauss_legendre, trapezoid
from numkit.quadrature import FloatArray, Integrand

# ---------------------------------------------------------------- (a) analytická hodnota


def test_trapezoid_sin_analytic() -> None:
    # ∫_0^π sin x dx = 2. Odhad chyby lichoběžníku: (b - a) h² / 12 · max|f''|
    # = π · (π/10)² / 12 ≈ 0.0258 pro n = 10 → tolerance odvozená z teorie, ne „od oka“.
    assert trapezoid(np.sin, 0.0, math.pi, 10) == pytest.approx(2.0, abs=0.026)


@pytest.mark.parametrize(
    ("f", "a", "b", "exact"),
    [
        (np.exp, 0.0, 1.0, math.e - 1),
        (np.cos, 0.0, math.pi / 2, 1.0),
        (lambda x: 1 / (1 + x**2), 0.0, 1.0, math.pi / 4),
    ],
    ids=["exp", "cos", "arctan"],
)
def test_gauss_legendre_analytic(f: Integrand, a: float, b: float, exact: float) -> None:
    # 10 uzlů na hladkém integrandu: chyba je na úrovni zaokrouhlení.
    assert gauss_legendre(f, a, b, 10) == pytest.approx(exact, rel=1e-13)


# ---------------------------------------------------------------- (b) řád konvergence


def test_trapezoid_converges_with_order_two() -> None:
    ns = np.array([8, 16, 32, 64, 128])
    errors = np.array([abs(trapezoid(np.exp, 0.0, 1.0, int(n)) - (math.e - 1)) for n in ns])
    local_orders = np.log2(errors[:-1] / errors[1:])  # h se pokaždé půlí
    np.testing.assert_allclose(local_orders, 2.0, atol=0.05)


# ---------------------------------------------------------------- (c) třída přesnosti


@pytest.mark.parametrize("n", [1, 2, 3, 5])
def test_gauss_legendre_exact_up_to_degree_2n_minus_1(n: int) -> None:
    degree = 2 * n - 1
    exact = 1.0 / (degree + 1)  # ∫_0^1 x^d dx
    assert gauss_legendre(lambda x: x**degree, 0.0, 1.0, n) == pytest.approx(exact, rel=1e-13)


@pytest.mark.parametrize("n", [1, 2, 3, 5])
def test_gauss_legendre_not_exact_for_degree_2n(n: int) -> None:
    degree = 2 * n
    exact = 1.0 / (degree + 1)
    assert abs(gauss_legendre(lambda x: x**degree, 0.0, 1.0, n) - exact) > 1e-6


# ---------------------------------------------------------------- (d) invarianty a vlastnosti


@settings(max_examples=50, deadline=None)
@given(
    alpha=st.floats(-10, 10),
    beta=st.floats(-10, 10),
)
def test_trapezoid_is_linear(alpha: float, beta: float) -> None:
    def f(x: FloatArray) -> FloatArray:
        return np.sin(x)

    def g(x: FloatArray) -> FloatArray:
        return x**2

    def combo(x: FloatArray) -> FloatArray:
        return alpha * f(x) + beta * g(x)

    lhs = trapezoid(combo, 0.0, 2.0, 16)
    rhs = alpha * trapezoid(f, 0.0, 2.0, 16) + beta * trapezoid(g, 0.0, 2.0, 16)
    assert lhs == pytest.approx(rhs, rel=1e-12, abs=1e-12)


def test_reversed_limits_change_sign() -> None:
    forward = gauss_legendre(np.exp, 0.0, 1.0, 6)
    backward = gauss_legendre(np.exp, 1.0, 0.0, 6)
    assert backward == pytest.approx(-forward, rel=1e-14)


def test_trapezoid_additive_over_subintervals() -> None:
    # Se stejnými uzly je lichoběžník aditivní přesně (až na zaokrouhlení).
    whole = trapezoid(np.exp, 0.0, 2.0, 20)
    parts = trapezoid(np.exp, 0.0, 1.0, 10) + trapezoid(np.exp, 1.0, 2.0, 10)
    assert whole == pytest.approx(parts, rel=1e-14)


# ---------------------------------------------------------------- (e) referenční knihovna


def test_gauss_legendre_matches_scipy_quad() -> None:
    def f(x: FloatArray) -> FloatArray:
        return np.exp(-(x**2)) * np.cos(3 * x)

    reference, ref_error = integrate.quad(f, -1.0, 2.0)
    assert ref_error < 1e-12  # reference musí být přesnější než to, co testujeme
    assert gauss_legendre(f, -1.0, 2.0, 20) == pytest.approx(reference, abs=1e-10)


# ---------------------------------------------------------------- (f) regresní test


def test_trapezoid_regression_value() -> None:
    # Hodnota uložena 2026-11-02 z numkit 0.1.0 (NumPy 2.5); nezávisle zkontrolována
    # vzorcem pro lichoběžník: h·(e^0/2 + e^0.25 + e^0.5 + e^0.75 + e^1/2), h = 0.25.
    # Test hlídá, že se výsledek nezmění nečekaně (např. po refaktoringu).
    assert trapezoid(np.exp, 0.0, 1.0, 4) == pytest.approx(1.7272219045575166, rel=1e-14)


# ---------------------------------------------------------------- (g) chybové cesty


@pytest.mark.parametrize("n", [0, -3])
def test_trapezoid_rejects_nonpositive_n(n: int) -> None:
    with pytest.raises(ValueError, match="alespoň 1"):
        trapezoid(np.sin, 0.0, 1.0, n)


def test_gauss_legendre_rejects_float_n() -> None:
    with pytest.raises(TypeError, match="celé číslo"):
        gauss_legendre(np.sin, 0.0, 1.0, 2.5)  # type: ignore[arg-type]


def test_rejects_infinite_limits() -> None:
    with pytest.raises(ValueError, match="konečné"):
        trapezoid(np.exp, 0.0, math.inf, 10)


# ---------------------------------------------------------------- (h) okrajové případy, tvary


def test_constant_integrand_is_broadcast() -> None:
    assert trapezoid(lambda x: 3.0, 0.0, 2.0, 5) == pytest.approx(6.0, rel=1e-14)


def test_empty_interval_gives_zero() -> None:
    # Záměrně přesné porovnání: pro a == b je délka intervalu přesně 0.
    assert gauss_legendre(np.exp, 1.5, 1.5, 4) == 0.0


def test_result_is_python_float() -> None:
    assert type(trapezoid(np.sin, 0.0, 1.0, 4)) is float


def test_wrong_shape_from_integrand_is_reported() -> None:
    with pytest.raises(ValueError, match="vektorizovaná"):
        trapezoid(lambda x: np.ones(3), 0.0, 1.0, 10)


@pytest.mark.slow
def test_trapezoid_fine_grid() -> None:
    # Pomalejší test (jemná síť); spouští se jen bez -m "not slow".
    assert trapezoid(np.exp, 0.0, 1.0, 200_000) == pytest.approx(math.e - 1, rel=1e-11)
