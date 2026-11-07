"""Viditelné testy obalu `matvec_cffi.mat_vec(A, x)` (úloha 10 v 11_ukoly, doplněk 11x).

Kontrakt obalu:

- `A` je 2D, `x` 1D pole (nebo cokoli, co jde převést na pole) reálných čísel;
  celá čísla a float32 se převedou na float64, nesouvislá pole (řezy, `A.T`)
  se zkopírují do souvislé paměti – výsledek musí být správně;
- komplexní, objektová nebo textová data -> `TypeError`;
- nesouhlasné rozměry nebo špatný počet dimenzí -> `ValueError`;
- výsledek je nové pole float64 délky `A.shape[0]`, rovné `A @ x` (rtol 1e-12).

Testy agent nesmí měnit. Spuštění ze složky Week_11: `python -m pytest -q tests_11`.
"""

import numpy as np
import pytest

matvec_cffi = pytest.importorskip(
    "matvec_cffi", reason="modul matvec_cffi zatím neexistuje (úloha 10)"
)
mat_vec = matvec_cffi.mat_vec

rng = np.random.default_rng(42)


@pytest.mark.parametrize("shape", [(1, 1), (3, 5), (50, 7), (200, 300)])
def test_matches_matmul(shape):
    A = rng.random(shape)
    x = rng.random(shape[1])
    y = mat_vec(A, x)
    assert isinstance(y, np.ndarray) and y.dtype == np.float64 and y.shape == (shape[0],), (
        "Výsledek má být pole float64 délky A.shape[0]."
    )
    np.testing.assert_allclose(y, A @ x, rtol=1e-12, err_msg="Výsledek se liší od A @ x.")


def test_result_is_new_array():
    A, x = rng.random((4, 3)), rng.random(3)
    y1, y2 = mat_vec(A, x), mat_vec(A, x)
    assert not np.shares_memory(y1, y2), "Každé volání má vrátit nové pole."


@pytest.mark.parametrize(
    "make",
    [
        lambda A: A.T.copy().T,  # F-order
        lambda A: np.repeat(A, 2, axis=1)[:, ::2],  # řez s krokem
    ],
)
def test_non_contiguous_input_handled(make):
    A = rng.random((6, 5))
    M = make(A)
    assert not M.flags.c_contiguous
    x = rng.random(5)
    np.testing.assert_allclose(
        mat_vec(M, x), A @ x, rtol=1e-12, err_msg="Nesouvislé pole dalo špatný výsledek."
    )
    xs = np.repeat(x, 3)[::3]
    np.testing.assert_allclose(
        mat_vec(A, xs), A @ x, rtol=1e-12, err_msg="Nesouvislý vektor dal špatný výsledek."
    )


@pytest.mark.parametrize("dtype", [np.int64, np.int32, np.float32])
def test_real_dtypes_converted(dtype):
    A = np.arange(12).reshape(3, 4).astype(dtype)
    x = np.ones(4, dtype=dtype)
    np.testing.assert_allclose(
        mat_vec(A, x), A.astype(np.float64) @ x.astype(np.float64), rtol=1e-6
    )


def test_lists_accepted():
    np.testing.assert_allclose(mat_vec([[1, 2], [3, 4]], [1, 1]), [3.0, 7.0])


@pytest.mark.parametrize(
    "bad",
    [
        np.ones((2, 2), dtype=complex),
        np.array([["a", "b"], ["c", "d"]]),
        np.array([[object(), 1], [2, 3]], dtype=object),
    ],
)
def test_bad_dtype_raises_typeerror(bad):
    with pytest.raises(TypeError):
        mat_vec(bad, np.ones(2))


@pytest.mark.parametrize(
    ("A", "x"),
    [
        (np.ones((3, 4)), np.ones(3)),  # nesouhlasí délka
        (np.ones(4), np.ones(4)),  # A není 2D
        (np.ones((3, 4)), np.ones((4, 1))),  # x není 1D
    ],
)
def test_bad_shape_raises_valueerror(A, x):
    with pytest.raises(ValueError):
        mat_vec(A, x)


def test_empty_matrix():
    y = mat_vec(np.ones((0, 3)), np.ones(3))
    assert y.shape == (0,)
    np.testing.assert_array_equal(mat_vec(np.ones((2, 0)), np.ones(0)), [0.0, 0.0])


def test_input_not_modified():
    A, x = rng.random((5, 5)), rng.random(5)
    A0, x0 = A.copy(), x.copy()
    mat_vec(A, x)
    np.testing.assert_array_equal(A, A0)
    np.testing.assert_array_equal(x, x0)
