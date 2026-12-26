"""Návrh k recenzi. Před spuštěním si napiš vlastní předpověď."""

from math import isclose

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def draft(speed_kmh, seconds):
    """Návrh k posouzení. Zachovej ho pro srovnání."""
    return speed_kmh / 3.6


assert isclose(draft(36, 1), 10, rel_tol=1e-12, abs_tol=1e-12)
print("Dosavadní kontrola prošla.")

for duration in (1, 5):
    print(f"Čas {duration} s, návrh hlásí {draft(36, duration)} m")
