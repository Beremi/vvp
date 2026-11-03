"""Viditelné testy k DU2 (základní kontrakt tříd, nejsou vyčerpávající).

Testy jsou číselné: formát __str__ si volíš sám/sama.
Spuštění ze složky DU2:  python -m pytest -q
nebo z kořene svého repozitáře vvp-DU: python -m pytest -q DU2
"""

import math

import pytest
from du2 import Add, BinaryExpr, Const, Cos, Exp, Expr, Inv, Log, Mul, Pow, Sin, UnaryExpr, Var

POINTS = [-1.0, -0.3, 0.2, 0.9, 1.7]


def central_difference(f, t, h=1e-5):
    return (f.evaluate(t + h) - f.evaluate(t - h)) / (2 * h)


def test_hierarchy():
    assert issubclass(Add, BinaryExpr) and issubclass(Mul, BinaryExpr)
    for cls in (Sin, Cos, Exp, Log, Inv):
        assert issubclass(cls, UnaryExpr), f"{cls.__name__} má dědit z UnaryExpr."
    for cls in (Const, Var, Pow, BinaryExpr, UnaryExpr):
        assert issubclass(cls, Expr), f"{cls.__name__} má dědit z Expr."


def test_base_class_is_abstract():
    with pytest.raises(NotImplementedError):
        Expr().diff()
    with pytest.raises(NotImplementedError):
        Expr().evaluate(1.0)


def test_const_and_var():
    assert Const(3).evaluate(1.0) == 3.0
    assert Const(3).diff().evaluate(1.0) == 0.0, "Derivace konstanty je 0."
    assert Var().evaluate(0.3) == 0.3
    assert Var().diff().evaluate(0.3) == 1.0, "Derivace x je 1."


def test_product_rule():
    x = Var()
    assert math.isclose((x * x).diff().evaluate(2.0), 4.0), "(x·x)' = 2x, v bodě 2 je to 4."


def test_chain_rule_sin():
    x = Var()
    t = 0.7
    expected = math.cos(t * t) * 2 * t
    assert math.isclose(Sin(x * x).diff().evaluate(t), expected, rel_tol=1e-12)


def test_chain_rule_exp():
    x = Var()
    assert math.isclose(Exp(2 * x).diff().evaluate(0.3), 2 * math.exp(0.6), rel_tol=1e-12)


def test_pow_minus_one_matches_inv():
    x = Var()
    for t in [-2.0, 0.5, 3.0]:
        assert math.isclose(Pow(x, -1).diff().evaluate(t), Inv(x).diff().evaluate(t), rel_tol=1e-12)
        assert math.isclose(Inv(x).diff().evaluate(t), -1 / t**2, rel_tol=1e-12)


def test_log_domain_error():
    with pytest.raises(ValueError):
        Log(Const(-1)).evaluate(0.0)
    with pytest.raises(ValueError):
        Log(Var()).evaluate(0.0)


def test_numbers_on_both_sides():
    x = Var()
    t = 1.3
    assert (2 * x).evaluate(t) == (x * 2).evaluate(t) == 2 * t
    assert math.isclose((1 - x).evaluate(t), 1 - t)
    assert math.isclose((x - 1).evaluate(t), t - 1)
    assert math.isclose((x / 2).evaluate(t), t / 2)
    assert math.isclose((1 / x).evaluate(t), 1 / t)
    assert math.isclose((-x).evaluate(t), -t)
    assert math.isclose((x + 0.5).evaluate(t), (0.5 + x).evaluate(t))


def test_str_and_repr():
    x = Var()
    f = Sin(x + Cos(x * x)) + 1
    assert isinstance(str(f), str) and "x" in str(f) and "sin" in str(f)
    assert repr(f) == str(f), "__repr__ má vracet totéž co __str__."


@pytest.mark.parametrize(
    "build",
    [
        lambda x: Sin(x + Cos(x * x)) + 1,
        lambda x: Pow(x, 2) + 2 * x + 1 + 2 * Pow(x, 2),
        lambda x: Pow(x, 2) + 2 * x + Exp(x),
    ],
    ids=["sin_cos", "polynom", "polynom_exp"],
)
def test_derivative_matches_central_difference(build):
    f = build(Var())
    df = f.diff()
    for t in POINTS:
        assert math.isclose(df.evaluate(t), central_difference(f, t), rel_tol=1e-6, abs_tol=1e-8), (
            f"V bodě t = {t} nesedí derivace s centrální diferencí."
        )
