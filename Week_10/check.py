"""Kontroly pro integral.py. Tento soubor ponech beze změny."""

import numpy as np
from integral import cumulative_trapezoid
from scipy import integrate

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
nodes = np.array([0.0, 0.25, 1.0, 2.0])
values = np.exp(nodes)
result = cumulative_trapezoid(values, nodes)
assert (
    isinstance(result, np.ndarray) and result.shape == nodes.shape and result.dtype == np.float64
), "Vrať pole float64 s jednou hodnotou pro každý uzel."
np.testing.assert_allclose(
    result[0], 0.0, rtol=0, atol=1e-15, err_msg="První integrál je od a do a, tedy nula."
)
# Stejná metoda i uzly: tolerance pokrývá jen zaokrouhlení, ne chybu kvadratury.
reference = integrate.cumulative_trapezoid(values, nodes, initial=0)
np.testing.assert_allclose(
    result,
    reference,
    rtol=1e-12,
    atol=1e-14,
    err_msg="Výsledek nesouhlasí se SciPy na stejných uzlech.",
)
print("OK")

# --- Kontrola ---
nodes_linear = np.array([0.0, 0.5, 2.0])
# Pro přímku y = 2x je lichoběžník přesný: integrál od 0 do x je x².
np.testing.assert_allclose(
    cumulative_trapezoid(2 * nodes_linear, nodes_linear), nodes_linear**2, rtol=1e-13, atol=1e-14
)
assert cumulative_trapezoid([1.0, 1.0], [0.0, 2.0]).shape == (2,), "Přijmi i seznamy a dva uzly."
print("OK")
