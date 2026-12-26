"""Kontroly pro temperature.py. Tento soubor ponech beze změny."""

from pathlib import Path

import deska
import matplotlib.pyplot as plt
import numpy as np
from mpi4py import MPI
from temperature import solve_temperatures

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

assert MPI.COMM_WORLD.size == 1, "Skript spouštěj v jednom procesu."

plate = deska.plate_mesh(1e-3)

full, half, half_rise = solve_temperatures(plate)

# --- Kontrola ---
np.testing.assert_allclose(
    half_rise,
    (full.x.array - deska.T_WATER) / 2,
    rtol=1e-10,
    atol=1e-10,
    err_msg="Poloviční příkon má dát poloviční oteplení nad teplotu vody.",
)
assert np.all(half_rise >= -1e-10), "Při kladném příkonu nemá být deska chladnější než voda."
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"temperature_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
