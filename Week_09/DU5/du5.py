"""DU5 · Výpočty a experimenty. Spusť příkazem python du5.py."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from numpy.testing import assert_allclose
from scipy import sparse
from scipy.sparse import linalg as sla

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

_L3 = np.array(
    [
        [2, -1, 0, -1, 0, 0, 0, 0, 0],
        [-1, 3, -1, 0, -1, 0, 0, 0, 0],
        [0, -1, 2, 0, 0, -1, 0, 0, 0],
        [-1, 0, 0, 3, -1, 0, -1, 0, 0],
        [0, -1, 0, -1, 4, -1, 0, -1, 0],
        [0, 0, -1, 0, -1, 3, 0, 0, -1],
        [0, 0, 0, -1, 0, 0, 2, -1, 0],
        [0, 0, 0, 0, -1, 0, -1, 3, -1],
        [0, 0, 0, 0, 0, -1, 0, -1, 2],
    ],
    dtype=np.float64,
)


def reference_3x3(eps):
    return np.eye(9) + eps * _L3


def assemble_loop(n, eps):
    raise NotImplementedError("TODO")


def assemble_vectorized(n, eps):
    raise NotImplementedError("TODO")


def solve_step(A, u):
    raise NotImplementedError("TODO")


n_solve = 40
u0 = np.zeros((n_solve, n_solve))
u0[16:24, 16:24] = 1.0


def simulate(n, eps, u0, n_steps):
    raise NotImplementedError("TODO")


def matrix_study():
    """Vrať n, A."""
    raise NotImplementedError("TODO")


def solve_study():
    """Vrať x, relative_residual."""
    raise NotImplementedError("TODO")


def evolution_study():
    """Vrať history."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Spusť výpočty a experimenty k DU5.")
    parser.add_argument("--bonus", action="store_true", help="spusť i dobrovolnou část")
    args = parser.parse_args()

    with np.printoptions(precision=1, suppress=True, linewidth=100):
        print(reference_3x3(0.1))

    raise NotImplementedError("TODO")

    matrix_study()

    solve_study()

    evolution_study()

    # Vlastní kontrola sousedství na malé mřížce. Dodané matice a kontroly zachovej.

    if args.bonus:
        raise NotImplementedError("TODO")

    for number in plt.get_fignums():
        output = Path("tmp") / f"du5_{number}.png"
        output.parent.mkdir(exist_ok=True)
        plt.figure(number).savefig(output)
        print("Graf:", output)
