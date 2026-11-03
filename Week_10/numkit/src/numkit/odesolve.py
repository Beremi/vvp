"""Jednokrokové metody s pevným krokem pro soustavy ODR ``y' = f(t, y)``.

Pravá strana ``f(t, y)`` dostane čas ``t`` (float) a stav ``y`` (1D pole ``float64``
tvaru ``(d,)``) a vrátí derivaci stejného tvaru.
"""

from collections.abc import Callable
from typing import Protocol

import numpy as np
from numpy.typing import ArrayLike, NDArray

type FloatArray = NDArray[np.float64]
type RHS = Callable[[float, FloatArray], FloatArray]

__all__ = ["RHS", "FloatArray", "Stepper", "euler_step", "integrate_fixed", "rk4_step"]


class Stepper(Protocol):
    """Cokoli, co umí udělat jeden krok metody: ``y_next = step(f, t, y, h)``."""

    def __call__(self, f: RHS, t: float, y: FloatArray, h: float, /) -> FloatArray: ...


def euler_step(f: RHS, t: float, y: FloatArray, h: float, /) -> FloatArray:
    """Jeden krok explicitní Eulerovy metody (řád 1).

    Parameters
    ----------
    f : RHS
        Pravá strana soustavy.
    t : float
        Aktuální čas.
    y : FloatArray
        Aktuální stav, tvar ``(d,)``.
    h : float
        Délka kroku.

    Returns
    -------
    FloatArray
        Stav v čase ``t + h``, tvar ``(d,)``.
    """
    return y + h * f(t, y)


def rk4_step(f: RHS, t: float, y: FloatArray, h: float, /) -> FloatArray:
    """Jeden krok klasické metody Runge–Kutta 4. řádu.

    Parameters
    ----------
    f : RHS
        Pravá strana soustavy.
    t : float
        Aktuální čas.
    y : FloatArray
        Aktuální stav, tvar ``(d,)``.
    h : float
        Délka kroku.

    Returns
    -------
    FloatArray
        Stav v čase ``t + h``, tvar ``(d,)``.
    """
    k1 = f(t, y)
    k2 = f(t + h / 2, y + h / 2 * k1)
    k3 = f(t + h / 2, y + h / 2 * k2)
    k4 = f(t + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def integrate_fixed(
    f: RHS,
    t_span: tuple[float, float],
    y0: ArrayLike,
    n_steps: int,
    step: Stepper = rk4_step,
) -> tuple[FloatArray, FloatArray]:
    """Integruje soustavu ODR s pevným krokem ``h = (t1 - t0) / n_steps``.

    Parameters
    ----------
    f : RHS
        Pravá strana soustavy.
    t_span : tuple[float, float]
        Počáteční a koncový čas ``(t0, t1)``.
    y0 : ArrayLike
        Počáteční stav; skalár se chápe jako soustava s ``d = 1``.
    n_steps : int
        Počet kroků, ``n_steps >= 1``.
    step : Stepper, optional
        Jednokroková metoda (výchozí :func:`rk4_step`).

    Returns
    -------
    t : FloatArray
        Časy, tvar ``(n_steps + 1,)``.
    y : FloatArray
        Stavy, tvar ``(n_steps + 1, d)``; ``y[0]`` je počáteční stav.

    Raises
    ------
    ValueError
        Pokud ``n_steps < 1`` nebo počáteční stav není 0D/1D.

    Examples
    --------
    >>> t, y = integrate_fixed(lambda t, y: -y, (0.0, 1.0), 1.0, 10)
    >>> t.shape, y.shape
    ((11,), (11, 1))
    """
    if n_steps < 1:
        raise ValueError(f"n_steps musí být alespoň 1, dostal jsem {n_steps}.")
    state = np.atleast_1d(np.asarray(y0, dtype=np.float64))
    if state.ndim != 1:
        raise ValueError(f"Počáteční stav musí být skalár nebo 1D pole, má tvar {state.shape}.")
    t0, t1 = t_span
    t = np.linspace(t0, t1, n_steps + 1)
    h = (t1 - t0) / n_steps
    y = np.empty((n_steps + 1, state.size), dtype=np.float64)
    y[0] = state
    for k in range(n_steps):
        y[k + 1] = step(f, float(t[k]), y[k], h)
    return t, y
