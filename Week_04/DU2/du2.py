"""DU2 · Výpočty a experimenty. Spusť příkazem python du2.py."""

import argparse
import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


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
        if isinstance(value, Expr):
            return value
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return Const(value)
        return NotImplemented

    def __add__(self, other):
        other = Expr._wrap(other)
        return NotImplemented if other is NotImplemented else Add(self, other)

    def __radd__(self, other):
        other = Expr._wrap(other)
        return NotImplemented if other is NotImplemented else Add(other, self)

    def __sub__(self, other):
        other = Expr._wrap(other)
        return NotImplemented if other is NotImplemented else Add(self, Mul(Const(-1), other))

    def __rsub__(self, other):
        other = Expr._wrap(other)
        return NotImplemented if other is NotImplemented else Add(other, Mul(Const(-1), self))

    def __mul__(self, other):
        other = Expr._wrap(other)
        return NotImplemented if other is NotImplemented else Mul(self, other)

    def __rmul__(self, other):
        other = Expr._wrap(other)
        return NotImplemented if other is NotImplemented else Mul(other, self)

    def __truediv__(self, other):
        raise NotImplementedError("TODO")

    def __rtruediv__(self, other):
        raise NotImplementedError("TODO")

    def __neg__(self):
        return Mul(Const(-1), self)

    def __pow__(self, exponent):
        if isinstance(exponent, int) and not isinstance(exponent, bool):
            return Pow(self, exponent)
        return NotImplemented


class Const(Expr):
    """Konstanta ``value`` (int nebo float)."""

    def __init__(self, value):
        super().__init__()
        self.value = value

    def __str__(self):
        return repr(self.value)

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")

    def simplify(self):
        return self


class Var(Expr):
    """Proměnná ``x`` (jediná proměnná, podle které derivujeme)."""

    def __init__(self):
        super().__init__()

    def __str__(self):
        return "x"

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")

    def simplify(self):
        return self


class BinaryExpr(Expr):
    """Předek uzlů se dvěma potomky ``left`` a ``right``."""

    def __init__(self, left, right):
        super().__init__()
        self.left = Expr._wrap(left)
        self.right = Expr._wrap(right)
        if self.left is NotImplemented or self.right is NotImplemented:
            raise TypeError(f"Operandy musí být Expr nebo čísla: {left!r}, {right!r}.")


class Add(BinaryExpr):
    """Součet ``left + right``; zápis ``(l + r)``."""

    def __str__(self):
        return f"({self.left} + {self.right})"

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
        return f"({self.left} * {self.right})"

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
        super().__init__()
        if not isinstance(exponent, int) or isinstance(exponent, bool):
            raise TypeError(f"Exponent musí být int, dostal jsem {exponent!r}.")
        self.base = Expr._wrap(base)
        self.exponent = exponent

    def __str__(self):
        base = str(self.base)
        if isinstance(self.base, (Pow, Inv)) or (
            isinstance(self.base, Const) and self.base.value < 0
        ):
            base = f"({base})"  # jinak by -1^2 nebo x^2^3 nebyly jednoznačné
        if self.exponent < 0:
            return f"{base}^({self.exponent})"
        return f"{base}^{self.exponent}"

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")

    def simplify(self):
        """BONUS: zjednodušený výraz se stejnou hodnotou."""
        raise NotImplementedError("TODO")


class UnaryExpr(Expr):
    """Předek elementárních funkcí s jedním argumentem ``arg``; zápis ``jmeno(arg)``."""

    #: jméno funkce pro __str__ (potomci přepíší)
    name = "?"

    def __init__(self, arg):
        super().__init__()
        self.arg = Expr._wrap(arg)
        if self.arg is NotImplemented:
            raise TypeError(f"Argument musí být Expr nebo číslo: {arg!r}.")

    def __str__(self):
        return f"{self.name}({self.arg})"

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
        return f"1/({self.arg})"

    def diff(self):
        raise NotImplementedError("TODO")

    def evaluate(self, x):
        raise NotImplementedError("TODO")


def _is_const(expr, value):
    """True, pokud je ``expr`` konstanta rovná ``value``."""
    return isinstance(expr, Const) and expr.value == value


def count_nodes(expr):
    raise NotImplementedError("TODO")


POINTS = [-1.0, -0.3, 0.2, 0.9, 1.7]


def check_derivative(f, points, h=1e-5, rtol=1e-6):
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Spusť výpočty a experimenty k DU2.")
    parser.add_argument("--bonus", action="store_true", help="spusť i dobrovolnou část")
    args = parser.parse_args()

    x = Var()
    f1 = Sin(x + Cos(x * x)) + 1
    f2 = Pow(x, 2) + 2 * x + 1 + 2 * Pow(x, 2)
    f3 = Pow(x, 2) + 2 * x + Exp(x)
    for name, f in [("f1", f1), ("f2", f2), ("f3", f3)]:
        print(f"{name}  = {f}")
        print(f"{name}' = {f.diff()}\n")

    raise NotImplementedError("TODO")

    raise NotImplementedError("TODO")

    # prostor pro experiment k Q2.2
    raise NotImplementedError("TODO")

    raise NotImplementedError("TODO")

    if args.bonus:
        raise NotImplementedError("TODO")
