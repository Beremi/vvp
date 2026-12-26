"""4. 🤖 Graf jako měřitelný výstup"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

TMP = Path("tmp")

TMP.mkdir(exist_ok=True)


def plot_oscillation():
    """Vrať fig_osc, t_zero."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    figure, zeros = plot_oscillation()
    print("Průchody nulou [s]:", zeros)
    figure.savefig(TMP / "kmit.png")
    print("Graf: tmp/kmit.png")
