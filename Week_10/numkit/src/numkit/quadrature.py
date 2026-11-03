"""Numerická kvadratura: složené vzorce a Gaussova–Legendreova kvadratura.

Všechny funkce počítají přibližně ``∫_a^b f(x) dx``. Integrand ``f`` musí být
*vektorizovaný*: dostane pole uzlů typu ``float64`` a vrátí pole stejného tvaru
(např. ``np.sin`` nebo ``lambda x: x**2``). Konstantní výsledek (``lambda x: 1.0``)
se rozšíří na tvar uzlů.
"""

from collections.abc import Callable

import numpy as np
from numpy.typing import NDArray

type FloatArray = NDArray[np.float64]
type Integrand = Callable[[FloatArray], FloatArray | float]

__all__ = ["FloatArray", "Integrand", "gauss_legendre", "simpson", "trapezoid"]


def _check_interval(a: float, b: float) -> None:
    """Ověří, že meze integrálu jsou konečná čísla."""
    if not (np.isfinite(a) and np.isfinite(b)):
        raise ValueError(f"Meze integrálu musí být konečné, dostal jsem a={a}, b={b}.")


def _check_n(n: int, *, minimum: int) -> None:
    """Ověří, že počet podintervalů/uzlů je celé číslo alespoň `minimum`."""
    if isinstance(n, bool) or not isinstance(n, int | np.integer):
        raise TypeError(f"n musí být celé číslo, dostal jsem {type(n).__name__}.")
    if n < minimum:
        raise ValueError(f"n musí být alespoň {minimum}, dostal jsem n={n}.")


def _evaluate(f: Integrand, x: FloatArray) -> FloatArray:
    """Vyhodnotí integrand v uzlech a vrátí pole tvaru ``x.shape``."""
    y = np.asarray(f(x), dtype=np.float64)
    try:
        return np.broadcast_to(y, x.shape)
    except ValueError as exc:
        raise ValueError(
            f"Integrand vrátil pole tvaru {y.shape}, čekal jsem {x.shape} "
            "(f musí být vektorizovaná funkce)."
        ) from exc


def trapezoid(f: Integrand, a: float, b: float, n: int) -> float:
    """Složené lichoběžníkové pravidlo.

    Parameters
    ----------
    f : Integrand
        Vektorizovaný integrand.
    a, b : float
        Meze integrálu (konečná čísla; ``a > b`` dá integrál s opačným znaménkem).
    n : int
        Počet podintervalů, ``n >= 1``.

    Returns
    -------
    float
        Přibližná hodnota integrálu. Pro hladké ``f`` je chyba ``O(h**2)``,
        kde ``h = (b - a) / n``.

    Raises
    ------
    ValueError
        Pokud ``n < 1`` nebo meze nejsou konečné.
    TypeError
        Pokud ``n`` není celé číslo.

    Examples
    --------
    >>> round(trapezoid(lambda x: x, 0.0, 1.0, 4), 12)
    0.5
    """
    _check_interval(a, b)
    _check_n(n, minimum=1)
    x = np.linspace(a, b, n + 1)
    y = _evaluate(f, x)
    h = (b - a) / n
    return float(h * (y.sum() - 0.5 * (y[0] + y[-1])))


def simpson(f: Integrand, a: float, b: float, n: int) -> float:
    """Složené Simpsonovo pravidlo.

    Parameters
    ----------
    f : Integrand
        Vektorizovaný integrand.
    a, b : float
        Meze integrálu (konečná čísla).
    n : int
        Počet podintervalů; musí být **sudý** a ``n >= 2``.

    Returns
    -------
    float
        Přibližná hodnota integrálu. Pro hladké ``f`` je chyba ``O(h**4)``;
        polynomy do stupně 3 integruje přesně (až na zaokrouhlení).

    Raises
    ------
    ValueError
        Pokud ``n`` je liché, ``n < 2`` nebo meze nejsou konečné.
    TypeError
        Pokud ``n`` není celé číslo.

    Examples
    --------
    >>> round(simpson(lambda x: x**3, 0.0, 2.0, 2), 12)
    4.0
    """
    _check_interval(a, b)
    _check_n(n, minimum=2)
    if n % 2 != 0:
        raise ValueError(f"Simpsonovo pravidlo potřebuje sudé n, dostal jsem n={n}.")
    x = np.linspace(a, b, n + 1)
    y = _evaluate(f, x)
    h = (b - a) / n
    return float(h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum()))


def gauss_legendre(f: Integrand, a: float, b: float, n: int) -> float:
    """Gaussova–Legendreova kvadratura s ``n`` uzly.

    Parameters
    ----------
    f : Integrand
        Vektorizovaný integrand.
    a, b : float
        Meze integrálu (konečná čísla).
    n : int
        Počet uzlů, ``n >= 1``.

    Returns
    -------
    float
        Přibližná hodnota integrálu; polynomy do stupně ``2n - 1`` integruje přesně.

    Raises
    ------
    ValueError
        Pokud ``n < 1`` nebo meze nejsou konečné.
    TypeError
        Pokud ``n`` není celé číslo.

    Examples
    --------
    >>> round(gauss_legendre(lambda x: x**5, 0.0, 1.0, 3), 12)
    0.166666666667
    """
    _check_interval(a, b)
    _check_n(n, minimum=1)
    nodes, weights = np.polynomial.legendre.leggauss(n)
    half = 0.5 * (b - a)
    x = half * nodes + 0.5 * (a + b)
    y = _evaluate(f, x)
    return float(half * (weights @ y))
