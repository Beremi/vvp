"""10. 🤝 Spirograf"""

from math import gcd
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from vvp.figcheck import check_figure

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def closure_angle(R, r):
    """Nejmenší kladný úhel, po kterém se hypotrochoida uzavře."""
    raise NotImplementedError("TODO")


def spirograph(R, r, d, n=4000):
    """Body hypotrochoidy (x, y) pro theta v [0, closure_angle(R, r)]."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    raise NotImplementedError("TODO")

    # --- Kontrola ---
    np.testing.assert_allclose(closure_angle(10, 3), 6 * np.pi)
    np.testing.assert_allclose(
        closure_angle(6, 4), 4 * np.pi, err_msg="Nezapomněl/a jsi na gcd(R, r)?"
    )
    for params in [(10, 3, 1), (7, 2, 5)]:
        xs, ys = spirograph(*params)
        np.testing.assert_allclose(
            [xs[0], ys[0]], [xs[-1], ys[-1]], atol=1e-9, err_msg="Křivka není uzavřená."
        )
    check_figure(fig_spiro, n_axes=2, aspect_equal=True, n_lines=2)
    print("OK")

    for number in plt.get_fignums():
        output = Path("tmp") / f"u10_{number}.png"
        output.parent.mkdir(exist_ok=True)
        plt.figure(number).savefig(output)
        print("Graf:", output)
