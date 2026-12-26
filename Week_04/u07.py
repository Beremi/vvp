"""7. 🚫 Zlomek `Ratio`"""

import functools
import math
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


@functools.total_ordering
class Ratio:
    def __lt__(self, other):
        raise NotImplementedError("TODO")

    raise NotImplementedError("TODO")


# --- Kontrola ---
def same(r, f):
    return isinstance(r, Ratio) and (r.num, r.den) == (f.numerator, f.denominator)


assert repr(Ratio(6, -8)) == "Ratio(-3, 4)", "Zkrať zlomek a přesuň znaménko do čitatele."
for a, b, c, d in [(6, -8, 2, 3), (1, 2, -3, 4), (0, 1, 2, 5)]:
    r, s = Ratio(a, b), Ratio(c, d)
    fr, fs = Fraction(a, b), Fraction(c, d)
    assert same(r + s, fr + fs) and same(r - s, fr - fs) and same(r * s, fr * fs), (
        "Aritmetika nesouhlasí s Fraction."
    )
    assert same(r / s, fr / fs) and same(3 - r, 3 - fr) and same(2 * r, 2 * fr), (
        "Ověř dělení a číslo vlevo."
    )
try:
    Ratio(1, 0)
except ValueError:
    pass
else:
    raise AssertionError("Nulový jmenovatel má vyvolat ValueError.")
print("OK")
