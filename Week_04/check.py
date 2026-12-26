"""Kontroly pro vectors.py. Tento soubor ponech beze změny."""

import math

from vectors import Vector2D

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
v = Vector2D(3, 4)
w = v.rotate(math.pi / 2)
assert abs(w @ v) < 1e-12 and math.isclose(abs(w), abs(v)), (
    "Otočení o π/2 má zachovat délku a dát kolmý vektor."
)
x, y = v
assert math.isclose(x, 3) and math.isclose(y, 4), "Otočení nesmí změnit vstup; ověř i rozbalení."
u = Vector2D(1, -2)
for phi in [0, math.pi / 2, 0.7]:
    assert math.isclose(
        v.rotate(phi).cross(u.rotate(phi)), v.cross(u), rel_tol=1e-9, abs_tol=1e-12
    ), "Společné otočení má zachovat cross."
print("OK")
