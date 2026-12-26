"""3. 🤖 Co znamená jedna položka výsledku"""

import argparse

import numpy as np


def summarize(X, s):
    """Vrať row_argmax, col_mean, col_std, running_mean a steps v tomto pořadí."""

    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=3, help="počet řádků, alespoň dva")
    parser.add_argument("--cols", type=int, default=2, help="počet sloupců")
    args = parser.parse_args()
    if args.rows < 2 or args.cols < 1:
        parser.error("Zvol alespoň dva řádky a jeden sloupec.")
    matrix = np.arange(args.rows * args.cols, dtype=float).reshape(args.rows, args.cols)
    series = np.array([4.0, 1.0, 7.0, 3.0])
    print("X =", matrix, "s =", series, sep="\n")
    names = ("row_argmax", "col_mean", "col_std", "running_mean", "steps")
    for name, value in zip(names, summarize(matrix, series), strict=True):
        print(name, value)
