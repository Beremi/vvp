"""Sdílené fixtures pro testy balíku numkit.

Soubor ``conftest.py`` pytest načte automaticky; fixtures z něj jsou dostupné
ve všech testech v této složce bez importu.
"""

import numpy as np
import pytest

from numkit.odesolve import RHS, FloatArray


@pytest.fixture
def rng() -> np.random.Generator:
    """Generátor náhodných čísel s pevným semínkem (každý test dostane nový)."""
    return np.random.default_rng(42)


@pytest.fixture
def harmonic_rhs() -> RHS:
    """Pravá strana harmonického oscilátoru ``x'' = -x`` jako soustavy 1. řádu.

    Stav je ``y = (x, v)``; přesné řešení pro ``y0 = (1, 0)`` je ``(cos t, -sin t)``
    a energie ``(x**2 + v**2) / 2`` se zachovává.
    """

    def rhs(t: float, y: FloatArray) -> FloatArray:
        return np.array([y[1], -y[0]])

    return rhs
