"""5. 🧑‍🏫 Opakované vyrovnání"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from chain import chain_matrix
from numpy.testing import assert_allclose
from scipy import sparse
from scipy.sparse import linalg as spla

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

raise NotImplementedError("TODO")

# --- Kontrola ---
assert history.shape == (21, 40), "Zahrň i vstupní stav."
assert_allclose(history.sum(axis=1), 4.0, rtol=1e-10)
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"u05_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
