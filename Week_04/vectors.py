"""4. 🤖 Vektor otočený na správnou stranu"""

import argparse
import math


class Vector2D:
    def __init__(self, x, y):
        self.x, self.y = float(x), float(y)

    def __repr__(self):
        return f"Vector2D({self.x!r}, {self.y!r})"

    def __matmul__(self, other):
        return self.x * other.x + self.y * other.y

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def cross(self, other):
        raise NotImplementedError("TODO")

    def rotate(self, phi):
        raise NotImplementedError("TODO")

    def __iter__(self):
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("x", type=float)
    parser.add_argument("y", type=float)
    parser.add_argument("degrees", type=float, help="úhel ve stupních")
    args = parser.parse_args()
    original = Vector2D(args.x, args.y)
    turned = original.rotate(math.radians(args.degrees))
    print("Původní vektor:", tuple(original))
    print("Po otočení:", tuple(turned))
    print("Orientovaný obsah:", original.cross(turned))
