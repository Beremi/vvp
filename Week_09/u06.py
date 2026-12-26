"""6. 🤝 Dominantní frekvence"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from numpy.testing import assert_allclose
from scipy import fft

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

fs = 200.0
t_signal = np.arange(1000) / fs
signal = 2 + np.cos(2 * np.pi * 12 * t_signal)
raise NotImplementedError("TODO")

# --- Kontrola ---
assert_allclose(peak_hz, 12.0, atol=fs / signal.size, rtol=0)
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"u06_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
