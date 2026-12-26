"""4. 🤝 Fit a rezidua"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from numpy.testing import assert_allclose
from scipy import optimize

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

t_fit, y_fit = np.loadtxt("data/kmity.csv", delimiter=",", skiprows=1, unpack=True)


def damped(t, amp, gamma, omega, phi, offset):
    raise NotImplementedError("TODO")


raise NotImplementedError("TODO")

# --- Kontrola ---
assert_allclose(params[2], 4.0, atol=0.03, rtol=0)
assert np.sqrt(np.mean((y_fit - damped(t_fit, *params)) ** 2)) < 0.08
print("OK")

for number in plt.get_fignums():
    output = Path("tmp") / f"u04_{number}.png"
    output.parent.mkdir(exist_ok=True)
    plt.figure(number).savefig(output)
    print("Graf:", output)
