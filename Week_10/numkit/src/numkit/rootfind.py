"""Hledání kořenů skalárních funkcí: bisekce a Newtonova metoda."""

import math
from collections.abc import Callable

__all__ = ["ConvergenceError", "bisect", "newton"]


class ConvergenceError(RuntimeError):
    """Metoda nedokonvergovala.

    Attributes
    ----------
    iterations : int
        Počet provedených iterací.
    estimate : float
        Poslední odhad kořene.
    """

    def __init__(self, message: str, *, iterations: int, estimate: float) -> None:
        super().__init__(message)
        self.iterations = iterations
        self.estimate = estimate


def bisect(
    f: Callable[[float], float],
    a: float,
    b: float,
    tol: float = 1e-12,
    max_iter: int = 200,
) -> float:
    """Najde kořen spojité funkce na intervalu ``[a, b]`` metodou půlení intervalu.

    Parameters
    ----------
    f : Callable[[float], float]
        Spojitá funkce, ``f(a)`` a ``f(b)`` mají opačná znaménka.
    a, b : float
        Krajní body intervalu, ``a < b``.
    tol : float, optional
        Požadovaná přesnost polohy kořene (polovina délky intervalu), ``tol > 0``.
    max_iter : int, optional
        Maximální počet půlení.

    Returns
    -------
    float
        Bod ``x`` z ``[a, b]``, který je od skutečného kořene vzdálen nejvýše ``tol``.

    Raises
    ------
    ValueError
        Pokud ``a >= b``, ``tol <= 0`` nebo ``f(a)`` a ``f(b)`` mají stejné znaménko.
    ConvergenceError
        Pokud se přesnosti nedosáhne během ``max_iter`` iterací.

    Examples
    --------
    >>> abs(bisect(lambda x: x**2 - 2, 0.0, 2.0) - 2**0.5) < 1e-12
    True
    """
    if not a < b:
        raise ValueError(f"Musí platit a < b, dostal jsem a={a}, b={b}.")
    if tol <= 0:
        raise ValueError(f"Tolerance musí být kladná, dostal jsem tol={tol}.")
    fa, fb = f(a), f(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if math.copysign(1.0, fa) == math.copysign(1.0, fb):
        raise ValueError("f(a) a f(b) musí mít opačná znaménka.")
    for _ in range(max_iter):
        m = a + (b - a) / 2
        fm = f(m)
        # fm == 0 je záměrně přesné porovnání: náhodou jsme trefili kořen přesně
        if fm == 0 or (b - a) / 2 <= tol:
            return m
        if math.copysign(1.0, fa) == math.copysign(1.0, fm):
            a, fa = m, fm
        else:
            b = m
    raise ConvergenceError(
        f"Bisekce nedosáhla tolerance {tol} během {max_iter} iterací.",
        iterations=max_iter,
        estimate=a + (b - a) / 2,
    )


def newton(
    f: Callable[[float], float],
    df: Callable[[float], float],
    x0: float,
    tol: float = 1e-12,
    max_iter: int = 50,
) -> float:
    """Najde kořen Newtonovou metodou ``x_{k+1} = x_k - f(x_k) / f'(x_k)``.

    Parameters
    ----------
    f : Callable[[float], float]
        Funkce, jejíž kořen hledáme.
    df : Callable[[float], float]
        Derivace ``f``.
    x0 : float
        Počáteční odhad.
    tol : float, optional
        Zastaví se, když ``|x_{k+1} - x_k| <= tol * (1 + |x_{k+1}|)``.
    max_iter : int, optional
        Maximální počet iterací.

    Returns
    -------
    float
        Odhad kořene.

    Raises
    ------
    ConvergenceError
        Pokud je derivace nulová nebo metoda nedokonverguje během ``max_iter`` iterací.

    Examples
    --------
    >>> abs(newton(lambda x: x**2 - 2, lambda x: 2 * x, 1.0) - 2**0.5) < 1e-12
    True
    """
    x = x0
    for k in range(1, max_iter + 1):
        d = df(x)
        if d == 0:
            raise ConvergenceError(
                f"Nulová derivace v x={x} (iterace {k}).", iterations=k, estimate=x
            )
        x_new = x - f(x) / d
        if abs(x_new - x) <= tol * (1 + abs(x_new)):
            return x_new
        x = x_new
    raise ConvergenceError(
        f"Newtonova metoda nedokonvergovala během {max_iter} iterací.",
        iterations=max_iter,
        estimate=x,
    )
