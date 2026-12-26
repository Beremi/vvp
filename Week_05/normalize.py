"""5. 🤖 Normalizace bez ztráty vstupu"""

import argparse

import numpy as np


def normalize(x):
    """Přeškáluje x lineárně do intervalu [0, 1]."""
    x -= x.min()
    x /= x.max()
    return x


def input_unchanged(func, x):
    """True, pokud func(x) nezmění pole x."""
    raise NotImplementedError("TODO")


def normalize_fixed(x):
    """Vrátí nové pole: x přeškálované lineárně do [0, 1]; vstup nemění."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("values", type=float, nargs="+", help="alespoň dvě různé hodnoty")
    args = parser.parse_args()
    sample = np.array(args.values)
    print("Původní návrh:", normalize(sample.copy()))
    print("Zachoval vstup?", input_unchanged(normalize, sample.copy()))
    print("Nový návrh:", normalize_fixed(sample.copy()))
    print("Zachoval vstup?", input_unchanged(normalize_fixed, sample.copy()))
