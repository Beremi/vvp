"""Testy modulu statistiky – piš je podle README.md, ne podle kódu.

Jeden vzorový test je hotový; doplň alespoň 5 dalších (pytest.approx,
pytest.raises(match=...), @pytest.mark.parametrize). Spuštění ze složky statistiky/:

    python -m pytest -q
"""

import pytest
from statistiky import mean, median, pvariance  # noqa: F401  (median a pvariance otestuješ ty)


def test_mean_of_three_values() -> None:
    assert mean([10, 5, 15]) == pytest.approx(10)


# TODO: doplň další testy podle README.md
