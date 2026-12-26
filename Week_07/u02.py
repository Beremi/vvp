"""2. 🤝 Lissajousovy obrazce"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from vvp.figcheck import check_figure

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

raise NotImplementedError("TODO")

# --- Kontrola ---
check_figure(fig_liss, n_axes=9, aspect_equal=True, n_lines=9)
assert axes_liss.shape == (3, 3), "axes_liss má mít tvar (3, 3)."
x_d, y_d = axes_liss[1, 1].get_lines()[0].get_data()
assert np.allclose(x_d, y_d), "Na diagonále (i = j) má být x = y."
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"u02_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
