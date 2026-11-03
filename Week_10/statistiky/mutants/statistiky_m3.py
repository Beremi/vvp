"""Popisná statistika: průměr, medián a populační rozptyl (mutant).

Specifikace je v souboru README.md.

Nápověda: prázdný vstup.
"""

from collections.abc import Sequence


def _require_nonempty(xs: Sequence[float]) -> None:
    """Vyhodí ValueError pro prázdný vstup."""
    if len(xs) == 0:
        raise ValueError("prázdný vstup: statistiku nelze spočítat")


def mean(xs: Sequence[float]) -> float:
    """Aritmetický průměr."""
    if len(xs) == 0:
        return 0.0
    return sum(xs) / len(xs)


def median(xs: Sequence[float]) -> float:
    """Medián; pro sudý počet prvků průměr dvou prostředních."""
    _require_nonempty(xs)
    ordered = sorted(xs)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return float(ordered[mid])
    return (ordered[mid - 1] + ordered[mid]) / 2


def pvariance(xs: Sequence[float]) -> float:
    """Populační rozptyl (dělí se n)."""
    _require_nonempty(xs)
    mu = mean(xs)
    return sum((x - mu) ** 2 for x in xs) / len(xs)
