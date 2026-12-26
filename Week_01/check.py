"""Kontroly pro distance.py. Tento soubor ponech beze změny."""

from math import isclose

from distance import distance_m

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
assert isclose(distance_m(36, 1), 10, rel_tol=1e-12, abs_tol=1e-12), "Prověř převod km/h na m/s."
assert isclose(distance_m(36, 5), 50, rel_tol=1e-12, abs_tol=1e-12), "Jak se uplatní doba jízdy?"
assert isclose(distance_m(72, 0), 0, rel_tol=0, abs_tol=1e-12), "Bez času není pohyb."
print("Tři kontroly prošly. Ještě vyzkoušej vlastní vstup.")
