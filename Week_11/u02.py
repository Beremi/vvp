"""2. 🚫 Sčítání a tolerance"""

import math

import numpy as np
from numba import njit
from numpy.testing import assert_allclose

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


@njit
def sum_plain(x):
    s = 0.0
    for i in range(x.size):
        s += x[i]
    return s


@njit(fastmath=True)
def sum_fast(x):
    s = 0.0
    for i in range(x.size):
        s += x[i]
    return s


def check_sum(candidate):
    raise NotImplementedError("TODO")


# --- Kontrola ---
check_sum(sum_plain)
check_sum(sum_fast)
try:
    check_sum(lambda x: sum_fast(x) * (1 + 1e-9))
except AssertionError:
    print("OK: kontrola odhalila přidanou chybu 1e-9")
else:
    raise AssertionError("Přidaná chyba 1e-9 prošla; prohlédni očekávání a toleranci.")
