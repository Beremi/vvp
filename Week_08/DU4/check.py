"""DU4 · Dodané kontroly. Tento soubor ponech beze změny."""

import numpy as np
from du4 import (
    energy_study,
    error_study,
    euler_step,
    fit_measurement,
    fit_study,
    pendulum_rhs,
    period_numeric,
    period_study,
    rk4_step,
)
from numpy.testing import assert_allclose

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

G, L = 9.81, 1.0

times, sol, energies = energy_study()
# --- Kontrola ---
assert_allclose(pendulum_rhs(0, np.array([0.0, 2.0]), gamma=0.5), [2.0, -1.0], atol=1e-14)
assert sol.y.shape == (2, times.size), "V řádcích mají být dvě složky stavu."
assert np.max(np.abs(energies - energies[0])) / energies[0] < 1e-7, (
    "Zkontroluj energii a přesnost simulace."
)
print("OK")

periods = period_study()
# --- Kontrola ---
assert_allclose(period_numeric(0.01), 2 * np.pi * np.sqrt(L / G), rtol=1e-4)
assert periods[-1] > periods[0], "Velký kmit má zde delší periodu než malý."
print("OK")

errors_by_method = error_study()
# --- Kontrola ---
assert_allclose(
    euler_step(lambda t, y: -2 * y, 0, np.array([1.0, 3.0]), 0.1), [0.8, 2.4], rtol=1e-12
)
assert_allclose(
    rk4_step(lambda t, y: np.ones_like(y), 0, np.array([2.0]), 0.25), [2.25], rtol=1e-14
)
assert errors_by_method["RK4"][-1] < errors_by_method["Euler"][-1], (
    "Porovnej oba postupy na stejném kroku."
)
print("OK")

params = fit_study()
# --- Kontrola ---
t_clean = np.linspace(0, 10, 201)
known = np.array([0.3, 0.2, 3.0, 0.4, 0.05])
y_clean = 0.3 * np.exp(-0.2 * t_clean) * np.cos(3.0 * t_clean + 0.4) + 0.05
recovered, _ = fit_measurement(t_clean, y_clean, p0=[0.25, 0.1, 2.9, 0.0, 0.0])
assert_allclose(recovered, known, rtol=1e-6, atol=1e-9)
assert_allclose(params[2], 3.13, atol=0.03, rtol=0)
print("OK")
