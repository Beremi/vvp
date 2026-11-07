"""DU4 · Kyvadlo: od rovnice k experimentu.

Doplň těla funkcí (místa s ``raise NotImplementedError("TODO")``). Signatury,
názvy a návratové typy neměň – kontrolují je testy v ``tests/test_du4.py``.

Značení
-------
Stav kyvadla je vektor ``y = [theta, omega]``: úhel výchylky ``theta`` [rad]
a úhlová rychlost ``omega = theta'`` [rad/s]. Pohybová rovnice tlumeného
matematického kyvadla délky ``L`` v tíhovém poli ``g``::

    theta'' = -(g / L) * sin(theta) - gamma * theta'

Pozor: ``gamma`` v ``pendulum_rhs``/``simulate`` je koeficient tlumení v rovnici
[1/s]; parametr ``gamma`` funkce ``model`` je *rychlost útlumu amplitudy*
(pro malé výchylky vyjde poloviční, viz zadání, část 4).
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np  # noqa: F401  (v kostře zatím nepoužité)
from numpy.typing import NDArray
from scipy import integrate, optimize, special  # noqa: F401  (v kostře zatím nepoužité)

RHS = Callable[[float, NDArray], NDArray]
Step = Callable[[RHS, float, NDArray, float], NDArray]


# --------------------------------------------------------------- 1. rovnice a simulace


def pendulum_rhs(
    t: float, y: NDArray, g: float = 9.81, L: float = 1.0, gamma: float = 0.0
) -> NDArray:
    """Pravá strana soustavy prvního řádu pro (tlumené) kyvadlo.

    Parameters
    ----------
    t : float
        Čas [s] (rovnice na něm explicitně nezávisí; je v signatuře kvůli ``solve_ivp``).
    y : NDArray
        Stav ``[theta, omega]``, tvar ``(2,)`` (``solve_ivp`` s ``vectorized=False``).
    g : float, optional
        Tíhové zrychlení [m/s²].
    L : float, optional
        Délka kyvadla [m].
    gamma : float, optional
        Koeficient tlumení [1/s] (člen ``-gamma * omega``).

    Returns
    -------
    NDArray
        Derivace ``[theta', omega']``, tvar ``(2,)``.
    """
    raise NotImplementedError("TODO")


def simulate(
    theta0: float,
    omega0: float,
    t_span: tuple[float, float],
    *,
    g: float = 9.81,
    L: float = 1.0,
    gamma: float = 0.0,
    rtol: float = 1e-8,
    atol: float = 1e-10,
    t_eval: NDArray | None = None,
):
    """Numericky vyřeší pohyb kyvadla pomocí ``scipy.integrate.solve_ivp``.

    Parameters
    ----------
    theta0, omega0 : float
        Počáteční úhel [rad] a úhlová rychlost [rad/s].
    t_span : tuple[float, float]
        Časový interval ``(t0, t1)`` [s].
    g, L, gamma : float, optional
        Parametry kyvadla (viz :func:`pendulum_rhs`).
    rtol, atol : float, optional
        Relativní a absolutní tolerance předané řešiči.
    t_eval : NDArray or None, optional
        Časy, ve kterých se má řešení vrátit; ``None`` = časy zvolené řešičem.

    Returns
    -------
    OdeResult
        Výsledek ``solve_ivp`` (``sol.t``, ``sol.y`` tvaru ``(2, n)``, ``sol.success``, ...).
    """
    raise NotImplementedError("TODO")


def energy(y: NDArray, g: float = 9.81, L: float = 1.0) -> NDArray:
    """Mechanická energie kyvadla vztažená na jednotku hmotnosti [J/kg].

    ``E = 0.5 * L**2 * omega**2 + g * L * (1 - cos(theta))``

    Parameters
    ----------
    y : NDArray
        Stav tvaru ``(2,)`` nebo trajektorie tvaru ``(2, n)`` (sloupce = časy,
        jako ``sol.y`` ze ``solve_ivp``).
    g, L : float, optional
        Parametry kyvadla.

    Returns
    -------
    NDArray
        Energie, tvar ``()`` pro jeden stav, ``(n,)`` pro trajektorii.
    """
    raise NotImplementedError("TODO")


# --------------------------------------------------------------- 2. perioda


def period_numeric(theta0: float, *, g: float = 9.81, L: float = 1.0) -> float:
    """Perioda netlumeného kyvadla spočtená numericky pomocí událostí (events).

    Kyvadlo startuje z klidu (``omega0 = 0``) s výchylkou ``theta0``; perioda je
    rozdíl časů dvou po sobě jdoucích průchodů ``theta = 0`` směrem nahoru.
    Požadavky: relativní přesnost aspoň ``1e-6`` pro ``theta0`` až 3 rad (tomu
    přizpůsob tolerance řešiče) a doba výpočtu jednoho volání pod 1 s.

    Parameters
    ----------
    theta0 : float
        Amplituda [rad], ``0 < theta0 < pi``.
    g, L : float, optional
        Parametry kyvadla.

    Returns
    -------
    float
        Perioda [s].
    """

    raise NotImplementedError("TODO")


def period_exact(theta0: float, *, g: float = 9.81, L: float = 1.0) -> float:
    """Přesná perioda netlumeného kyvadla s amplitudou ``theta0``.

    ``T = 4 * sqrt(L / g) * K(m)``, kde ``K`` je úplný eliptický integrál
    prvního druhu a ``m = sin(theta0 / 2)**2`` (pozor: ``scipy.special.ellipk``
    bere parametr ``m = k**2``, ne modul ``k``).

    Parameters
    ----------
    theta0 : float
        Amplituda [rad], ``0 <= theta0 < pi``.
    g, L : float, optional
        Parametry kyvadla.

    Returns
    -------
    float
        Perioda [s].
    """
    raise NotImplementedError("TODO")


# --------------------------------------------------------------- 3. vlastní krokovače


def euler_step(f: RHS, t: float, y: NDArray, h: float) -> NDArray:
    """Jeden krok explicitní Eulerovy metody (řád 1): ``y + h f(t, y)``."""
    raise NotImplementedError("TODO")


def rk4_step(f: RHS, t: float, y: NDArray, h: float) -> NDArray:
    """Jeden krok klasické metody Runge–Kutta 4. řádu."""
    raise NotImplementedError("TODO")


def integrate_fixed(
    step: Step, f: RHS, t_span: tuple[float, float], y0, h: float
) -> tuple[NDArray, NDArray]:
    """Integruje ``y' = f(t, y)`` s pevným krokem pomocí zadaného krokovače.

    Počet kroků je ``n = round((t1 - t0) / h)``; skutečný krok je
    ``(t1 - t0) / n``, takže poslední čas je přesně ``t1``.

    Parameters
    ----------
    step : callable
        Krokovač se signaturou ``step(f, t, y, h) -> y_next`` (např. :func:`rk4_step`).
    f : callable
        Pravá strana ``f(t, y)`` vracející pole tvaru ``(len(y0),)``.
    t_span : tuple[float, float]
        Interval ``(t0, t1)``.
    y0 : array_like
        Počáteční stav (číslo nebo 1D pole).
    h : float
        Požadovaná délka kroku, ``h > 0``.

    Returns
    -------
    t : NDArray
        Časy, tvar ``(n + 1,)``.
    Y : NDArray
        Stavy, tvar ``(n + 1, len(y0))``; ``Y[k]`` je stav v čase ``t[k]``.
    """
    raise NotImplementedError("TODO")


# --------------------------------------------------------------- 4. experiment


def model(t, A: float, gamma: float, omega: float, phi: float, c: float) -> NDArray:
    """Model tlumených kmitů: ``A * exp(-gamma t) * cos(omega t + phi) + c``.

    Parameters
    ----------
    t : array_like
        Časy [s].
    A : float
        Počáteční amplituda [rad].
    gamma : float
        Rychlost útlumu amplitudy [1/s].
    omega : float
        Úhlová frekvence tlumených kmitů [rad/s].
    phi : float
        Fáze [rad].
    c : float
        Posun nulové polohy [rad].

    Returns
    -------
    NDArray
        Hodnoty modelu, stejný tvar jako ``t``.
    """
    raise NotImplementedError("TODO")


def fit_measurement(t, y, p0=None) -> tuple[NDArray, NDArray]:
    """Nafituje :func:`model` na naměřená data pomocí ``scipy.optimize.curve_fit``.

    Parameters
    ----------
    t, y : array_like
        Časy [s] a naměřené úhly [rad], stejná délka.
    p0 : sequence of float or None, optional
        Počáteční odhad ``(A, gamma, omega, phi, c)``. Pokud je ``None``, odhadne
        se z dat (frekvence z průchodů střední hodnotou apod.).

    Returns
    -------
    params : NDArray
        Nafitované parametry ``(A, gamma, omega, phi, c)``, tvar ``(5,)``, v
        jednoznačném tvaru: ``A > 0``, ``omega > 0`` a ``phi`` v intervalu
        ``[-pi, pi)``. (Stejnou křivku dávají i ``(-A, phi + pi)`` nebo
        ``(-omega, -phi)`` – takové výsledky před vrácením převeď.)
    perr : NDArray
        Jejich směrodatné odchylky ``sqrt(diag(pcov))``, tvar ``(5,)``.
    """
    raise NotImplementedError("TODO")


# --------------------------------------------------------------- bonus


def driven_rhs(
    t: float, y: NDArray, gamma: float = 0.5, F: float = 1.2, omega_d: float = 2 / 3
) -> NDArray:
    """Bonus: buzené tlumené kyvadlo v bezrozměrném tvaru.

    ``theta'' = -sin(theta) - gamma * theta' + F * cos(omega_d * t)``
    """
    raise NotImplementedError("TODO")


def poincare_section(
    theta0: float,
    omega0: float,
    n_periods: int,
    *,
    n_transient: int = 50,
    gamma: float = 0.5,
    F: float = 1.2,
    omega_d: float = 2 / 3,
) -> NDArray:
    """Bonus: Poincarého řez buzeného kyvadla.

    Stav se vzorkuje v časech ``t_k = k * 2 pi / omega_d`` (jednou za periodu
    buzení); prvních ``n_transient`` vzorků se zahodí. Úhel se vrací
    zabalený do intervalu ``[-pi, pi)``.

    Returns
    -------
    NDArray
        Pole tvaru ``(n_periods, 2)`` se sloupci ``theta``, ``omega``.
    """
    raise NotImplementedError("TODO")
