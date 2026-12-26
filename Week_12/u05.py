"""5. 🤝 Jakou síť zvolíš pro teplotu?"""

from pathlib import Path

import deska
import matplotlib.pyplot as plt
import numpy as np
from mpi4py import MPI

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

assert MPI.COMM_WORLD.size == 1, "Skript spouštěj v jednom procesu."

results = None
raise NotImplementedError("TODO")

# --- Kontrola ---
assert np.shape(results) == (3, 2) and np.all(np.isfinite(results)), (
    "Vrať tři řádky se dvěma konečnými hodnotami."
)
assert np.all(np.diff(results[:, 0]) > 0), "Při tomto zjemňování má počet neznámých růst."
assert np.all(results[:, 1] > deska.T_WATER), "Čip má být při kladném příkonu teplejší než voda."
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"u05_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
