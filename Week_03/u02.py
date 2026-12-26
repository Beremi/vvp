"""2. 🤝 Newtonovy iterace jako generátor"""

import math
from itertools import islice

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def newton_sqrt_iter(a):
    raise NotImplementedError("TODO")


def converged(iterates, a, tol, max_iter=100):
    raise NotImplementedError("TODO")


# --- Kontrola ---
x, k = converged(newton_sqrt_iter(2.0), 2.0, 1e-12)
assert math.isclose(x, math.sqrt(2.0), rel_tol=1e-15), f"Výsledek {x} není √2."
assert k == 5, f"Pro a = 2, x0 = 2 a tol = 1e-12 má stačit 5 kroků, máš k = {k}."
assert list(islice(newton_sqrt_iter(9.0), 2)) == [9.0, 5.0], "Iterace mají začít x0 = a."
try:
    converged(newton_sqrt_iter(2.0), 2.0, 0.0)
except RuntimeError:
    pass
else:
    raise AssertionError("Pro tol = 0 kritérium nikdy neplatí – čekám RuntimeError.")
print("OK")
