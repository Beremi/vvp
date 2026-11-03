"""DU3 · NumPy bez cyklů: spirála a Mandelbrot.

Do tohoto modulu píšeš řešení. Notebook ``zadani.ipynb`` z něj funkce importuje,
testy v ``tests/test_du3.py`` je kontrolují. Nepřejmenovávej funkce ani
neměň jejich parametry.

Funkce ``spiral_reference`` je hotová referenční (pomalá) implementace –
neupravuj ji, slouží jako specifikace pro ``spiral``.
"""

import numpy as np

# ---------------------------------------------------------------------------
# Část 1: celočíselná spirála
# ---------------------------------------------------------------------------


def spiral_reference(n: int) -> np.ndarray:
    """Referenční (pomalá) celočíselná spirála – prochází matici prvek po prvku.

    Číslo 1 je uprostřed, čísla rostou po spirále proti směru hodinových
    ručiček; první krok vede doprava, pak nahoru.

    Parameters
    ----------
    n : int
        Liché kladné číslo, velikost matice.

    Returns
    -------
    numpy.ndarray
        Matice tvaru ``(n, n)`` s dtype ``int64`` obsahující čísla ``1 … n**2``.

    Raises
    ------
    ValueError
        Pokud ``n`` není liché kladné číslo.

    Examples
    --------
    >>> spiral_reference(3)
    array([[5, 4, 3],
           [6, 1, 2],
           [7, 8, 9]])
    """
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
    """Celočíselná spirála pomocí přiřazování do řezů.

    Výsledek musí být stejný jako ``spiral_reference(n)``. Omezení ze zadání:
    jediný cyklus přes „kruhy“ okolo středu, v každém kruhu přesně čtyři
    přiřazení do řezů (jedno na hranu) s hodnotami z ``np.arange``, krok ``-1``
    tam, kde je potřeba, a pomocný nulový okraj, který se na konci ořízne.

    Parameters
    ----------
    n : int
        Liché kladné číslo, velikost matice.

    Returns
    -------
    numpy.ndarray
        Matice tvaru ``(n, n)`` s dtype ``int64``.

    Raises
    ------
    ValueError
        Pokud ``n`` není liché kladné číslo.
    """
    raise NotImplementedError("TODO")


# ---------------------------------------------------------------------------
# Část 2: Mandelbrotova množina
# ---------------------------------------------------------------------------


def complex_grid(xmin: float, xmax: float, ymin: float, ymax: float, n: int) -> np.ndarray:
    """Mřížka komplexních čísel ``c = x + iy`` tvaru ``(n, n)``.

    Řádkový index odpovídá ose y (imaginární část), sloupcový ose x (reálná
    část): ``c[i, j] = x[j] + 1j * y[i]``, kde ``x = linspace(xmin, xmax, n)``
    a ``y = linspace(ymin, ymax, n)``. Řádek 0 tedy odpovídá ``ymin``.

    Parameters
    ----------
    xmin, xmax, ymin, ymax : float
        Meze obdélníku v komplexní rovině (včetně krajních bodů).
    n : int
        Počet bodů v každém směru.

    Returns
    -------
    numpy.ndarray
        Pole tvaru ``(n, n)`` s dtype ``complex128``.
    """
    raise NotImplementedError("TODO")


def escape_counts(z0: np.ndarray, c: np.ndarray | complex, k: int) -> np.ndarray:
    """Počty iterací ``z ← z**2 + c``, po které bod zůstal v kruhu ``|z| ≤ 2``.

    Pro každý prvek počítá posloupnost ``z_0 = z0``, ``z_{i+1} = z_i**2 + c``
    a vrací počet členů ``z_1, …, z_k``, které leží v kruhu ``|z| ≤ 2`` před
    prvním opuštěním kruhu. Bod, který kruh během ``k`` iterací neopustí,
    dostane hodnotu ``k``; bod, pro který už ``|z_1| > 2``, dostane 0.
    Body, které kruh opustily, se dál neiterují (aktivní maska), takže
    nevznikne přetečení ani hodnoty ``inf``/``nan``.

    Parameters
    ----------
    z0 : numpy.ndarray
        Počáteční hodnoty (komplexní pole libovolného tvaru).
    c : numpy.ndarray or complex
        Konstanta v iteraci; pole stejného tvaru jako ``z0`` nebo skalár.
    k : int
        Maximální počet iterací.

    Returns
    -------
    numpy.ndarray
        Pole celých čísel (``int64``) tvaru ``z0.shape`` s hodnotami v ``[0, k]``.
    """
    raise NotImplementedError("TODO")


def mandelbrot(xmin: float, xmax: float, ymin: float, ymax: float, n: int, k: int) -> np.ndarray:
    """Mandelbrotova množina jako matice počtů iterací.

    Pro každé ``c`` z mřížky ``complex_grid(xmin, xmax, ymin, ymax, n)`` spočítá
    ``escape_counts`` posloupnosti ``z_0 = 0``, ``z_{i+1} = z_i**2 + c``.

    Parameters
    ----------
    xmin, xmax, ymin, ymax : float
        Meze obdélníku v komplexní rovině.
    n : int
        Počet bodů v každém směru.
    k : int
        Maximální počet iterací.

    Returns
    -------
    numpy.ndarray
        Pole ``int64`` tvaru ``(n, n)``; řádek ``i`` odpovídá ``y[i]``, sloupec
        ``j`` odpovídá ``x[j]``. Hodnota ``k`` znamená „neunikl“.
    """
    raise NotImplementedError("TODO")


# ---------------------------------------------------------------------------
# Bonus
# ---------------------------------------------------------------------------


def julia(
    c: complex, xmin: float, xmax: float, ymin: float, ymax: float, n: int, k: int
) -> np.ndarray:
    """Juliova množina pro pevné ``c`` jako matice počtů iterací (bonus).

    Stejné jako ``mandelbrot``, jen se mřížka použije jako počáteční hodnota
    ``z_0`` a ``c`` je pevné komplexní číslo.

    Parameters
    ----------
    c : complex
        Parametr Juliovy množiny, např. ``-0.8 + 0.156j``.
    xmin, xmax, ymin, ymax : float
        Meze obdélníku v komplexní rovině.
    n : int
        Počet bodů v každém směru.
    k : int
        Maximální počet iterací.

    Returns
    -------
    numpy.ndarray
        Pole ``int64`` tvaru ``(n, n)`` s hodnotami v ``[0, k]``.
    """
    raise NotImplementedError("TODO")


def prime_mask(m: int) -> np.ndarray:
    """Eratosthenovo síto pomocí přiřazování do řezů (bonus).

    Parameters
    ----------
    m : int
        Horní mez (včetně), ``m >= 0``.

    Returns
    -------
    numpy.ndarray
        Booleovské pole délky ``m + 1``; ``mask[p]`` je ``True`` právě tehdy,
        když ``p`` je prvočíslo.
    """
    raise NotImplementedError("TODO")


def ulam_spiral(n: int) -> np.ndarray:
    """Ulamova prvočíselná spirála (bonus).

    Parameters
    ----------
    n : int
        Liché kladné číslo, velikost obrázku.

    Returns
    -------
    numpy.ndarray
        Booleovské pole tvaru ``(n, n)``; ``True`` tam, kde ``spiral(n)`` obsahuje prvočíslo.
    """
    raise NotImplementedError("TODO")


def diagonal_prime_count(n: int) -> int:
    """Počet prvočísel na obou hlavních diagonálách Ulamovy spirály (bonus).

    Prostřední prvek leží na obou diagonálách, počítá se jen jednou
    (je to číslo 1, takže prvočíslem stejně není).

    Parameters
    ----------
    n : int
        Liché kladné číslo, velikost spirály.

    Returns
    -------
    int
        Počet prvočísel na hlavní a vedlejší diagonále.
    """
    raise NotImplementedError("TODO")
