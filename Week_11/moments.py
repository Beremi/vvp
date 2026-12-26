"""1. 🤖 Jedna optimalizace v Pythonu"""

import argparse

import numpy as np
from scipy.spatial.distance import cdist


def fast_moments(points, r=0.1):
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius", type=float, default=0.1, help="poloměr okolí")
    args = parser.parse_args()
    points = np.random.default_rng(42).random((5, 3))
    print("Body:", points, sep="\n")
    print("Počet, průměr a odchylka:", fast_moments(points, args.radius), sep="\n")
