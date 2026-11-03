"""DU5 – Řídká matice a difuze na mřížce.

Matice úlohy je ``A = I + eps * L``, kde ``L`` je grafový Laplaceův operátor
(diskrétní Laplacián) čtvercové mřížky ``n × n`` se čtyřmi sousedy a Neumannovou
(„nepropustnou“) hranicí:

- ``L[p, p] = deg(p)`` = počet sousedů buňky ``p`` (4 uvnitř, 3 na hraně, 2 v rohu),
- ``L[p, q] = -1``, pokud jsou buňky ``p`` a ``q`` sousední, jinak 0.

Buňka v řádku ``i`` a sloupci ``j`` mřížky má index ``p = i * n + j``
(číslování po řádcích). Soustava ``A x = b`` je jeden krok implicitní Eulerovy
metody pro rovnici vedení tepla ``u_t = kappa * Δu`` s ``eps = kappa * dt / h**2``.

Doplň těla funkcí označená ``raise NotImplementedError("TODO")``.
Funkce ``reference_3x3`` a ``laplacian_eigenvalues_exact`` jsou zadané.
"""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray
from scipy import sparse
from scipy.sparse import linalg as sla  # noqa: F401 (použiješ ve funkcích níže)

# Grafový Laplacián mřížky 3 × 3 (Neumannova hranice), buňky číslované po řádcích.
_L3 = np.array(
    [
        [2, -1, 0, -1, 0, 0, 0, 0, 0],
        [-1, 3, -1, 0, -1, 0, 0, 0, 0],
        [0, -1, 2, 0, 0, -1, 0, 0, 0],
        [-1, 0, 0, 3, -1, 0, -1, 0, 0],
        [0, -1, 0, -1, 4, -1, 0, -1, 0],
        [0, 0, -1, 0, -1, 3, 0, 0, -1],
        [0, 0, 0, -1, 0, 0, 2, -1, 0],
        [0, 0, 0, 0, -1, 0, -1, 3, -1],
        [0, 0, 0, 0, 0, -1, 0, -1, 2],
    ],
    dtype=np.float64,
)


def reference_3x3(eps: float) -> NDArray[np.float64]:
    """Referenční (plná) matice ``A = I + eps * L`` pro mřížku 3 × 3.

    Pro ``eps = 0.1`` má diagonálu 1.2 v rozích, 1.3 na hranách a 1.4 uprostřed.

    Parameters
    ----------
    eps : float
        Parametr ``eps = kappa * dt / h**2``.

    Returns
    -------
    numpy.ndarray
        Plná matice tvaru ``(9, 9)`` s dtype ``float64``.
    """
    return np.eye(9) + eps * _L3


def assemble_loop(n: int, eps: float) -> sparse.csr_array:
    """Sestaví ``A = I + eps * L`` dvojitým cyklem přes buňky mřížky.

    Matici plň ve formátu ``lil_array`` (efektivní zápis po prvcích) a nakonec ji
    převeď do CSR.

    Parameters
    ----------
    n : int
        Počet buněk mřížky v jednom směru (matice má tvar ``(n*n, n*n)``).
    eps : float
        Váha difuze ``eps > 0``.

    Returns
    -------
    scipy.sparse.csr_array
        Řídká matice tvaru ``(n*n, n*n)`` s dtype ``float64``.
    """
    raise NotImplementedError("TODO")


def assemble_vectorized(n: int, eps: float) -> sparse.csr_array:
    """Sestaví stejnou matici jako :func:`assemble_loop`, ale bez cyklů v Pythonu.

    Postup: z indexové matice ``idx = np.arange(n*n).reshape(n, n)`` vyřízni
    dvojice sousedů vlevo–vpravo a nahoře–dole, z nich poskládej pole
    ``row``, ``col``, ``data`` (mimodiagonální prvky oběma směry + diagonála
    ``1 + eps * deg``) a sestav ``coo_array``, který převedeš do CSR.

    Parameters
    ----------
    n : int
        Počet buněk mřížky v jednom směru.
    eps : float
        Váha difuze ``eps > 0``.

    Returns
    -------
    scipy.sparse.csr_array
        Řídká matice tvaru ``(n*n, n*n)`` s dtype ``float64``.
    """
    raise NotImplementedError("TODO")


def solve_step(A: sparse.sparray, u: NDArray[np.float64]) -> NDArray[np.float64]:
    """Jeden krok implicitní Eulerovy metody: vyřeší ``A x = u`` pomocí ``spsolve``.

    Parameters
    ----------
    A : scipy.sparse.sparray
        Matice soustavy tvaru ``(N, N)`` (CSR nebo CSC).
    u : numpy.ndarray
        Pravá strana s ``N`` prvky, buď jako vektor ``(N,)``, nebo jako mřížka ``(n, n)``.

    Returns
    -------
    numpy.ndarray
        Řešení ``x`` ve **stejném tvaru** jako ``u``.
    """
    raise NotImplementedError("TODO")


def simulate(n: int, eps: float, u0: NDArray[np.float64], n_steps: int) -> NDArray[np.float64]:
    """Provede ``n_steps`` kroků implicitní Eulerovy metody z počátečního stavu ``u0``.

    Matici sestav jednou a jednou ji rozlož (``splu``); v každém kroku pak jen
    řeš soustavu s rozkladem.

    Parameters
    ----------
    n : int
        Velikost mřížky.
    eps : float
        Váha difuze ``eps > 0``.
    u0 : numpy.ndarray
        Počáteční stav tvaru ``(n, n)``.
    n_steps : int
        Počet časových kroků.

    Returns
    -------
    numpy.ndarray
        Pole tvaru ``(n_steps + 1, n, n)``; ``out[0]`` je ``u0``, ``out[k]`` stav po ``k`` krocích.
    """
    raise NotImplementedError("TODO")


def smallest_modes(n: int, k: int) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Najde ``k`` nejmenších vlastních čísel a vlastních vektorů Laplaciánu ``L``.

    Použij ``eigsh`` v režimu posunutí a inverze (shift-invert, parametr ``sigma``).
    ``L`` je singulární (konstantní vektor má vlastní číslo 0), proto zvol ``sigma``
    mírně záporné, např. ``sigma=-1.0``.

    Parameters
    ----------
    n : int
        Velikost mřížky (``n >= 2``).
    k : int
        Počet hledaných vlastních dvojic, ``1 <= k < n*n``.

    Returns
    -------
    eigenvalues : numpy.ndarray
        Tvar ``(k,)``, vzestupně seřazená vlastní čísla.
    eigenvectors : numpy.ndarray
        Tvar ``(n*n, k)``, sloupec ``j`` je normovaný vlastní vektor k ``eigenvalues[j]``.
    """
    raise NotImplementedError("TODO")


def laplacian_eigenvalues_exact(n: int) -> NDArray[np.float64]:
    """Přesná vlastní čísla Laplaciánu mřížky ``n × n`` s Neumannovou hranicí.

    ``lambda_kl = (2 - 2 cos(pi k / n)) + (2 - 2 cos(pi l / n))`` pro ``k, l = 0, …, n-1``
    (součet vlastních čísel Laplaciánu cesty o ``n`` vrcholech ve dvou směrech).

    Parameters
    ----------
    n : int
        Velikost mřížky.

    Returns
    -------
    numpy.ndarray
        Vzestupně seřazená vlastní čísla, tvar ``(n*n,)``.
    """
    lam = 2.0 - 2.0 * np.cos(np.pi * np.arange(n) / n)
    return np.sort((lam[:, None] + lam[None, :]).ravel())
