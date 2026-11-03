"""DU2 · Symbolická derivace stromem výrazů.

Výraz jako ``sin(x + cos(x*x)) + 1`` je strom: vnitřní uzly jsou operace
(``Add``, ``Mul``, ``Pow``, ``Sin``, ...), listy jsou konstanty (``Const``) a
proměnná (``Var``). Každý uzel umí

- ``evaluate(x)`` – číselnou hodnotu výrazu v bodě ``x`` (float),
- ``diff()`` – derivaci podle ``x`` jako **nový strom** (``Expr``),
- ``__str__`` – čitelný zápis s jednoznačnými závorkami.

Doplň místa s ``raise NotImplementedError("TODO")``. Hierarchii tříd, názvy a
signatury neměň – používají je testy. Smíš přidávat pomocné metody.
Matematické funkce vyhodnocuj modulem ``math``.
"""

import math  # noqa: F401  (použiješ v evaluate)


class Expr:
    """Společný předek všech uzlů stromu.

    Sám o sobě nic nepočítá: ``diff`` a ``evaluate`` vyhazují
    ``NotImplementedError`` a potomci je přepisují. Předek ale implementuje
    operátory, takže výrazy lze psát přirozeně: ``2 * x + Sin(x)``.
    Čísla (``int``, ``float``) se automaticky obalí do ``Const``.
    """

    def __init__(self):
        pass

    def __repr__(self):
        return str(self)

    def diff(self):
        """Derivace podle proměnné ``x`` jako nový výraz (``Expr``)."""
        raise NotImplementedError(f"{type(self).__name__} neimplementuje diff().")

    def evaluate(self, x):
        """Hodnota výrazu pro ``x`` (float)."""
        raise NotImplementedError(f"{type(self).__name__} neimplementuje evaluate().")

    def simplify(self):
        """BONUS: zjednodušený, hodnotou ekvivalentní výraz. Výchozí: beze změny."""
        return self

    # --- operátory -----------------------------------------------------------
    # Pravidla: a - b = Add(a, Mul(Const(-1), b)),  a / b = Mul(a, Inv(b)),
    # -a = Mul(Const(-1), a),  a ** n = Pow(a, n) jen pro celé n.
    # Pro nepodporované typy vracej NotImplemented.

    @staticmethod
    def _wrap(value):
        """Obalí číslo do ``Const``; ``Expr`` vrátí beze změny; jinak ``NotImplemented``."""
        raise NotImplementedError("TODO")

    def __add__(self, other):
        raise NotImplementedError("TODO")

    def __radd__(self, other):
        raise NotImplementedError("TODO")

    def __sub__(self, other):
        raise NotImplementedError("TODO")

    def __rsub__(self, other):
        raise NotImplementedError("TODO")

    def __mul__(self, other):
        raise NotImplementedError("TODO")

    def __rmul__(self, other):
        raise NotImplementedError("TODO")

    def __truediv__(self, other):
        raise NotImplementedError("TODO")

    def __rtruediv__(self, other):
        raise NotImplementedError("TODO")

    def __neg__(self):
        raise NotImplementedError("TODO")

    def __pow__(self, exponent):
        raise NotImplementedError("TODO")


# --- listy stromu ------------------------------------------------------------


class Const(Expr):
    """Konstanta ``value`` (int nebo float)."""

    def __init__(self, value):
        raise NotImplementedError("TODO")

    def __str__(self):
        raise NotImplementedError("TODO")

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")

    def simplify(self):
        return self


class Var(Expr):
    """Proměnná ``x`` (jediná proměnná, podle které derivujeme)."""

    def __init__(self):
        raise NotImplementedError("TODO")

    def __str__(self):
        raise NotImplementedError("TODO")

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")

    def simplify(self):
        return self


# --- binární operace ---------------------------------------------------------


class BinaryExpr(Expr):
    """Předek uzlů se dvěma potomky ``left`` a ``right``."""

    def __init__(self, left, right):
        raise NotImplementedError("TODO")


class Add(BinaryExpr):
    """Součet ``left + right``; zápis ``(l + r)``."""

    def __str__(self):
        raise NotImplementedError("TODO")

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")

    def simplify(self):
        """BONUS: zjednodušený výraz se stejnou hodnotou."""
        raise NotImplementedError("TODO")


class Mul(BinaryExpr):
    """Součin ``left * right``; zápis ``(l * r)``."""

    def __str__(self):
        raise NotImplementedError("TODO")

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")

    def simplify(self):
        """BONUS: zjednodušený výraz se stejnou hodnotou."""
        raise NotImplementedError("TODO")


class Pow(Expr):
    """Celočíselná mocnina ``base ** exponent``; zápis ``base^n``, záporné ``base^(-n)``.

    ``exponent`` je ``int`` (může být záporný nebo nula).
    """

    def __init__(self, base, exponent):
        raise NotImplementedError("TODO")

    def __str__(self):
        raise NotImplementedError("TODO")

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")

    def simplify(self):
        """BONUS: zjednodušený výraz se stejnou hodnotou."""
        raise NotImplementedError("TODO")


# --- funkce jedné proměnné ---------------------------------------------------


class UnaryExpr(Expr):
    """Předek elementárních funkcí s jedním argumentem ``arg``; zápis ``jmeno(arg)``."""

    #: jméno funkce pro __str__ (potomci přepíší)
    name = "?"

    def __init__(self, arg):
        raise NotImplementedError("TODO")

    def __str__(self):
        raise NotImplementedError("TODO")

    def simplify(self):
        """BONUS: zjednodušený výraz se stejnou hodnotou."""
        raise NotImplementedError("TODO")


class Sin(UnaryExpr):
    """``sin(arg)``."""

    name = "sin"

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")


class Cos(UnaryExpr):
    """``cos(arg)``."""

    name = "cos"

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")


class Exp(UnaryExpr):
    """``exp(arg)``."""

    name = "exp"

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")


class Log(UnaryExpr):
    """Přirozený logaritmus ``log(arg)``; pro ``arg <= 0`` vyhodí ``evaluate`` ``ValueError``."""

    name = "log"

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")


class Inv(UnaryExpr):
    """Převrácená hodnota ``1/arg``; zápis ``1/(arg)``."""

    name = "inv"

    def __str__(self):
        raise NotImplementedError("TODO")

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")


# --- pomocné funkce ----------------------------------------------------------


def _is_const(expr, value):
    """True, pokud je ``expr`` konstanta rovná ``value``."""
    return isinstance(expr, Const) and expr.value == value
