"""DU4 · Výpočty a experimenty. Spusť příkazem python du4.py."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate, optimize

from vvp.verify import observed_order

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

G, L = 9.81, 1.0


def pendulum_rhs(t, y, g=9.81, L=1.0, gamma=0.0):
    raise NotImplementedError("TODO")


def simulate(
    theta0, omega0, t_span, *, g=9.81, L=1.0, gamma=0.0, rtol=1e-08, atol=1e-10, t_eval=None
):
    raise NotImplementedError("TODO")


def energy(y, g=9.81, L=1.0):
    raise NotImplementedError("TODO")


def period_numeric(theta0, *, g=9.81, L=1.0):
    raise NotImplementedError("TODO")


def euler_step(f, t, y, h):
    raise NotImplementedError("TODO")


def rk4_step(f, t, y, h):
    raise NotImplementedError("TODO")


def integrate_fixed(step, f, t_span, y0, h):
    t0, t1 = t_span
    if h <= 0:
        raise ValueError("Krok h musí být kladný.")
    n = max(1, round((t1 - t0) / h))
    t = np.linspace(t0, t1, n + 1)
    h_actual = (t1 - t0) / n
    y = np.atleast_1d(np.asarray(y0, dtype=float))
    Y = np.empty((n + 1, y.size))
    Y[0] = y
    for k in range(n):
        Y[k + 1] = step(f, t[k], Y[k], h_actual)
    return (t, Y)


def model(t, A, gamma, omega, phi, c):
    raise NotImplementedError("TODO")


def normalise_parameters(params):
    """Dodaná úprava: stejná křivka s kladnou amplitudou a frekvencí."""
    amp, gamma, omega, phi, offset = params
    if omega < 0:
        omega, phi = -omega, -phi
    if amp < 0:
        amp, phi = -amp, phi + np.pi
    phi = (phi + np.pi) % (2 * np.pi) - np.pi
    return np.array([amp, gamma, omega, phi, offset])


def fit_measurement(t, y, p0=None):
    """Fit kmitů; pomocný údaj o parametrech vracíme pro vyučujícího."""
    if p0 is None:
        p0 = [np.ptp(y) / 2, 0.1, 3.0, 0.0, np.mean(y)]
    raise NotImplementedError("TODO")


def energy_study():
    """Vrať times, sol, energies."""
    raise NotImplementedError("TODO")


def period_study():
    """Vrať periods."""
    raise NotImplementedError("TODO")


def error_study():
    """Vrať errors_by_method."""
    raise NotImplementedError("TODO")


def fit_study():
    """Vrať params."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Spusť výpočty a experimenty k DU4.")
    parser.add_argument("--bonus", action="store_true", help="spusť i dobrovolnou část")
    args = parser.parse_args()

    energy_study()

    # Zde porovnej předpověď s během pro jinou délku. Zachovej původní G, L i kontroly.

    period_study()

    error_study()

    fit_study()

    if args.bonus:
        raise NotImplementedError("TODO")

    for number in plt.get_fignums():
        output = Path("tmp") / f"du4_{number}.png"
        output.parent.mkdir(exist_ok=True)
        plt.figure(number).savefig(output)
        print("Graf:", output)
