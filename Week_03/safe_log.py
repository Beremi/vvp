"""6. 🤖 Hodnota i varování"""

import argparse
import math
import warnings


def safe_log(x):
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("x", type=float, help="argument logaritmu")
    args = parser.parse_args()
    print(safe_log(args.x))
