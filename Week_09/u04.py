"""4. 🤝 Vyrovnání v řetězci"""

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
assert_allclose(x_iter, x_direct, rtol=1e-8, atol=1e-10)
assert_allclose(x_direct.sum(), b_chain.sum(), rtol=1e-10)
assert np.linalg.norm(A_chain @ x_direct - b_chain) / np.linalg.norm(b_chain) < 1e-10
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"u04_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
