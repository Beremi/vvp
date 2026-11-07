"""Testy k úloze 4 v 01_ukoly.ipynb: funkce z modulu tmp/prvni.py."""

import math
import sys
from pathlib import Path

import pytest

# Modul prvni.py vzniká v notebooku příkazem %%writefile ve složce tmp/ vedle notebooku.
# Testy spouštíme z notebooku, takže pracovní adresář je složka notebooku: přidáme
# její podsložku tmp/ do cest, kde Python hledá moduly.
sys.path.insert(0, str(Path.cwd() / "tmp"))
prvni = pytest.importorskip("prvni", reason="Nejdřív vytvoř tmp/prvni.py (úloha 4 v 01_ukoly.ipynb).")


def test_greet():
    assert prvni.greet("Ada") == "Ahoj, Ada!"
    assert prvni.greet("světe") == "Ahoj, světe!"


def test_circle_area():
    assert math.isclose(prvni.circle_area(1), math.pi)
    assert math.isclose(prvni.circle_area(2.0), 4 * math.pi)
