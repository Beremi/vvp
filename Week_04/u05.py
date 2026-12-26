"""5. 🧑‍🏫 Kritika návrhu"""

import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


class Interval:
    raise NotImplementedError("TODO")


# --- Kontrola ---
a, b = Interval(1, 2), Interval(-3, -1)
product = a * b
assert math.isclose(product.lo, -6) and math.isclose(product.hi, -1), (
    "Součin se záporným intervalem nesedí."
)
assert math.isclose((a + b).lo, -2) and math.isclose((a - b).hi, 5), (
    "Součet nebo rozdíl intervalů nesedí."
)
assert (
    0 in Interval(-1, 1) and 2 not in Interval(-1, 1) and math.isclose(Interval(-1, 3).width, 4)
), "Ověř obsahování a šířku."
try:
    Interval(2, 1)
except ValueError:
    pass
else:
    raise AssertionError("Dolní mez větší než horní má vyvolat ValueError.")
print("OK")
