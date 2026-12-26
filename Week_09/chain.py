"""3. 🤖 Řetězec, nebo prstenec"""

import argparse

import numpy as np
from scipy import sparse


def chain_matrix(n):
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, help="počet uzlů")
    args = parser.parse_args()
    if args.n < 1:
        parser.error("Zvol alespoň jeden uzel.")
    matrix = chain_matrix(args.n)
    print("Tvar:", matrix.shape, "Uložené prvky:", matrix.nnz)
    if args.n <= 10:
        print(matrix.toarray())
