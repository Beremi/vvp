"""DU1 · Dodané kontroly. Tento soubor ponech beze změny."""

import math

from du1 import (
    first_n_below,
    heron_sqrt,
    heron_sqrt_history,
    pi_newton,
    pi_newton_history,
    pi_polygon,
)

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
assert math.isclose(heron_sqrt(2, 20), math.sqrt(2), rel_tol=0, abs_tol=1e-14), (
    "Odmocnina ze 2 nesouhlasí."
)
assert math.isclose(heron_sqrt(0, 5), 0, abs_tol=1e-15), "Odmocnina z nuly má být nula."
history = heron_sqrt_history(2, 6)
assert len(history) == 7 and math.isclose(history[-1], heron_sqrt(2, 6), rel_tol=1e-15), (
    "Historie má obsahovat x0 až x6."
)
print("OK")

# --- Kontrola ---
assert math.isclose(pi_polygon(0), 3 * math.sqrt(3) / 2, rel_tol=1e-14), (
    "Šestiúhelník má obsah 3√3/2."
)
assert math.isclose(pi_polygon(1), 3, rel_tol=1e-14), "Dvanáctiúhelník má obsah 3."
assert abs(pi_polygon(10) - math.pi) < 1e-6, "Odhad po deseti zdvojeních není dost přesný."
print("OK")

# --- Kontrola ---
assert abs(pi_newton(6) - math.pi) < 1e-6, "Šest členů má dát chybu menší než 1e-6."
assert len(pi_newton_history(10)) == 11, "Historie má obsahovat i odhad pro n = 0."
assert first_n_below([3, 3.1, 3.14], 3.14159, 1e-2) == 2, "Vrať první vyhovující index."
print("OK")
