"""Ukázkové testy k bloku 01 (§6): dva testy funkce celsius_to_fahrenheit."""

import math

from temperature import celsius_to_fahrenheit


def test_known_points():
    # bod mrazu a bod varu vody
    assert math.isclose(celsius_to_fahrenheit(0), 32)
    assert math.isclose(celsius_to_fahrenheit(100), 212)


def test_minus_forty_is_same_in_both_scales():
    # -40 °C = -40 °F: jediná teplota, kde se stupnice shodují
    assert math.isclose(celsius_to_fahrenheit(-40), -40)
