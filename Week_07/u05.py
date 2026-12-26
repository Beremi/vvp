"""5. 🚫 Tři pasti"""

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

x = np.linspace(-2, 2, 120)
y = np.linspace(0, 3, 90)
X, Y = np.meshgrid(x, y)
F = Y * np.exp(-(X**2))

fig_bad, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12, 3.5), layout="constrained")
ax1.pcolormesh(X, Y, F, shading="auto")
ax1.set(title="pcolormesh", xlabel="x [-]", ylabel="y [-]")
ax2.imshow(F, extent=(-2, 2, 0, 3), aspect="auto")  # (a)
ax2.set(title="imshow", xlabel="x [-]", ylabel="y [-]")
ax3.plot(x, x**2, label="x^2")  # (b)
ax3.legend()
ax3.set(xlabel="x [-]", ylabel="y [-]")
try:
    cmap = plt.cm.get_cmap("viridis")  # (c)
except AttributeError as e:
    print("AttributeError:", e)

# Ulož i původní graf, aby byl vidět už při prvním spuštění.
Path("tmp").mkdir(exist_ok=True)
fig_bad.savefig("tmp/u05_zadani.png")
print("Původní graf: tmp/u05_zadani.png")

raise NotImplementedError("TODO")

# --- Kontrola ---
assert ax2_fixed.images[0].origin == "lower", "imshow stále kreslí první řádek nahoře."
label = ax3_fixed.get_lines()[0].get_label()
assert label.startswith("$") and label.endswith("$"), f"Popisek {label!r} není v mathtextu."
assert isinstance(cmap, mpl.colors.Colormap) and cmap.name == "viridis", (
    "cmap má být barevná mapa viridis."
)
print("OK")

for number in plt.get_fignums():
    if number == fig_bad.number:
        continue
    output = Path("tmp") / f"u05_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
