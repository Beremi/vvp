"""3. 🤝 Histogram s hustotou"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from vvp.figcheck import check_figure

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

rng = np.random.default_rng(42)

mu, sigma = 2.0, 0.5
raise NotImplementedError("TODO")

# --- Kontrola ---
check_figure(fig_hist, n_lines=1, legend=True)
heights = np.array([p.get_height() for p in ax_hist.patches])
widths = np.array([p.get_width() for p in ax_hist.patches])
assert len(heights) == 50, f"Histogram má mít 50 sloupců, má {len(heights)}."
assert abs(np.sum(heights * widths) - 1) < 1e-9, "Plocha histogramu má být 1 – chybí density=True?"
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"u03_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
