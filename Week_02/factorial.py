"""2. 🤖 Dvě cesty k faktoriálu"""

import argparse


def factorial_iter(n):
    """n! pomocí cyklu."""
    raise NotImplementedError("TODO")


def factorial_rec(n):
    """n! pomocí rekurze."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, help="nezáporné celé číslo")
    args = parser.parse_args()
    print("Cyklus:", factorial_iter(args.n))
    print("Rekurze:", factorial_rec(args.n))
