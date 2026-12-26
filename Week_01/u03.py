"""3. 🧑‍🏫 Tutor: vysvětli a převyprávěj"""

import math


def lcm(a, b):
    """Nejmenší společný násobek přirozených čísel a, b."""
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    return a // x * b


print(lcm(4, 6), lcm(21, 6), math.lcm(21, 6))
