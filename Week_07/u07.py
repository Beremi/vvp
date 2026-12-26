"""7. 🤝 Zavádějící graf"""

from pathlib import Path

import matplotlib.pyplot as plt

from vvp.figcheck import check_figure

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

methods = ["metoda A", "metoda B"]
success = [97.8, 98.6]
fig_trunc, ax_trunc = plt.subplots(figsize=(4, 3), layout="constrained")
ax_trunc.bar(methods, success, color=["C0", "C1"])
ax_trunc.set_ylim(97.5, 98.7)
ax_trunc.set_title("B je mnohem lepší!")
ax_trunc.grid(axis="y", alpha=0.3)

# Ulož i původní graf, aby byl vidět už při prvním spuštění.
Path("tmp").mkdir(exist_ok=True)
fig_trunc.savefig("tmp/u07_zadani.png")
print("Původní graf: tmp/u07_zadani.png")

raise NotImplementedError("TODO")

# --- Kontrola ---
check_figure(fig_honest)
assert ax_honest.get_ylim()[0] == 0, "Osa y sloupcového grafu má začínat v nule."
assert "%" in ax_honest.get_ylabel(), "Popisek osy y potřebuje jednotku (%)."
print("OK")

for number in plt.get_fignums():
    if number == fig_trunc.number:
        continue
    output = Path("tmp") / f"u07_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
