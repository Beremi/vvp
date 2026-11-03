"""Poctivé měření doby běhu a odhad škálování.

Zásady měření (viz Týden 12):

- měří se pomocí ``time.perf_counter`` (monotónní hodiny s nejvyšším rozlišením),
- před měřením proběhne zahřátí (JIT překlad v Numbě, naplnění cache, ...),
- jedno měření trvá alespoň 20 ms (krátké funkce se volají vícekrát za sebou),
- výsledkem je *nejlepší* z několika opakování, přepočtené na jedno volání
  (šum z operačního systému dobu běhu jen prodlužuje).

Examples
--------
>>> import numpy as np
>>> from vvp.bench import bench
>>> x = np.ones(1000)
>>> t = bench(np.sum, x, repeat=3)
>>> t > 0
True
"""

from __future__ import annotations

import gc
import time
from collections.abc import Callable, Sequence

import numpy as np

from vvp.verify import _loglog_slope

__all__ = ["bench", "scaling", "fit_exponent", "MIN_MEASUREMENT_TIME"]

#: Minimální délka jednoho měření v sekundách při automatické volbě `number`.
MIN_MEASUREMENT_TIME = 0.020


def _check_int(value, name: str, minimum: int) -> int:
    """Zkontroluje, že `value` je celé číslo alespoň `minimum`."""
    if isinstance(value, bool) or not isinstance(value, (int, np.integer)):
        raise TypeError(f"`{name}` musí být celé číslo, dostal jsem {type(value).__name__}.")
    if value < minimum:
        raise ValueError(f"`{name}` musí být alespoň {minimum}, dostal jsem {value}.")
    return int(value)


def _time_calls(func: Callable, args: tuple, kwargs: dict, number: int) -> float:
    """Celková doba `number` volání ``func(*args, **kwargs)`` v sekundách."""
    t0 = time.perf_counter()
    for _ in range(number):
        func(*args, **kwargs)
    return time.perf_counter() - t0


def bench(
    func: Callable,
    *args,
    repeat: int = 7,
    number: int | None = None,
    warmup: int = 1,
    **kwargs,
) -> float:
    """Změří dobu jednoho volání ``func(*args, **kwargs)``.

    Postup: ``warmup``-krát zavolá funkci naprázdno, pak (pokud ``number`` není
    zadáno) najde nejmenší počet volání z řady 1, 2, 5, 10, 20, 50, ..., při
    kterém jedno měření trvá alespoň 20 ms. Nakonec provede ``repeat`` měření
    po ``number`` voláních a vrátí nejlepší (nejkratší) dobu dělenou ``number``.
    Během měření je vypnutý garbage collector (stejně jako v modulu ``timeit``).

    Parameters
    ----------
    func : callable
        Měřená funkce.
    *args
        Poziční argumenty pro `func`.
    repeat : int, optional
        Počet měření, ze kterých se bere nejlepší (výchozí 7).
    number : int or None, optional
        Počet volání v jednom měření. ``None`` (výchozí) = zvolit automaticky
        tak, aby jedno měření trvalo alespoň 20 ms.
    warmup : int, optional
        Počet zahřívacích volání před měřením (výchozí 1; 0 = bez zahřátí).
    **kwargs
        Pojmenované argumenty pro `func`. Jména ``repeat``, ``number`` a
        ``warmup`` jsou vyhrazena pro `bench`.

    Returns
    -------
    float
        Nejlepší doba jednoho volání v sekundách.

    Raises
    ------
    TypeError
        Pokud `func` není volatelná nebo parametry nejsou celá čísla.
    ValueError
        Pokud ``repeat < 1``, ``number < 1`` nebo ``warmup < 0``.

    Notes
    -----
    Funkce se volá stále se *stejnými* argumenty. Pokud `func` svůj vstup
    mění (např. třídí pole na místě), měří se od druhého volání jiná úloha —
    v takovém případě vytvoř kopii uvnitř měřené funkce.

    Examples
    --------
    >>> t = bench(sum, range(100), repeat=3)
    >>> 0 < t < 1
    True
    """
    if not callable(func):
        raise TypeError("`func` musí být volatelná funkce (předej funkci, ne její výsledek).")
    repeat = _check_int(repeat, "repeat", 1)
    warmup = _check_int(warmup, "warmup", 0)
    if number is not None:
        number = _check_int(number, "number", 1)

    gc_was_enabled = gc.isenabled()
    gc.disable()
    try:
        for _ in range(warmup):
            func(*args, **kwargs)

        times: list[float] = []
        if number is None:
            # Kalibrace: 1, 2, 5, 10, 20, 50, ... dokud měření netrvá alespoň 20 ms.
            # Poslední kalibrační měření je platné měření se zvoleným `number`.
            base = 1
            while True:
                for factor in (1, 2, 5):
                    number = base * factor
                    elapsed = _time_calls(func, args, kwargs, number)
                    if elapsed >= MIN_MEASUREMENT_TIME:
                        break
                else:
                    base *= 10
                    continue
                break
            times.append(elapsed)

        while len(times) < repeat:
            times.append(_time_calls(func, args, kwargs, number))
    finally:
        if gc_was_enabled:
            gc.enable()

    best = min(times) / number
    # perf_counter má konečné rozlišení; nulová doba by rozbila logaritmy ve fit_exponent.
    return max(best, np.finfo(float).tiny)


def scaling(
    make_args: Callable[[int], object],
    func: Callable,
    sizes: Sequence[int],
    **bench_kw,
) -> tuple[np.ndarray, np.ndarray]:
    """Změří dobu běhu `func` pro různé velikosti úlohy.

    Pro každé ``n`` ze `sizes` připraví argumenty ``make_args(n)`` (příprava se
    neměří) a změří ``bench(func, *make_args(n), **bench_kw)``.

    Parameters
    ----------
    make_args : callable
        Funkce ``n -> tuple`` argumentů pro `func`. Pokud nevrátí n-tici
        (``tuple``), použije se výsledek jako jediný argument.
    func : callable
        Měřená funkce.
    sizes : Sequence[int]
        Velikosti úlohy (kladná celá čísla), např. ``[1000, 2000, 4000, 8000]``.
    **bench_kw
        Další parametry pro :func:`bench` (``repeat``, ``number``, ``warmup``).

    Returns
    -------
    sizes : np.ndarray
        Velikosti jako celočíselné pole.
    times : np.ndarray
        Odpovídající doby jednoho volání v sekundách.

    Raises
    ------
    TypeError
        Pokud `make_args` nebo `func` nejsou volatelné, nebo `bench_kw` obsahuje
        neznámý parametr.
    ValueError
        Pokud `sizes` je prázdné nebo obsahuje nekladná či neceločíselná čísla.

    Examples
    --------
    >>> import numpy as np
    >>> n, t = scaling(lambda n: (np.ones(n),), np.sum, [1000, 2000], repeat=2)
    >>> n.tolist(), t.shape
    ([1000, 2000], (2,))
    """
    if not callable(make_args):
        raise TypeError("`make_args` musí být funkce n -> tuple argumentů.")
    if not callable(func):
        raise TypeError("`func` musí být volatelná funkce.")
    unknown = set(bench_kw) - {"repeat", "number", "warmup"}
    if unknown:
        raise TypeError(
            f"Neznámé parametry pro bench: {sorted(unknown)} "
            "(povolené jsou repeat, number, warmup)."
        )
    sizes_arr = np.asarray(sizes)
    if sizes_arr.ndim != 1 or sizes_arr.size == 0:
        raise ValueError("`sizes` musí být neprázdná jednorozměrná posloupnost.")
    if not np.issubdtype(sizes_arr.dtype, np.integer):
        if not (
            np.issubdtype(sizes_arr.dtype, np.floating) and np.all(sizes_arr == np.round(sizes_arr))
        ):
            raise ValueError("`sizes` musí obsahovat celá čísla.")
    sizes_arr = sizes_arr.astype(np.int64)
    if np.any(sizes_arr <= 0):
        raise ValueError("`sizes` musí obsahovat kladná čísla.")

    times = np.empty(sizes_arr.size, dtype=np.float64)
    for i, n in enumerate(sizes_arr):
        args = make_args(int(n))
        if not isinstance(args, tuple):
            args = (args,)
        times[i] = bench(func, *args, **bench_kw)
    return sizes_arr, times


def fit_exponent(sizes, times) -> float:
    """Exponent škálování: směrnice přímky proložené body ``(log sizes, log times)``.

    Pro dobu běhu ``t ≈ C n**k`` vrací ≈ ``k`` (např. 1 pro lineární,
    2 pro kvadratický algoritmus).

    Parameters
    ----------
    sizes : array_like
        Velikosti úlohy, kladná čísla, alespoň dvě různé hodnoty.
    times : array_like
        Odpovídající doby běhu, kladná čísla.

    Returns
    -------
    float
        Odhad exponentu ``k``.

    Raises
    ------
    ValueError
        Pokud vstupy nemají stejnou délku, obsahují nekladné hodnoty, NaN nebo
        nekonečno, nebo mají méně než dvě různé velikosti.

    Examples
    --------
    >>> round(fit_exponent([10, 20, 40], [1.0, 4.0, 16.0]), 6)
    2.0
    """
    s = np.asarray(sizes, dtype=np.float64)
    t = np.asarray(times, dtype=np.float64)
    if s.ndim != 1 or t.ndim != 1 or s.shape != t.shape:
        raise ValueError("`sizes` a `times` musí být jednorozměrné posloupnosti stejné délky.")
    if s.size < 2:
        raise ValueError("Na odhad exponentu jsou potřeba alespoň 2 body.")
    if not (np.all(np.isfinite(s)) and np.all(np.isfinite(t))):
        raise ValueError("`sizes` a `times` nesmí obsahovat NaN ani nekonečno.")
    if np.any(s <= 0) or np.any(t <= 0):
        raise ValueError("`sizes` i `times` musí být kladná čísla.")
    return _loglog_slope(s, t)
