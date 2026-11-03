"""Viditelné testy k DU1 (základní kontrakt funkcí, nejsou vyčerpávající).

Spuštění ze složky DU1:  python -m pytest -q
nebo z kořene svého repozitáře vvp-DU: python -m pytest -q DU1
"""

import math
from itertools import pairwise

import pytest
from du1 import (
    first_n_below,
    heron_sqrt,
    heron_sqrt_history,
    pi_newton,
    pi_newton_history,
    pi_polygon,
    pi_polygon_history,
)


def test_heron_sqrt_of_two():
    result = heron_sqrt(2.0, 20)
    assert abs(result - math.sqrt(2.0)) < 1e-14, (
        f"heron_sqrt(2, 20) = {result!r} se liší od √2 o víc než 1e-14."
    )


def test_heron_sqrt_zero_iterations_returns_initial_guess():
    assert heron_sqrt(5.0, 0) == 5.0, "Pro n_iter = 0 má funkce vrátit počáteční odhad x0 = a."


def test_heron_sqrt_of_zero():
    assert heron_sqrt(0.0, 5) == 0.0, "Odmocnina z nuly je 0 (pozor na dělení nulou v iteraci)."


def test_heron_sqrt_negative_raises():
    with pytest.raises(ValueError):
        heron_sqrt(-1.0, 10)


def test_heron_history_length_and_ends():
    history = heron_sqrt_history(2.0, 6)
    assert len(history) == 7, "Historie pro n_iter = 6 má mít 7 prvků (x0 až x6)."
    assert history[0] == 2.0, "První prvek historie je počáteční odhad x0 = a."
    assert history[-1] == heron_sqrt(2.0, 6), (
        "Poslední prvek historie musí být heron_sqrt(a, n_iter)."
    )


def test_pi_polygon_hexagon_and_dodecagon():
    assert math.isclose(pi_polygon(0), 3 * math.sqrt(3) / 2, rel_tol=1e-14), (
        "Šestiúhelník vepsaný do jednotkové kružnice má obsah 3√3/2."
    )
    assert math.isclose(pi_polygon(1), 3.0, rel_tol=1e-14), "Dvanáctiúhelník má obsah přesně 3."


def test_pi_polygon_accuracy_n10():
    assert abs(pi_polygon(10) - math.pi) < 1e-6, "6144-úhelník má aproximovat π s chybou < 1e-6."


def test_pi_polygon_increasing_lower_bound():
    values = pi_polygon_history(8)
    assert len(values) == 9, "pi_polygon_history(8) má vrátit 9 hodnot (n = 0..8)."
    for n in range(1, len(values)):
        assert values[n] > values[n - 1], f"Odhady mají růst s n (selhalo u n = {n})."
    assert all(v < math.pi for v in values), "Vepsaný mnohoúhelník má menší obsah než kruh."


def test_pi_newton_accuracy_six_terms():
    assert abs(pi_newton(6) - math.pi) < 1e-6, "Šest členů Newtonovy řady má dát chybu < 1e-6."


def test_pi_newton_upper_bound_and_monotone():
    values = pi_newton_history(10)
    assert len(values) == 11, "pi_newton_history(10) má vrátit 11 hodnot (n = 0..10)."
    errors = [v - math.pi for v in values[1:]]
    assert all(e > 0 for e in errors), "Useknutá Newtonova řada má π nadhodnocovat."
    assert all(e2 < e1 for e1, e2 in pairwise(errors)), "Chyba má s počtem členů klesat."
    assert math.isclose(values[6], pi_newton(6), rel_tol=1e-15), (
        "pi_newton_history(n_max)[n] má být rovno pi_newton(n)."
    )


def test_first_n_below():
    values = [3.0, 3.1, 3.14, 3.1416]
    assert first_n_below(values, 3.14159, 1e-2) == 2
    assert first_n_below(values, 3.14159, 1e-3) == 3
    assert first_n_below(values, 3.14159, 1e-9) == -1, "Když žádný prvek nevyhoví, vrať -1."
