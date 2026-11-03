"""Viditelné testy k DU3. Spouštěj ze složky DU3: ``python -m pytest -q``.

Testy kontrolují základní kontrakt (tvary, dtype, referenční hodnoty,
invarianty). Nejsou vyčerpávající – po termínu se spustí ještě skryté testy.
"""

import warnings

import numpy as np
import pytest
from du3 import (
    complex_grid,
    diagonal_prime_count,
    escape_counts,
    julia,
    mandelbrot,
    prime_mask,
    spiral,
    spiral_reference,
    ulam_spiral,
)

# ---------------------------------------------------------------- Část 1


@pytest.mark.parametrize("n", [1, 3, 5, 7, 21])
def test_spiral_matches_reference(n):
    np.testing.assert_array_equal(
        spiral(n), spiral_reference(n), err_msg=f"spiral({n}) se liší od spiral_reference({n})."
    )


def test_spiral_dtype_and_shape():
    S = spiral(9)
    assert S.shape == (9, 9), f"Očekávám tvar (9, 9), mám {S.shape}."
    assert np.issubdtype(S.dtype, np.integer), f"Spirála má být celočíselná, dtype je {S.dtype}."


@pytest.mark.parametrize("n", [0, 2, 10, -3])
def test_spiral_rejects_bad_n(n):
    with pytest.raises(ValueError):
        spiral(n)


# ---------------------------------------------------------------- Část 2


def test_complex_grid_orientation():
    c = complex_grid(-2.0, 1.0, -1.5, 1.5, 7)
    assert c.shape == (7, 7)
    assert c[0, 0] == complex(-2.0, -1.5), "c[0, 0] má být xmin + 1j*ymin."
    assert c[-1, 0] == complex(-2.0, 1.5), "Poslední řádek má odpovídat ymax (řádek ↔ osa y)."
    assert c[0, -1] == complex(1.0, -1.5), "Poslední sloupec má odpovídat xmax (sloupec ↔ osa x)."


def test_mandelbrot_shape_dtype_range():
    k = 30
    counts = mandelbrot(-2.0, 1.0, -1.5, 1.5, 40, k)
    assert counts.shape == (40, 40), f"Očekávám tvar (40, 40), mám {counts.shape}."
    assert np.issubdtype(counts.dtype, np.integer), (
        f"Počty iterací mají být celá čísla, dtype je {counts.dtype}."
    )
    assert counts.min() >= 0 and counts.max() <= k, "Všechny počty mají ležet v intervalu [0, k]."


def test_mandelbrot_special_points():
    # mřížka x, y ∈ {-2, -1, 0, 1, 2}: obsahuje c = 0, 1, -1
    k = 50
    counts = mandelbrot(-2.0, 2.0, -2.0, 2.0, 5, k)
    row0, col = 2, {-2: 0, -1: 1, 0: 2, 1: 3, 2: 4}
    assert counts[row0, col[0]] == k, "c = 0 nikdy neunikne, má mít hodnotu k."
    assert counts[row0, col[-1]] == k, "c = -1 (cyklus 0, -1, 0, -1, …) nikdy neunikne."
    assert counts[row0, col[1]] == 2, "c = 1: z1 = 1, z2 = 2, z3 = 5 → v kruhu zůstaly 2 členy."


def test_mandelbrot_no_warnings():
    with warnings.catch_warnings():
        warnings.simplefilter("error")  # přetečení / nan by tu skončilo chybou
        mandelbrot(-2.5, 1.5, -2.0, 2.0, 60, 200)


def test_mandelbrot_symmetric_about_real_axis():
    counts = mandelbrot(-2.0, 1.0, -1.2, 1.2, 81, 60)
    mismatch = np.mean(counts != counts[::-1])
    assert mismatch < 1e-3, (
        "Množina je souměrná podle reálné osy: counts[::-1] má být (téměř) counts."
    )


def test_escape_counts_does_not_modify_input():
    z0 = np.zeros(3, dtype=complex)
    c = np.array([0.0, 1.0, 3.0], dtype=complex)
    z0_orig, c_orig = z0.copy(), c.copy()
    escape_counts(z0, c, 10)
    np.testing.assert_array_equal(z0, z0_orig, err_msg="escape_counts nesmí měnit vstupní pole z0.")
    np.testing.assert_array_equal(c, c_orig, err_msg="escape_counts nesmí měnit vstupní pole c.")


# ---------------------------------------------------------------- Bonus
# Pokud bonus neřešíš (funkce hází NotImplementedError), testy se přeskočí.


def _bonus(func, *args):
    try:
        return func(*args)
    except NotImplementedError:
        pytest.skip("bonus není implementovaný")


def test_bonus_julia_shape_and_range():
    counts = _bonus(julia, -0.8 + 0.156j, -1.5, 1.5, -1.0, 1.0, 30, 40)
    assert counts.shape == (30, 30)
    assert counts.min() >= 0 and counts.max() <= 40


def test_bonus_prime_mask_small():
    mask = _bonus(prime_mask, 30)
    np.testing.assert_array_equal(np.flatnonzero(mask), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])


def test_bonus_ulam_spiral_small():
    U = _bonus(ulam_spiral, 3)
    # spirála 3×3: [[5, 4, 3], [6, 1, 2], [7, 8, 9]]
    expected = np.array([[True, False, True], [False, False, True], [True, False, False]])
    np.testing.assert_array_equal(U, expected)


def test_bonus_diagonal_prime_count_small():
    count = _bonus(diagonal_prime_count, 5)
    assert count == 5, (
        f"Na diagonálách spirály 5×5 je 5 prvočísel (vypiš si spiral(5) a ověř ručně), mám {count}."
    )
