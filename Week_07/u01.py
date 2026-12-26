"""1. 🚫 Sinus na míru"""

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

from vvp.figcheck import check_figure

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

TMP = Path("tmp")

TMP.mkdir(exist_ok=True)

raise NotImplementedError("TODO")

# --- Kontrola ---
check_figure(fig_sin, n_lines=1, title=True, xlabel="[s]", ylabel="[m]")
line = ax_sin.get_lines()[0]
assert mpl.colors.to_hex(line.get_color()) == "#ff0000", "Čára má být červená."
assert line.get_linewidth() == 3, "Tloušťka čáry má být 3."
assert np.allclose(fig_sin.get_size_inches(), (10, 5)), "Obrázek má mít 10 × 5 palců."
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
assert np.allclose(ax_sin.get_xticks(), np.arange(-4, 5) * np.pi / 2), (
    "Značky mají být v násobcích π/2 od −2π do 2π."
)
tick_texts = [lab.get_text() for lab in ax_sin.get_xticklabels()]
assert all(r"\pi" in s for s in tick_texts if s != "$0$"), (
    "Popisky značek mají být v mathtextu s \\pi."
)
assert (TMP / "graf.pdf").exists(), "Soubor tmp/graf.pdf neexistuje."
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"u01_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
