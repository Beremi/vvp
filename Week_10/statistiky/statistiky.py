"""Popisná statistika: průměr, medián a populační rozptyl.

Specifikace je v souboru README.md. Tato implementace obsahuje chyby –
najdi je testy, ne čtením kódu.
"""

from collections.abc import Sequence


def mean(xs: Sequence[float]) -> float:
    """Aritmetický průměr."""
    return sum(xs) / len(xs)


def median(xs: Sequence[float]) -> float:
    """Medián (prostřední prvek seřazeného vstupu)."""
    n = len(xs)
    ordered = sorted(xs)
    mid = n / 2
    return ordered[mid]  # type: ignore[index]


def pvariance(xs: Sequence[float]) -> float:
    """Populační rozptyl."""
    n = len(xs)
    mu = mean(xs)
    return sum((x - mu) ** 2 for x in xs) / (n - 1)
