"""6. 🤝 Síť pro tepelný tok"""

import deska
import numpy as np
from mpi4py import MPI

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

assert MPI.COMM_WORLD.size == 1, "Skript spouštěj v jednom procesu."

source_power = deska.Q_CHIP * (deska.CHIP[1] - deska.CHIP[0])

flux_results = None
raise NotImplementedError("TODO")

# --- Kontrola ---
assert np.shape(flux_results) == (3, 3) and np.all(np.isfinite(flux_results)), (
    "Vrať tři konečné řádky se třemi veličinami."
)
assert np.all(np.diff(flux_results[:, 0]) > 0), "V této studii má počet neznámých růst."
assert abs(1 - flux_results[-1, 2]) < abs(1 - flux_results[0, 2]), (
    "Zjemnění u kanálů má zde zlepšit bilanci."
)
print("OK")
