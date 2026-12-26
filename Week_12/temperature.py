"""3. 🤖 Teplota, nebo oteplení"""

from pathlib import Path

import deska
import matplotlib.pyplot as plt
from mpi4py import MPI

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

assert MPI.COMM_WORLD.size == 1, "Skript spouštěj v jednom procesu."


def solve_temperatures(plate):
    """Vrať full, half, half_rise."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    plate = deska.plate_mesh(1e-3)
    full, half, rise = solve_temperatures(plate)
    print("Maximální oteplení při polovičním příkonu [K]:", rise.max())
    output = Path("tmp/teplota.png")
    output.parent.mkdir(exist_ok=True)
    plt.savefig(output)
    print("Graf:", output)
