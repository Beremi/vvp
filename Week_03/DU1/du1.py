"""DU1 · Tři cesty k π.

Do tohoto modulu doplň těla funkcí (místa s ``raise NotImplementedError("TODO")``).
Signatury, názvy ani návratové typy neměň – importují je testy i notebook
``zadani.ipynb``.

Pravidla:

- Uvnitř funkcí pro π nepoužívej ``math.sqrt``, ``** 0.5`` ani ``pow(x, 0.5)``:
  všechny odmocniny počítej vlastní funkcí :func:`heron_sqrt` (přes parametr
  ``sqrt``, viz :func:`pi_polygon`).
- Z modulu ``math`` smíš používat konstanty a funkce pro *kontrolu* výsledků
  v notebooku, ne pro samotný výpočet.
"""

import decimal

#: Počet Heronových iterací, které používají funkce pro π, když jim nepředáš
#: vlastní odmocninu. Proč stačí (a proč je i to hodně), řešíš v části 1.
HERON_ITER = 60


def heron_sqrt(a: float, n_iter: int) -> float:
    """Odmocnina Heronovou (babylonskou) metodou.

    Začni z odhadu ``x_0 = a`` a ``n_iter``-krát proveď krok
    ``x_{k+1} = (a / x_k + x_k) / 2``.

    Parameters
    ----------
    a : float
        Nezáporné číslo, jehož odmocninu hledáš. Pro ``a == 0`` vrať ``0.0``
        (iterace by dělila nulou).
    n_iter : int
        Počet iterací, ``n_iter >= 0``. Pro ``n_iter == 0`` vrať počáteční odhad ``a``.

    Returns
    -------
    float
        Aproximace ``sqrt(a)`` po ``n_iter`` krocích.

    Raises
    ------
    ValueError
        Pokud ``a < 0`` nebo ``n_iter < 0``.

    Examples
    --------
    >>> heron_sqrt(4.0, 0)
    4.0
    >>> heron_sqrt(4.0, 1)
    2.5
    """
    raise NotImplementedError("TODO")


def heron_sqrt_history(a: float, n_iter: int) -> list[float]:
    """Všechny iterace Heronovy metody ``[x_0, x_1, ..., x_{n_iter}]``.

    Parameters
    ----------
    a : float
        Nezáporné číslo (pravidla stejná jako u :func:`heron_sqrt`).
    n_iter : int
        Počet iterací, ``n_iter >= 0``.

    Returns
    -------
    list[float]
        Seznam délky ``n_iter + 1``; první prvek je ``x_0 = a``, poslední je
        roven ``heron_sqrt(a, n_iter)``.

    Raises
    ------
    ValueError
        Pokud ``a < 0`` nebo ``n_iter < 0``.
    """
    raise NotImplementedError("TODO")


def default_sqrt(a: float) -> float:
    """Odmocnina, kterou funkce pro π používají, když nedostanou parametr ``sqrt``."""
    return heron_sqrt(a, HERON_ITER)


def pi_polygon_history(n_max: int, sqrt=None) -> list[float]:
    """Obsahy vepsaných pravidelných ``6·2**n``-úhelníků pro ``n = 0, 1, ..., n_max``.

    Jednotková kružnice, start z šestiúhelníku (``b_0 = 1``,
    ``v_0 = sqrt(1 - (b_0/2)**2)``), zdvojení počtu stran::

        b_{k+1} = sqrt((b_k / 2)**2 + (1 - v_k)**2)
        v_{k+1} = sqrt(1 - (b_{k+1} / 2)**2)

    Obsah ``N``-úhelníku je ``N * b * v / 2``.

    Parameters
    ----------
    n_max : int
        Kolikrát zdvojnásobit počet stran (``n_max >= 0``).
    sqrt : callable, optional
        Funkce pro odmocninu. ``None`` znamená :func:`default_sqrt`
        (tvoje Heronova metoda s ``HERON_ITER`` iteracemi).

    Returns
    -------
    list[float]
        Seznam délky ``n_max + 1``; prvek ``n`` je odhad π z ``6·2**n``-úhelníku.

    Raises
    ------
    ValueError
        Pokud ``n_max < 0``.
    """
    raise NotImplementedError("TODO")


def pi_polygon(n: int, sqrt=None) -> float:
    """Odhad π obsahem vepsaného pravidelného ``6·2**n``-úhelníku.

    Parameters
    ----------
    n : int
        Počet zdvojení (``n = 0`` je šestiúhelník, ``n = 1`` dvanáctiúhelník, ...).
    sqrt : callable, optional
        Funkce pro odmocninu; ``None`` znamená :func:`default_sqrt`.

    Returns
    -------
    float
        Obsah ``6·2**n``-úhelníku vepsaného do jednotkové kružnice.

    Examples
    --------
    >>> round(pi_polygon(1), 12)   # dvanáctiúhelník má obsah přesně 3
    3.0
    """
    raise NotImplementedError("TODO")


def pi_polygon_short_history(n_max: int, sqrt=None) -> list[float]:
    """Jako :func:`pi_polygon_history`, ale se „zjednodušeným“ vzorcem z části 5.

    Místo ``b_{k+1}**2 = (b_k/2)**2 + (1 - v_k)**2`` použij algebraicky
    ekvivalentní ``b_{k+1}**2 = 2 * (1 - v_k)`` (důkaz je úkol v části 5).

    Parameters
    ----------
    n_max : int
        Kolikrát zdvojnásobit počet stran (``n_max >= 0``).
    sqrt : callable, optional
        Funkce pro odmocninu; ``None`` znamená :func:`default_sqrt`.

    Returns
    -------
    list[float]
        Seznam délky ``n_max + 1``.
    """
    raise NotImplementedError("TODO")


def pi_newton(n_terms: int, sqrt=None) -> float:
    """Odhad π Newtonovou řadou (1666) s ``n_terms`` členy.

    ``π ≈ 12 · (1/2 − √3/8 − Σ_{i=1}^{n} a_i / (2i + 1))``, kde
    ``a_1 = 1/16`` a ``a_i = a_{i−1} · (2i − 3) / (2i) · 1/4``.

    Parameters
    ----------
    n_terms : int
        Počet členů součtu (``n_terms >= 0``; pro 0 je součet prázdný).
    sqrt : callable, optional
        Funkce pro odmocninu (volá se jen jednou, pro √3); ``None`` znamená
        :func:`default_sqrt`.

    Returns
    -------
    float
        Odhad π.

    Raises
    ------
    ValueError
        Pokud ``n_terms < 0``.
    """
    raise NotImplementedError("TODO")


def pi_newton_history(n_max: int, sqrt=None) -> list[float]:
    """Odhady π Newtonovou řadou pro ``n_terms = 0, 1, ..., n_max``.

    Spočítej je v jednom průchodu (průběžný součet), ne voláním
    :func:`pi_newton` pro každé ``n`` zvlášť.

    Parameters
    ----------
    n_max : int
        Největší počet členů (``n_max >= 0``).
    sqrt : callable, optional
        Funkce pro odmocninu; ``None`` znamená :func:`default_sqrt`.

    Returns
    -------
    list[float]
        Seznam délky ``n_max + 1``; prvek ``n`` je roven ``pi_newton(n)``.
    """
    raise NotImplementedError("TODO")


def first_n_below(values: list[float], target: float, tol: float) -> int:
    """Index prvního prvku, který se od ``target`` liší o méně než ``tol``.

    Parameters
    ----------
    values : list[float]
        Posloupnost odhadů (např. výstup ``pi_polygon_history``).
    target : float
        Přesná (referenční) hodnota.
    tol : float
        Požadovaná absolutní přesnost; podmínka je ostrá: ``|v − target| < tol``.

    Returns
    -------
    int
        Nejmenší index ``k`` s ``abs(values[k] - target) < tol``, nebo ``-1``,
        pokud takový prvek neexistuje.

    Examples
    --------
    >>> first_n_below([3.0, 3.1, 3.14, 3.1416], 3.14159, 1e-2)
    2
    """
    raise NotImplementedError("TODO")


# ---------------------------------------------------------------------------
# BONUS (nepovinné). Pokud bonus neděláš, nech v tělech NotImplementedError.
# ---------------------------------------------------------------------------


def pi_polygon_stable_history(n_max: int, sqrt=None) -> list[float]:
    """BONUS A: zkrácený vzorec z části 5 přepsaný tak, aby nedocházelo ke krácení.

    Parameters
    ----------
    n_max : int
        Kolikrát zdvojnásobit počet stran (``n_max >= 0``).
    sqrt : callable, optional
        Funkce pro odmocninu; ``None`` znamená :func:`default_sqrt`.

    Returns
    -------
    list[float]
        Seznam délky ``n_max + 1``; chyba má pro velká ``n`` zůstat
        na úrovni zaokrouhlovací chyby (≈ 1e-15).
    """
    raise NotImplementedError("TODO")


def pi_newton_decimal(n_terms: int, prec: int = 60) -> decimal.Decimal:
    """BONUS B: Newtonova řada v aritmetice ``decimal.Decimal``.

    Počítej v lokálním kontextu s ``prec`` **platnými číslicemi**
    (``decimal.localcontext``; výsledek vrať ještě uvnitř bloku ``with``).
    √3 spočítej Heronovou metodou v ``Decimal``.

    Parameters
    ----------
    n_terms : int
        Počet členů řady.
    prec : int, optional
        Přesnost kontextu (počet platných číslic), výchozí 60.

    Returns
    -------
    decimal.Decimal
        Odhad π.
    """
    raise NotImplementedError("TODO")
