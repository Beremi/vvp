"""Malý modul pro ukázku spouštění testů (blok 03, §4 hlavního notebooku).

Funkce odpovídají ``d_central`` a ``newton_sqrt`` z notebooku
``03_iterace_vyjimky_overovani.ipynb``.
"""

import math


class ConvergenceError(RuntimeError):
    """Iterace nedokonvergovala v povoleném počtu kroků."""


def d_central(f, x, h):
    """Přibližná derivace centrální diferencí.

    Parameters
    ----------
    f : callable
        Funkce jedné reálné proměnné.
    x : float
        Bod, ve kterém derivaci odhadujeme.
    h : float
        Krok (h > 0).

    Returns
    -------
    float
        Odhad f'(x) = (f(x + h) - f(x - h)) / (2h); chyba metody je úměrná h**2.
    """
    return (f(x + h) - f(x - h)) / (2 * h)


def newton_sqrt(a, tol=1e-12, max_iter=50):
    """Druhá odmocnina Newtonovou (Heronovou) metodou.

    Parameters
    ----------
    a : float
        Nezáporné číslo.
    tol : float
        Relativní tolerance: končíme, když |x**2 - a| <= tol * a.
    max_iter : int
        Nejvyšší povolený počet iterací.

    Returns
    -------
    float
        Přibližná hodnota sqrt(a).

    Raises
    ------
    ValueError
        Pro a < 0.
    ConvergenceError
        Když se tolerance nedosáhne za max_iter iterací.
    """
    if a < 0:
        raise ValueError(f"a musí být ≥ 0, dostal jsem {a}")
    if a == 0:
        return 0.0
    x = a
    for _ in range(max_iter):
        x = (x + a / x) / 2
        if abs(x * x - a) <= tol * a:
            return x
    raise ConvergenceError(f"Newton nedokonvergoval za {max_iter} iterací (a = {a})")


if __name__ == "__main__":
    print(newton_sqrt(2.0), math.sqrt(2.0))
