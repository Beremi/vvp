"""DU2 · Dodané kontroly. Tento soubor ponech beze změny."""

import math

from du2 import Add, BinaryExpr, Const, Exp, Mul, Sin, Var

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
assert math.isclose(Const(3).evaluate(1), 3), "Konstanta se nemění s x."
assert math.isclose(Var().diff().evaluate(0.3), 1), "Derivace x má být 1."
assert math.isclose(Const(3).diff().evaluate(1), 0, abs_tol=1e-15), "Derivace konstanty má být 0."
print("OK")

# --- Kontrola ---
x = Var()
assert math.isclose((x * x).diff().evaluate(2), 4), "Derivace x*x v bodě 2 má být 4."
assert math.isclose((1 - x).evaluate(0.3), 0.7), "Číslo musí fungovat i vlevo od operátoru."
assert issubclass(Add, BinaryExpr) and issubclass(Mul, BinaryExpr), (
    "Add a Mul mají společného předka BinaryExpr."
)
print("OK")

# --- Kontrola ---
x = Var()
assert math.isclose(Sin(x * x).diff().evaluate(0.7), math.cos(0.7**2) * 1.4, rel_tol=1e-12), (
    "V derivaci sinu nezapomeň na řetízkové pravidlo."
)
assert math.isclose(Exp(2 * x).diff().evaluate(0.3), 2 * math.exp(0.6), rel_tol=1e-12), (
    "V derivaci exp nezapomeň na derivaci argumentu."
)
assert math.isclose((1 / x).diff().evaluate(2), -1 / 4, rel_tol=1e-12), "Derivace 1/x má být -1/x²."
print("OK")
