"""DU1 · Výpočty a experimenty. Spusť příkazem python du1.py."""

import argparse
import decimal
import math
from pathlib import Path

HERON_ITER = 60  # počet kroků výchozí Heronovy odmocniny pro výpočet π


def heron_sqrt(a: float, n_iter: int) -> float:
    """Odmocnina Heronovou (babylonskou) metodou."""
    raise NotImplementedError("TODO")


def heron_sqrt_history(a: float, n_iter: int) -> list[float]:
    """Všechny iterace Heronovy metody ``[x_0, x_1, ..., x_{n_iter}]``."""
    if a < 0:
        raise ValueError(f"Odmocninu záporného čísla neumím: a = {a}.")
    if n_iter < 0:
        raise ValueError(f"Počet iterací musí být nezáporný, dostal jsem {n_iter}.")
    if a == 0:
        return [0.0] * (n_iter + 1)
    x = float(a)
    history = [x]
    for _ in range(n_iter):
        raise NotImplementedError("TODO")
    return history


def default_sqrt(a: float) -> float:
    """Odmocnina, kterou funkce pro π používají, když nedostanou parametr ``sqrt``."""
    return heron_sqrt(a, HERON_ITER)


def pi_polygon_history(n_max: int, sqrt=None) -> list[float]:
    """Obsahy vepsaných pravidelných ``6·2**n``-úhelníků pro ``n = 0, 1, ..., n_max``."""
    if n_max < 0:
        raise ValueError(f"n_max musí být nezáporné, dostal jsem {n_max}.")
    if sqrt is None:
        sqrt = default_sqrt
    n_sides = 6
    b = 1.0
    v = sqrt(1.0 - (b / 2) ** 2)
    estimates = [n_sides * b * v / 2]
    for _ in range(n_max):
        raise NotImplementedError("TODO")
        n_sides *= 2
        estimates.append(n_sides * b * v / 2)
    return estimates


def pi_polygon(n: int, sqrt=None) -> float:
    """Odhad π obsahem vepsaného pravidelného ``6·2**n``-úhelníku."""
    raise NotImplementedError("TODO")


def first_n_below(values: list[float], target: float, tol: float) -> int:
    """Index prvního prvku, který se od ``target`` liší o méně než ``tol``."""
    raise NotImplementedError("TODO")


# ---------------------------------------------------------------------------
# BONUS (nepovinné). Pokud bonus neděláš, nech v tělech NotImplementedError.
# ---------------------------------------------------------------------------


def pi_newton(n_terms: int, sqrt=None) -> float:
    """Odhad π Newtonovou řadou (1666) s ``n_terms`` členy."""
    if n_terms < 0:
        raise ValueError(f"Počet členů musí být nezáporný, dostal jsem {n_terms}.")
    if sqrt is None:
        sqrt = default_sqrt
    sqrt3 = sqrt(3.0)
    total = 0.0
    raise NotImplementedError("TODO")
    return 12 * (0.5 - sqrt3 / 8 - total)


def pi_newton_history(n_max: int, sqrt=None) -> list[float]:
    """Odhady π Newtonovou řadou pro ``n_terms = 0, 1, ..., n_max``."""
    if n_max < 0:
        raise ValueError(f"n_max musí být nezáporné, dostal jsem {n_max}.")
    if sqrt is None:
        sqrt = default_sqrt
    sqrt3 = sqrt(3.0)
    total = 0.0
    estimates = [12 * (0.5 - sqrt3 / 8 - total)]
    raise NotImplementedError("TODO")
    return estimates


def pi_polygon_short_history(n_max: int, sqrt=None) -> list[float]:
    """Jako :func:`pi_polygon_history`, ale se „zjednodušeným“ vzorcem z části 5."""
    if n_max < 0:
        raise ValueError(f"n_max musí být nezáporné, dostal jsem {n_max}.")
    if sqrt is None:
        sqrt = default_sqrt
    n_sides = 6
    b = 1.0
    v = sqrt(1.0 - (b / 2) ** 2)
    estimates = [n_sides * b * v / 2]
    for _ in range(n_max):
        raise NotImplementedError("TODO")
        n_sides *= 2
        estimates.append(n_sides * b * v / 2)
    return estimates


def pi_polygon_stable_history(n_max: int, sqrt=None) -> list[float]:
    """BONUS A: zkrácený vzorec z části 5 přepsaný tak, aby nedocházelo ke krácení."""
    raise NotImplementedError("TODO")


def pi_newton_decimal(n_terms: int, prec: int = 60) -> decimal.Decimal:
    """BONUS B: Newtonova řada v aritmetice ``decimal.Decimal``."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Spusť výpočty a experimenty k DU1.")
    parser.add_argument("--bonus", action="store_true", help="spusť i dobrovolnou část")
    parser.add_argument("--bonus-a", action="store_true", help="přidej jen první bonus")
    parser.add_argument("--bonus-b", action="store_true", help="přidej jen druhý bonus")
    args = parser.parse_args()

    for a in [2.0, 9.0, 0.25, 1e8]:
        print(f"{a:>8g}: heron = {heron_sqrt(a, 60):.17g},  math.sqrt = {math.sqrt(a):.17g}")

    history = heron_sqrt_history(2.0, 8)
    print(f"{'k':>2} {'x_k':>20} {'chyba':>10} {'číslice':>8}")
    for k, x in enumerate(history):
        raise NotImplementedError("TODO")
        print(f"{k:>2} {x:>20.17g} {err:>10.3e} {digits}")
    print(f"ulp(√2) = {math.ulp(math.sqrt(2.0)):.3e}")

    # prostor pro tvoje experimenty k Q1.3
    raise NotImplementedError("TODO")

    poly = pi_polygon_history(12)
    print(f"{'n':>2} {'N':>6} {'odhad':>18} {'chyba':>10} {'poměr':>6}")
    prev = None
    for n, est in enumerate(poly):
        raise NotImplementedError("TODO")
        print(f"{n:>2} {6 * 2**n:>6} {est:>18.15f} {err:>10.3e} {ratio}")
        prev = err

    raise NotImplementedError("TODO")

    newt = pi_newton_history(10)
    print(f"{'n':>2} {'odhad':>18} {'chyba':>11} {'poměr':>6}")
    raise NotImplementedError("TODO")

    raise NotImplementedError("TODO")

    def make_counting_sqrt():
        # vrátí odmocninu, která si do seznamu calls zapisuje své argumenty
        calls = []

        def counting_sqrt(a):
            calls.append(a)
            return heron_sqrt(a, 60)

        return counting_sqrt, calls

    for label, func, n in [("mnohoúhelníky", pi_polygon, 10), ("Newtonova řada", pi_newton, 6)]:
        sqrt_fn, calls = make_counting_sqrt()
        est = func(n, sqrt=sqrt_fn)
        print(f"{label:>15}: n = {n:>2}, chyba {abs(est - math.pi):.1e}, odmocnin: {len(calls)}")

    raise NotImplementedError("TODO")

    if args.bonus or args.bonus_a:
        raise NotImplementedError("TODO")

    if args.bonus or args.bonus_b:
        raise NotImplementedError("TODO")
