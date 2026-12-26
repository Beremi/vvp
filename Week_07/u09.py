"""9. 🤝 Dvojí osa y"""

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

raise NotImplementedError("TODO")

# --- Kontrola ---
assert len(fig_twin.axes) == 2, "Obrázek má mít dvě osy (druhou vytvoř přes ax.twinx())."
left, right = fig_twin.axes
assert right.get_yscale() == "log", "Pravá osa y má mít logaritmické měřítko."
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
for ax in (left, right):
    assert ax.get_ylabel(), "Obě osy y potřebují popisek."
    line_color = mpl.colors.to_hex(ax.get_lines()[0].get_color())
    assert line_color == mpl.colors.to_hex(ax.yaxis.label.get_color()), (
        "Popisek osy y má mít barvu své křivky."
    )
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"u09_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
