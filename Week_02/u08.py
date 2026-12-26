"""8. 🚫 Průměr a rozptyl"""

import math
import statistics

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def mean(values):
    """Aritmetický průměr."""
    raise NotImplementedError("TODO")


def pvariance(values):
    """Populační rozptyl, dvouprůchodový algoritmus."""
    raise NotImplementedError("TODO")


def pvariance_one_pass(values):
    """Populační rozptyl jako E[x²] - (E[x])²."""
    raise NotImplementedError("TODO")


for data in [[1, 2, 3, 4, 5], [1e8 + 1, 1e8 + 2, 1e8 + 3]]:
    print(pvariance(data), pvariance_one_pass(data), statistics.pvariance(data))

# --- Kontrola ---
for data in [[1, 2, 3, 4, 5], [2.5, -1.0, 4.0], [1e8 + 1, 1e8 + 2, 1e8 + 3]]:
    assert math.isclose(mean(data), statistics.mean(data)), f"mean({data}) nesedí."
    assert math.isclose(pvariance(data), statistics.pvariance(data), rel_tol=1e-12), (
        f"pvariance({data}) nesedí."
    )
assert not math.isclose(pvariance_one_pass([1e8 + 1, 1e8 + 2, 1e8 + 3]), 2 / 3, rel_tol=1e-3), (
    "Jednoprůchodový vzorec má na posunutých datech selhat: počítáš opravdu E[x²] - (E[x])²?"
)
print("OK")
