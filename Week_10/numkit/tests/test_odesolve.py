"""Testy ODR řešičů v numkit."""

import numpy as np
import pytest
from scipy.integrate import solve_ivp

from numkit import euler_step, integrate_fixed, rk4_step
from numkit.odesolve import RHS, FloatArray, Stepper


def decay(t: float, y: FloatArray) -> FloatArray:
    """y' = -y, přesné řešení y(t) = y0 · exp(-t)."""
    return -y


def final_error(step: Stepper, n_steps: int) -> float:
    """Chyba v čase t = 1 pro y' = -y, y(0) = 1."""
    _, y = integrate_fixed(decay, (0.0, 1.0), 1.0, n_steps, step=step)
    return float(abs(y[-1, 0] - np.exp(-1.0)))


@pytest.mark.parametrize(("step", "order"), [(euler_step, 1), (rk4_step, 4)], ids=["euler", "rk4"])
def test_observed_order(step: Stepper, order: int) -> None:
    ns = np.array([10, 20, 40, 80])
    errors = np.array([final_error(step, int(n)) for n in ns])
    local_orders = np.log2(errors[:-1] / errors[1:])
    np.testing.assert_allclose(local_orders, order, atol=0.1)


def test_rk4_conserves_energy_approximately(harmonic_rhs: RHS) -> None:
    _, y = integrate_fixed(harmonic_rhs, (0.0, 10.0), [1.0, 0.0], 1000)
    energy = 0.5 * (y[:, 0] ** 2 + y[:, 1] ** 2)
    # RK4 energii přesně nezachovává; drift za 10 jednotek času s h = 0.01 je ~1e-11.
    np.testing.assert_allclose(energy, 0.5, rtol=1e-9)


def test_harmonic_matches_analytic(harmonic_rhs: RHS) -> None:
    t, y = integrate_fixed(harmonic_rhs, (0.0, 2 * np.pi), [1.0, 0.0], 200)
    np.testing.assert_allclose(y[:, 0], np.cos(t), atol=1e-7)
    np.testing.assert_allclose(y[:, 1], -np.sin(t), atol=1e-7)


def test_rk4_matches_solve_ivp_reference() -> None:
    def lotka_volterra(t: float, y: FloatArray) -> FloatArray:
        return np.array([y[0] - 0.5 * y[0] * y[1], -y[1] + 0.25 * y[0] * y[1]])

    ref = solve_ivp(lotka_volterra, (0.0, 5.0), [2.0, 1.0], rtol=1e-12, atol=1e-12)
    _, y = integrate_fixed(lotka_volterra, (0.0, 5.0), [2.0, 1.0], 2000)
    np.testing.assert_allclose(y[-1], ref.y[:, -1], rtol=1e-9)


def test_shapes_and_dtype() -> None:
    t, y = integrate_fixed(decay, (0.0, 1.0), [1, 2, 3], 5)  # celočíselný vstup
    assert t.shape == (6,)
    assert y.shape == (6, 3)
    assert y.dtype == np.float64
    np.testing.assert_array_equal(y[0], [1.0, 2.0, 3.0])


def test_custom_stepper_satisfies_protocol() -> None:
    def zero_step(f: RHS, t: float, y: FloatArray, h: float, /) -> FloatArray:
        return y  # „metoda“, která stav nemění

    _, y = integrate_fixed(decay, (0.0, 1.0), 2.0, 3, step=zero_step)
    np.testing.assert_array_equal(y[:, 0], [2.0, 2.0, 2.0, 2.0])


def test_rejects_zero_steps() -> None:
    with pytest.raises(ValueError, match="n_steps"):
        integrate_fixed(decay, (0.0, 1.0), 1.0, 0)


def test_rejects_matrix_initial_state() -> None:
    with pytest.raises(ValueError, match="1D"):
        integrate_fixed(decay, (0.0, 1.0), np.eye(2), 3)
