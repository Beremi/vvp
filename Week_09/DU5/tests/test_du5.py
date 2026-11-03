"""Viditelné testy k DU5 (spouštěj ze složky DU5: ``pytest -q``).

Testy kontrolují základní kontrakt funkcí v ``du5.py``. Nejsou vyčerpávající:
po termínu se spouští ještě skryté testy.
"""

import numpy as np
import pytest
from du5 import (
    assemble_loop,
    assemble_vectorized,
    laplacian_eigenvalues_exact,
    reference_3x3,
    simulate,
    smallest_modes,
    solve_step,
)
from numpy.testing import assert_allclose
from scipy import sparse

ASSEMBLERS = [assemble_loop, assemble_vectorized]


@pytest.mark.parametrize("assemble", ASSEMBLERS)
def test_matches_reference_3x3(assemble):
    A = assemble(3, 0.1)
    assert A.shape == (9, 9), f"{assemble.__name__}(3, 0.1) má mít tvar (9, 9), má {A.shape}."
    assert_allclose(
        A.toarray(),
        reference_3x3(0.1),
        rtol=1e-12,
        err_msg=f"{assemble.__name__}(3, 0.1) se liší od referenční matice.",
    )


@pytest.mark.parametrize("assemble", ASSEMBLERS)
def test_returns_csr_float64(assemble):
    A = assemble(4, 0.2)
    assert isinstance(A, sparse.csr_array), (
        f"{assemble.__name__} má vracet scipy.sparse.csr_array, vrací {type(A).__name__}."
    )
    assert A.dtype == np.float64, f"Očekávám dtype float64, je {A.dtype}."


@pytest.mark.parametrize("n", [1, 2, 5, 8])
def test_loop_and_vectorized_agree(n):
    A1 = assemble_loop(n, 0.3)
    A2 = assemble_vectorized(n, 0.3)
    assert_allclose(
        A1.toarray(),
        A2.toarray(),
        rtol=1e-12,
        atol=1e-15,
        err_msg=f"Pro n={n} se smyčková a vektorizovaná verze liší.",
    )


@pytest.mark.parametrize("assemble", ASSEMBLERS)
def test_symmetric(assemble):
    A = assemble(6, 0.25)
    assert abs(A - A.T).max() < 1e-15, "Matice musí být symetrická (A == A.T)."


@pytest.mark.parametrize("assemble", ASSEMBLERS)
def test_row_sums_are_one(assemble):
    A = assemble(7, 0.4)
    assert_allclose(
        A.sum(axis=1),
        np.ones(49),
        rtol=1e-12,
        err_msg="Součet každého řádku má být 1 (řádkové součty L jsou nulové).",
    )


def test_nnz_formula():
    n = 10
    expected = n**2 + 4 * n * (n - 1)
    for assemble in ASSEMBLERS:
        A = assemble(n, 0.1)
        assert A.nnz == expected, (
            f"{assemble.__name__}({n}): očekávám nnz = n² + 4n(n−1) = {expected}, je {A.nnz}."
        )


def test_solve_step_residual():
    n = 12
    A = assemble_vectorized(n, 0.5)
    rng = np.random.default_rng(42)
    u = rng.random((n, n))
    x = solve_step(A, u)
    assert x.shape == u.shape, "solve_step má vrátit pole stejného tvaru jako u."
    res = np.linalg.norm(A @ x.ravel() - u.ravel()) / np.linalg.norm(u)
    assert res < 1e-10, f"Relativní reziduum ‖Ax − u‖/‖u‖ = {res:.2e} je příliš velké."


def test_simulate_shape_and_mass_conservation():
    n, n_steps = 20, 10
    u0 = np.zeros((n, n))
    u0[8:12, 8:12] = 1.0
    out = simulate(n, 0.5, u0, n_steps)
    assert out.shape == (n_steps + 1, n, n), f"Očekávám tvar {(n_steps + 1, n, n)}, je {out.shape}."
    assert_allclose(out[0], u0, err_msg="out[0] má být počáteční stav u0.")
    mass = out.sum(axis=(1, 2))
    assert_allclose(
        mass,
        u0.sum(),
        rtol=1e-10,
        err_msg="Celková „hmota“ u.sum() se musí zachovávat (Neumannova hranice).",
    )


def test_smallest_modes_eigenvalues():
    vals, vecs = smallest_modes(10, 3)
    assert vals.shape == (3,), f"Očekávám 3 vlastní čísla, mám tvar {vals.shape}."
    assert vecs.shape == (100, 3), f"Vlastní vektory mají mít tvar (100, 3), mají {vecs.shape}."
    assert_allclose(
        vals,
        laplacian_eigenvalues_exact(10)[:3],
        rtol=1e-8,
        atol=1e-8,
        err_msg="Nejmenší vlastní čísla neodpovídají přesným hodnotám.",
    )
