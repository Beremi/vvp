"""Ověřování numerických výsledků.

Funkce v tomto modulu slouží jako *orákula* nezávislá na testovaném kódu:
pozorovaný řád konvergence, tabulka konvergence a porovnání s tolerancí.

Examples
--------
>>> import numpy as np
>>> from vvp.verify import observed_order, assert_order
>>> h = np.array([0.1, 0.05, 0.025, 0.0125])
>>> err = 3.0 * h**2
>>> round(observed_order(h, err), 6)
2.0
>>> assert_order(h, err, expected=2)
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import numpy as np

__all__ = ["observed_order", "convergence_table", "assert_order", "assert_close"]


def _as_1d_float(values, name: str) -> np.ndarray:
    """Převede vstup na 1D pole typu float64 a zkontroluje, že je konečné."""
    try:
        arr = np.asarray(values, dtype=np.float64)
    except (TypeError, ValueError) as exc:
        raise TypeError(f"`{name}` musí být posloupnost reálných čísel.") from exc
    if arr.ndim != 1:
        raise ValueError(f"`{name}` musí být jednorozměrná posloupnost, má tvar {arr.shape}.")
    if not np.all(np.isfinite(arr)):
        raise ValueError(f"`{name}` obsahuje NaN nebo nekonečno.")
    return arr


def _check_h_err(h, err) -> tuple[np.ndarray, np.ndarray]:
    """Společná kontrola vstupů `h` (kroky) a `err` (chyby)."""
    h_arr = _as_1d_float(h, "h")
    err_arr = _as_1d_float(err, "err")
    if h_arr.shape != err_arr.shape:
        raise ValueError(
            f"`h` a `err` musí mít stejnou délku (mají {h_arr.size} a {err_arr.size})."
        )
    if h_arr.size < 2:
        raise ValueError("Na odhad řádu konvergence jsou potřeba alespoň 2 body.")
    if np.any(h_arr <= 0):
        raise ValueError("Všechny kroky `h` musí být kladné.")
    if np.any(err_arr < 0):
        raise ValueError("Chyby `err` nesmí být záporné (použij absolutní hodnotu nebo normu).")
    return h_arr, err_arr


def _loglog_slope(x: np.ndarray, y: np.ndarray) -> float:
    """Směrnice přímky proložené metodou nejmenších čtverců body (log x, log y).

    Předpokládá kladné `x` a `y` a alespoň dvě různé hodnoty `x`.
    """
    lx = np.log(x)
    ly = np.log(y)
    lx_c = lx - lx.mean()
    denom = float(np.dot(lx_c, lx_c))
    if denom == 0.0:
        raise ValueError("Body musí mít alespoň dvě různé hodnoty na vodorovné ose.")
    return float(np.dot(lx_c, ly - ly.mean()) / denom)


def observed_order(h: Sequence[float], err: Sequence[float]) -> float:
    """Pozorovaný řád konvergence ze závislosti chyby na kroku.

    Vrací směrnici přímky proložené metodou nejmenších čtverců body
    ``(log h, log err)``. Pro chybu ``err ≈ C h**p`` je výsledek ≈ ``p``.
    Body s nulovou chybou (``err == 0``) se ignorují.

    Parameters
    ----------
    h : Sequence[float]
        Kroky (velikosti dělení), kladná čísla.
    err : Sequence[float]
        Odpovídající chyby, nezáporná čísla.

    Returns
    -------
    float
        Odhad řádu konvergence ``p``.

    Raises
    ------
    ValueError
        Pokud mají vstupy různou délku, obsahují NaN/nekonečno, záporné chyby,
        nekladné kroky, nebo po vynechání nulových chyb zbývají méně než
        2 body s různým `h`.

    Examples
    --------
    >>> h = [0.1, 0.05, 0.025]
    >>> err = [2e-3, 5e-4, 1.25e-4]
    >>> round(observed_order(h, err), 6)
    2.0
    """
    h_arr, err_arr = _check_h_err(h, err)
    mask = err_arr > 0
    if np.count_nonzero(mask) < 2:
        raise ValueError("Po vynechání nulových chyb zbývají méně než 2 body; řád nelze odhadnout.")
    return _loglog_slope(h_arr[mask], err_arr[mask])


def _fmt_num(x: float) -> str:
    """Formátuje číslo pro tabulku (NaN a nekonečno jako pomlčka)."""
    if not math.isfinite(x):
        return "—"
    return f"{x:.3e}"


def convergence_table(h, err, *, label_h: str = "h", label_err: str = "chyba") -> str:
    """Formátovaná tabulka konvergence.

    Sloupce: krok ``h``, chyba, poměr ``err[i-1] / err[i]`` a lokální řád
    ``log(poměr) / log(h[i-1] / h[i])``. V prvním řádku (a tam, kde je některá
    chyba nulová) je místo poměru a řádu pomlčka.

    Parameters
    ----------
    h : Sequence[float]
        Kroky, kladná čísla (obvykle klesající).
    err : Sequence[float]
        Odpovídající chyby, nezáporná čísla.
    label_h : str, optional
        Záhlaví sloupce s kroky (výchozí ``"h"``).
    label_err : str, optional
        Záhlaví sloupce s chybami (výchozí ``"chyba"``).

    Returns
    -------
    str
        Tabulka jako víceřádkový text (vypiš ji pomocí ``print``).

    Raises
    ------
    ValueError
        Při nesprávných vstupech (viz :func:`observed_order`).

    Examples
    --------
    >>> print(convergence_table([0.1, 0.05], [1e-2, 2.5e-3]))  # doctest: +NORMALIZE_WHITESPACE
            h      chyba   poměr    řád
    1.000e-01  1.000e-02       —      —
    5.000e-02  2.500e-03    4.00   2.00
    """
    h_arr, err_arr = _check_h_err(h, err)
    rows: list[tuple[str, str, str, str]] = []
    for i in range(h_arr.size):
        ratio_s = order_s = "—"
        if i > 0 and err_arr[i] > 0 and err_arr[i - 1] > 0:
            ratio = err_arr[i - 1] / err_arr[i]
            ratio_s = f"{ratio:.2f}"
            h_ratio = h_arr[i - 1] / h_arr[i]
            if h_ratio != 1.0:
                order_s = f"{math.log(ratio) / math.log(h_ratio):.2f}"
        rows.append((_fmt_num(h_arr[i]), _fmt_num(err_arr[i]), ratio_s, order_s))

    header = (label_h, label_err, "poměr", "řád")
    widths = [max(len(header[j]), *(len(r[j]) for r in rows)) for j in range(4)]
    lines = ["  ".join(cell.rjust(w) for cell, w in zip(header, widths, strict=True))]
    for r in rows:
        lines.append("  ".join(cell.rjust(w) for cell, w in zip(r, widths, strict=True)))
    return "\n".join(lines)


def assert_order(h, err, expected: float, tol: float = 0.25) -> None:
    """Ověří, že pozorovaný řád konvergence odpovídá očekávanému.

    Parameters
    ----------
    h : Sequence[float]
        Kroky, kladná čísla.
    err : Sequence[float]
        Odpovídající chyby, nezáporná čísla.
    expected : float
        Očekávaný (teoretický) řád konvergence.
    tol : float, optional
        Povolená odchylka ``|pozorovaný - expected|`` (výchozí 0.25).

    Raises
    ------
    AssertionError
        Pokud ``|observed_order(h, err) - expected| > tol``; zpráva obsahuje
        pozorovaný řád a tabulku konvergence.
    ValueError
        Při nesprávných vstupech nebo záporné toleranci.

    Examples
    --------
    >>> assert_order([0.1, 0.05, 0.025], [1e-1, 5e-2, 2.5e-2], expected=1)
    """
    if not math.isfinite(expected):
        raise ValueError("`expected` musí být konečné číslo.")
    if not (math.isfinite(tol) and tol >= 0):
        raise ValueError("`tol` musí být nezáporné konečné číslo.")
    p = observed_order(h, err)
    if abs(p - expected) > tol:
        raise AssertionError(
            f"Pozorovaný řád konvergence {p:.3f} se liší od očekávaného {expected:g} "
            f"o více než {tol:g}. Zkontroluj implementaci metody, rozsah kroků "
            "(pro malá h může převážit zaokrouhlovací chyba) a výpočet chyby.\n"
            + convergence_table(h, err)
        )


def assert_close(a, b, *, rtol: float = 1e-7, atol: float = 0.0, msg: str = "") -> None:
    """Porovná dvě čísla nebo pole s tolerancí; tenký obal nad ``np.testing.assert_allclose``.

    Podmínka pro každý prvek: ``|a - b| <= atol + rtol * |b|`` (``b`` je
    referenční hodnota). Tvary musí být kompatibilní, NaN na stejných
    pozicích se považují za shodné.

    Parameters
    ----------
    a : array_like
        Testovaná (spočtená) hodnota.
    b : array_like
        Referenční (očekávaná) hodnota.
    rtol : float, optional
        Relativní tolerance (výchozí 1e-7).
    atol : float, optional
        Absolutní tolerance (výchozí 0). Při porovnání s nulou je nutné ji nastavit.
    msg : str, optional
        Vlastní doplňující zpráva, která se připojí k chybové hlášce.

    Raises
    ------
    AssertionError
        Pokud se hodnoty v rámci tolerance neshodují; zpráva je česká,
        následuje podrobný výpis z NumPy.
    ValueError
        Pokud je některá tolerance záporná nebo není konečná.

    Examples
    --------
    >>> assert_close(0.1 + 0.2, 0.3)
    >>> assert_close([1.0, 2.0], [1.0, 2.0 + 1e-12], rtol=1e-10)
    """
    for name, value in (("rtol", rtol), ("atol", atol)):
        if not (math.isfinite(value) and value >= 0):
            raise ValueError(f"`{name}` musí být nezáporné konečné číslo.")
    try:
        np.testing.assert_allclose(a, b, rtol=rtol, atol=atol)
    except AssertionError as exc:
        prefix = f"Hodnoty se neshodují v rámci tolerance (rtol={rtol:g}, atol={atol:g})."
        if msg:
            prefix = f"{prefix} {msg}"
        raise AssertionError(f"{prefix}\n{exc}") from None
