"""8. 🤝 Chybové úsečky a pás nejistoty"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.container import ErrorbarContainer

from vvp.figcheck import check_figure

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

raise NotImplementedError("TODO")

# --- Kontrola ---

check_figure(fig_err, legend=True)
assert any(isinstance(c, ErrorbarContainer) for c in ax_err.containers), "Chybí errorbar."
assert len(ax_err.collections) >= 1, "Chybí pás nejistoty (fill_between)."
slope = line_fit.convert().coef[1]
assert abs(slope - 2) < 0.3, f"Sklon přímky {slope:.2f} je daleko od 2."
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"u08_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
