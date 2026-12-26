"""9. 🚫 Identity jako kontroly"""

import math
from itertools import pairwise

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def heron_sqrt(a, tol=1e-15, max_iter=200):
    # odmocnina Heronovou metodou s relativním kritériem zastavení
    if a < 0:
        raise ValueError(f"a musí být ≥ 0, dostal jsem {a}")
    x = max(a, 1.0)
    for _ in range(max_iter):
        x_new = (a / x + x) / 2
        if abs(x_new - x) <= tol * x_new:
            return x_new
        x = x_new
    return x


# tvoje asserty:
raise NotImplementedError("TODO")
