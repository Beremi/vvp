"""2. 🧑‍🏫 Nejdřív ověř geometrii"""

import deska
import numpy as np
import ufl
from dolfinx import fem
from mpi4py import MPI

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

assert MPI.COMM_WORLD.size == 1, "Skript spouštěj v jednom procesu."

plate = deska.plate_mesh(1e-3)


def geometry_measures(data):
    raise NotImplementedError("TODO")


# --- Kontrola ---
measures = geometry_measures(plate)
assert set(measures) == {"area", "chip", "left", "right"}, "Vrať všechny požadované míry."
area_exact = deska.WIDTH * deska.HEIGHT - 2 * np.pi * deska.RADIUS**2
np.testing.assert_allclose(
    measures["area"],
    area_exact,
    rtol=5e-3,
    atol=0,
    err_msg="Plocha nesedí s obdélníkem bez dvou kruhů.",
)
np.testing.assert_allclose(
    measures["chip"],
    deska.CHIP[1] - deska.CHIP[0],
    rtol=1e-12,
    atol=1e-14,
    err_msg="Značka čipu neoznačuje správnou úsečku.",
)
for name in ("left", "right"):
    np.testing.assert_allclose(
        measures[name],
        2 * np.pi * deska.RADIUS,
        rtol=1e-2,
        atol=0,
        err_msg="Zkontroluj značku a velikost kanálu.",
    )
print(measures)
print("OK")
