"""DU3 · Dodané kontroly. Tento soubor ponech beze změny."""

import argparse
import warnings

import numpy as np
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

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

parser = argparse.ArgumentParser(description="Spusť kontroly k DU3.")
parser.add_argument("--bonus", action="store_true", help="spusť i dobrovolnou část")
parser.add_argument("--bonus-a", action="store_true", help="přidej jen první bonus")
parser.add_argument("--bonus-b", action="store_true", help="přidej jen druhý bonus")
args = parser.parse_args()

# --- Kontrola ---
for n in (1, 3, 5, 7, 21):
    np.testing.assert_array_equal(
        spiral(n), spiral_reference(n), err_msg=f"spiral({n}) se liší od reference."
    )
result = spiral(9)
assert result.shape == (9, 9) and result.dtype == np.int64, "Očekávám matici 9 × 9 typu int64."
print("OK: spirála odpovídá referenci.")

# --- Kontrola ---
for n in (0, 2, 10, -3):
    try:
        spiral(n)
    except ValueError:
        continue
    raise AssertionError(f"spiral({n}) má ohlásit ValueError.")
print("OK: neplatné velikosti jsou odmítnuty.")

# --- Kontrola ---
grid = complex_grid(-2.0, 1.0, -1.5, 1.5, 7)
assert grid.shape == (7, 7) and grid.dtype == np.complex128, "Mřížka má být 7 × 7 typu complex128."
np.testing.assert_allclose(
    [grid[0, 0], grid[-1, 0], grid[0, -1]],
    [-2 - 1.5j, -2 + 1.5j, 1 - 1.5j],
    rtol=0,
    atol=0,
    err_msg="Řádek odpovídá y a sloupec x.",
)
print("OK: orientace mřížky.")

# --- Kontrola ---
z0 = np.zeros(3, dtype=complex)
parameters = np.array([0.0, 1.0, 3.0], dtype=complex)
z0_copy, parameters_copy = z0.copy(), parameters.copy()
escape_counts(z0, parameters, 10)
np.testing.assert_array_equal(z0, z0_copy, err_msg="Vstupní z0 se nesmí změnit.")
np.testing.assert_array_equal(parameters, parameters_copy, err_msg="Vstupní c se nesmí změnit.")
print("OK: vstupní pole zůstala beze změny.")

# --- Kontrola ---
small = mandelbrot(-2.0, 1.0, -1.5, 1.5, 40, 30)
assert small.shape == (40, 40) and np.issubdtype(small.dtype, np.integer), (
    "Počty mají být celočíselná matice 40 × 40."
)
assert small.min() >= 0 and small.max() <= 30, "Počty mají ležet mezi 0 a k."
print("OK: tvar, typ a rozsah počtů.")

# --- Kontrola ---
special_grid = mandelbrot(-2.0, 2.0, -2.0, 2.0, 5, 50)
np.testing.assert_array_equal(
    special_grid[2, 1:4], [50, 50, 2], err_msg="Body -1, 0, 1 mají mít počty 50, 50, 2."
)
print("OK: speciální body na mřížce.")

# --- Kontrola ---
with warnings.catch_warnings():
    warnings.simplefilter("error")
    mandelbrot(-2.5, 1.5, -2.0, 2.0, 60, 200)
symmetry = mandelbrot(-2.0, 1.0, -1.2, 1.2, 81, 60)
assert np.mean(symmetry != symmetry[::-1]) < 1e-3, "Počty mají být téměř souměrné podle reálné osy."
print("OK: bez varování a se správnou symetrií.")

if args.bonus or args.bonus_a:
    # --- Kontrola ---
    bonus_counts = julia(-0.8 + 0.156j, -1.5, 1.5, -1.0, 1.0, 30, 40)
    assert bonus_counts.shape == (30, 30), "Juliovy počty mají být matice 30 × 30."
    assert bonus_counts.min() >= 0 and bonus_counts.max() <= 40, "Počty mají být mezi 0 a k."
    print("OK: Juliova množina.")

if args.bonus or args.bonus_b:
    # --- Kontrola ---
    np.testing.assert_array_equal(
        np.flatnonzero(prime_mask(30)), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    )
    np.testing.assert_array_equal(
        ulam_spiral(3), [[True, False, True], [False, False, True], [True, False, False]]
    )
    assert diagonal_prime_count(5) == 5, (
        "Na obou diagonálách spirály 5 × 5 je dohromady pět prvočísel."
    )
    print("OK: prvočíselná spirála.")
