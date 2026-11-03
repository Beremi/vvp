"""Viditelné testy k DU4 (spouštěj: ``pytest -q`` ve složce DU4).

Testy ověřují základní kontrakt funkcí a několik nezávislých orákul
(linearizace, analytická perioda, zákon zachování energie, řád metody).
Nejsou vyčerpávající – po termínu se spustí ještě skryté testy.
Testy neupravuj; když neprochází, oprav kód.
"""

from pathlib import Path

import numpy as np
import pytest
from du4 import (
    energy,
    euler_step,
    fit_measurement,
    integrate_fixed,
    model,
    pendulum_rhs,
    period_exact,
    period_numeric,
    rk4_step,
    simulate,
)
from numpy.testing import assert_allclose

DATA = Path(__file__).resolve().parents[1] / "data" / "kyvadlo_mereni.csv"
G, L = 9.81, 1.0


def _slope(h, err):
    """Směrnice přímky log(err) ~ log(h) (pozorovaný řád)."""
    lh, le = np.log(h), np.log(err)
    lh_c = lh - lh.mean()
    return float(lh_c @ (le - le.mean()) / (lh_c @ lh_c))


def test_pendulum_rhs_shape_and_linearisation():
    theta = 1e-4
    rhs = pendulum_rhs(0.0, np.array([theta, 0.3]))
    assert np.shape(rhs) == (2,), "pendulum_rhs musí vracet pole tvaru (2,)."
    assert_allclose(
        rhs, [0.3, -(G / L) * theta], rtol=1e-7, err_msg="Pro malé θ má platit θ'' ≈ -(g/L) θ."
    )


def test_pendulum_rhs_damping_term():
    rhs = pendulum_rhs(0.0, np.array([0.0, 2.0]), gamma=0.5)
    assert_allclose(rhs, [2.0, -1.0], err_msg="Tlumicí člen má být -gamma * omega.")


def test_energy_is_conserved_without_damping():
    sol = simulate(1.0, 0.0, (0.0, 20.0), rtol=1e-10)
    assert sol.success, f"solve_ivp neuspěl: {sol.message}"
    E = energy(sol.y)
    assert E.shape == sol.t.shape, "energy(sol.y) má vracet jednu hodnotu pro každý čas."
    drift = np.max(np.abs(E - E[0])) / E[0]
    assert drift < 1e-7, f"Relativní změna energie {drift:.2e} je příliš velká (čekám < 1e-7)."


def test_period_small_amplitude_matches_linear_theory():
    T0 = 2 * np.pi * np.sqrt(L / G)
    assert_allclose(
        period_numeric(0.01), T0, rtol=1e-4, err_msg="Pro malou amplitudu má T ≈ 2π√(L/g)."
    )


def test_period_numeric_matches_elliptic_formula():
    assert_allclose(
        period_numeric(2.0),
        period_exact(2.0),
        rtol=1e-4,
        err_msg="Numerická a přesná perioda pro θ0 = 2 rad se liší.",
    )


def test_rk4_step_exact_for_constant_rhs():
    y = rk4_step(lambda t, y: np.ones_like(y), 0.0, np.array([2.0]), 0.25)
    assert_allclose(y, [2.25], rtol=1e-14, err_msg="Pro y' = 1 musí být RK4 přesná.")


def test_rk4_local_error_is_h5_over_120():
    h = 0.1
    y1 = rk4_step(lambda t, y: y, 0.0, np.array([1.0]), h)
    local_error = abs(np.exp(h) - y1[0])
    assert_allclose(
        local_error, h**5 / 120, rtol=0.05, err_msg="Lokální chyba RK4 na y' = y má být ≈ h⁵/120."
    )


def test_euler_step_formula():
    y = euler_step(lambda t, y: -2.0 * y, 0.0, np.array([1.0, 3.0]), 0.1)
    assert_allclose(y, [0.8, 2.4], err_msg="Eulerův krok: y + h f(t, y).")


def test_integrate_fixed_shapes():
    t, Y = integrate_fixed(rk4_step, lambda t, y: -y, (0.0, 1.0), [1.0, 2.0], 0.1)
    assert t.shape == (11,), f"Čekám 11 časů, je jich {t.shape}."
    assert Y.shape == (11, 2), f"Čekám Y tvaru (11, 2), mám {Y.shape}."
    assert_allclose(t[-1], 1.0, err_msg="Poslední čas má být t1.")
    assert_allclose(Y[0], [1.0, 2.0], err_msg="Y[0] má být počáteční stav.")


def test_rk4_observed_order():
    hs = np.array([0.2, 0.1, 0.05, 0.025])
    err = []
    for h in hs:
        _, Y = integrate_fixed(rk4_step, lambda t, y: -y, (0.0, 2.0), [1.0], h)
        err.append(abs(Y[-1, 0] - np.exp(-2.0)))
    p = _slope(hs, np.array(err))
    assert p >= 3.7, f"Pozorovaný řád RK4 je {p:.2f}, čekám ≈ 4."


def test_model_at_zero():
    A, gamma, omega, phi, c = 0.3, 0.2, 3.0, 0.4, 0.05
    assert_allclose(model(0.0, A, gamma, omega, phi, c), A * np.cos(phi) + c)


def test_fit_measurement_on_provided_data():
    t, theta = np.loadtxt(DATA, delimiter=",", skiprows=1, unpack=True)
    params, perr = fit_measurement(t, theta)
    assert np.shape(params) == (5,) and np.shape(perr) == (5,)
    _, gamma, omega, _, _ = params
    assert gamma == pytest.approx(0.15, abs=0.03), f"γ = {gamma:.4f} je daleko od očekávání."
    assert omega == pytest.approx(3.13, abs=0.03), f"ω = {omega:.4f} je daleko od očekávání."
    assert np.all(perr > 0), "Nejistoty parametrů mají být kladné."
