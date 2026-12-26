"""DU3 · Výpočty a experimenty. Spusť příkazem python du3.py."""

import argparse
import time
import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def spiral_reference(n: int) -> np.ndarray:
    """Referenční (pomalá) celočíselná spirála – prochází matici prvek po prvku."""
    if n < 1 or n % 2 == 0:
        raise ValueError(f"n musí být liché kladné číslo, dostal jsem {n}")
    # matice s nulovým okrajem: nemusíme hlídat, jestli jsme mimo matici
    A = np.zeros((n + 2, n + 2), dtype=np.int64)
    row = col = n // 2 + 1  # střed (v souřadnicích s okrajem)
    value = 1
    A[row, col] = value
    value += 1
    col += 1  # první krok vede doprava
    while value <= n**2:
        A[row, col] = value
        value += 1
        if A[row - 1, col] != 0 and A[row, col + 1] == 0:
            col += 1  # doprava
        elif A[row, col - 1] != 0:
            row -= 1  # nahoru
        elif A[row + 1, col] != 0:
            col -= 1  # doleva
        else:
            row += 1  # dolů
    return A[1:-1, 1:-1].copy()


def spiral(n: int) -> np.ndarray:
    """Celočíselná spirála pomocí přiřazování do řezů."""
    if n < 1 or n % 2 == 0:
        raise ValueError(f"n musí být liché kladné číslo, dostal jsem {n}")
    P = np.zeros((n + 2, n + 2), dtype=np.int64)
    c = n // 2 + 1  # střed v souřadnicích s okrajem
    P[c, c] = 1
    raise NotImplementedError("TODO")
    return P[1:-1, 1:-1].copy()


def complex_grid(xmin: float, xmax: float, ymin: float, ymax: float, n: int) -> np.ndarray:
    """Mřížka komplexních čísel ``c = x + iy`` tvaru ``(n, n)``."""
    raise NotImplementedError("TODO")


def escape_counts(z0: np.ndarray, c: np.ndarray | complex, k: int) -> np.ndarray:
    """Počty iterací ``z ← z**2 + c``, po které bod zůstal v kruhu ``|z| ≤ 2``."""
    z = np.array(z0, dtype=np.complex128)  # kopie – vstup neměníme
    c = np.broadcast_to(np.asarray(c, dtype=np.complex128), z.shape)
    counts = np.zeros(z.shape, dtype=np.int64)
    raise NotImplementedError("TODO")
    return counts


def mandelbrot(xmin: float, xmax: float, ymin: float, ymax: float, n: int, k: int) -> np.ndarray:
    """Mandelbrotova množina jako matice počtů iterací."""
    raise NotImplementedError("TODO")


def show_counts(counts, extent, title="", origin="lower", ax=None):
    """Zobrazí matici počtů iterací jako obrázek; extent = (xmin, xmax, ymin, ymax)."""
    if ax is None:
        fig, ax = plt.subplots(figsize=(6, 5), layout="constrained")
    im = ax.imshow(counts, origin=origin, extent=extent, cmap="viridis")
    ax.set_xlabel("Re c")
    ax.set_ylabel("Im c")
    ax.set_title(title)
    ax.figure.colorbar(im, ax=ax, label="počet iterací v kruhu |z| ≤ 2")


def julia(
    c: complex, xmin: float, xmax: float, ymin: float, ymax: float, n: int, k: int
) -> np.ndarray:
    """Juliova množina pro pevné ``c`` jako matice počtů iterací (bonus)."""
    raise NotImplementedError("TODO")


def prime_mask(m: int) -> np.ndarray:
    """Eratosthenovo síto pomocí přiřazování do řezů (bonus)."""
    raise NotImplementedError("TODO")


def ulam_spiral(n: int) -> np.ndarray:
    """Ulamova prvočíselná spirála (bonus)."""
    raise NotImplementedError("TODO")


def diagonal_prime_count(n: int) -> int:
    """Počet prvočísel na obou hlavních diagonálách Ulamovy spirály (bonus)."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Spusť výpočty a experimenty k DU3.")
    parser.add_argument("--bonus", action="store_true", help="spusť i dobrovolnou část")
    parser.add_argument("--bonus-a", action="store_true", help="přidej jen první bonus")
    parser.add_argument("--bonus-b", action="store_true", help="přidej jen druhý bonus")
    args = parser.parse_args()

    print(spiral_reference(5))

    for n in (101, 1001, 2001):
        durations = []
        for function in (spiral_reference, spiral):
            start = time.perf_counter()
            function(n)
            durations.append(time.perf_counter() - start)
        print(
            f"n = {n}: reference {durations[0]:.4f} s, řezy {durations[1]:.4f} s, poměr {durations[0] / durations[1]:.1f}×"
        )

    counts_small = mandelbrot(-2.0, 2.0, -2.0, 2.0, 5, 50)
    print(complex_grid(-2.0, 2.0, -2.0, 2.0, 5)[2])  # prostřední řádek: y = 0
    print(counts_small)

    extent = (-2.0, 1.0, -1.5, 1.5)
    counts = mandelbrot(*extent, n=600, k=100)
    show_counts(counts, extent, title="Mandelbrotova množina, k = 100")

    extent_top = (-2.0, 1.0, 0.0, 1.5)
    counts_top = mandelbrot(*extent_top, n=400, k=60)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
    show_counts(counts_top, extent_top, title='origin="lower"', ax=axes[0])
    show_counts(
        counts_top, extent_top, title='origin="upper" (výchozí)', origin="upper", ax=axes[1]
    )

    # --- Kontrola ---
    raise NotImplementedError("TODO")

    # --- Kontrola ---
    raise NotImplementedError("TODO")

    # --- Kontrola ---
    raise NotImplementedError("TODO")

    if args.bonus or args.bonus_a:
        extent_j = (-1.5, 1.5, -1.0, 1.0)
        show_counts(
            julia(-0.8 + 0.156j, *extent_j, n=600, k=200),
            extent_j,
            title="Juliova množina, c = −0.8 + 0.156i",
        )

    if args.bonus or args.bonus_b:
        U = ulam_spiral(201)
        fig, ax = plt.subplots(figsize=(5, 5), layout="constrained")
        ax.imshow(U, cmap="gray_r", interpolation="nearest")
        ax.set_title("Ulamova spirála 201 × 201")
        ax.set_axis_off()
        print("prvočísel na diagonálách spirály 101 × 101:", diagonal_prime_count(101))

    for number in plt.get_fignums():
        output = Path("tmp") / f"du3_{number}.png"
        output.parent.mkdir(exist_ok=True)
        plt.figure(number).savefig(output)
        print("Graf:", output)
