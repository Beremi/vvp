"""Automatická kontrola náležitostí grafu z Matplotlibu.

Používá se v kontrolních buňkách cvičení (Týden 07 a dál): student vytvoří
graf podle zadání a kontrolní buňka ověří, že má požadované vlastnosti.
Kontroluje se jen *struktura* grafu (počet os, popisky, legenda, měřítka,
poměr stran), nikoli správnost vykreslených dat.

Examples
--------
>>> import matplotlib
>>> matplotlib.use("Agg")
>>> import matplotlib.pyplot as plt
>>> from vvp.figcheck import check_figure
>>> fig, ax = plt.subplots()
>>> _ = ax.plot([0, 1], [0, 1], label="data")
>>> _ = ax.set(xlabel="x [m]", ylabel="y [m]")
>>> check_figure(fig, n_axes=1, n_lines=1)
OK – graf splňuje kontrolu
>>> plt.close(fig)
"""

from __future__ import annotations

from collections.abc import Sequence

from matplotlib.axes import Axes
from matplotlib.figure import Figure, SubFigure
from matplotlib.scale import get_scale_names

__all__ = ["check_figure"]

_SCALES_HINT = "např. ax.set_xscale('log') / ax.set_yscale('log') nebo ax.loglog(...)"


def _all_figures(fig: Figure | SubFigure) -> list[Figure | SubFigure]:
    """Vrátí obrázek a všechny jeho vnořené podobrázky (subfigures)."""
    result: list[Figure | SubFigure] = [fig]
    for sub in getattr(fig, "subfigs", []):
        result.extend(_all_figures(sub))
    return result


def _checked_axes(fig: Figure | SubFigure) -> list[Axes]:
    """Osy, které se kontrolují: viditelné a nejde o osy barevné škály (colorbar)."""
    return [
        ax for ax in fig.get_axes() if ax.get_visible() and getattr(ax, "_colorbar", None) is None
    ]


def _fig_text(fig: Figure | SubFigure, attr: str) -> str:
    """Text figure-level popisku (``_suptitle``, ``_supxlabel``, ``_supylabel``) nebo ''."""
    for f in _all_figures(fig):
        artist = getattr(f, attr, None)
        if artist is not None and artist.get_visible() and artist.get_text().strip():
            return artist.get_text()
    return ""


def _shared_siblings(ax: Axes, which: str) -> list[Axes]:
    """Osy sdílející s `ax` vodorovnou (``which='x'``) nebo svislou (``'y'``) osu."""
    group = ax.get_shared_x_axes() if which == "x" else ax.get_shared_y_axes()
    return list(group.get_siblings(ax))


def _has_label(ax: Axes, which: str, fig: Figure | SubFigure) -> bool:
    """Má osa `ax` popisek? Stačí popisek na sdílené ose nebo ``fig.sup{x,y}label``."""
    getter = "get_xlabel" if which == "x" else "get_ylabel"
    if any(getattr(sib, getter)().strip() for sib in _shared_siblings(ax, which)):
        return True
    return bool(_fig_text(fig, f"_sup{which}label").strip())


def _label_matches(ax: Axes, which: str, fig: Figure | SubFigure, expected: str) -> bool:
    """Obsahuje popisek osy (nebo sdílené osy / sup-popisek) zadaný text?"""
    getter = "get_xlabel" if which == "x" else "get_ylabel"
    texts = [getattr(sib, getter)() for sib in _shared_siblings(ax, which)]
    texts.append(_fig_text(fig, f"_sup{which}label"))
    return any(expected in t for t in texts)


def _has_title(ax: Axes) -> bool:
    """Má osa `ax` nějaký titulek (vlevo, uprostřed nebo vpravo)?"""
    return any(ax.get_title(loc=loc).strip() for loc in ("left", "center", "right"))


def _legends(fig: Figure | SubFigure, axes: list[Axes]) -> list:
    """Všechny viditelné legendy s alespoň jednou položkou (u os i u obrázku)."""
    found = []
    for ax in axes:
        leg = ax.get_legend()
        if leg is not None:
            found.append(leg)
    for f in _all_figures(fig):
        found.extend(f.legends)
    return [leg for leg in found if leg.get_visible() and any(t.get_text() for t in leg.texts)]


def _ax_name(i: int, n: int) -> str:
    """Lidsky čitelné označení i-té osy."""
    return "Graf" if n == 1 else f"Podgraf č. {i + 1} (fig.axes[{i}])"


def _validate_bool_or_str(value, name: str) -> None:
    if not isinstance(value, (bool, str)):
        raise TypeError(f"`{name}` musí být True/False nebo text, dostal jsem {value!r}.")


def _validate_scale(value, name: str) -> None:
    if value is None:
        return
    if not isinstance(value, str) or value not in get_scale_names():
        raise ValueError(
            f"`{name}` musí být None nebo jedno z {sorted(get_scale_names())}, "
            f"dostal jsem {value!r}."
        )


def check_figure(
    fig,
    *,
    n_axes: int | None = None,
    xlabel: bool | str = True,
    ylabel: bool | str = True,
    title: bool | str = False,
    n_lines: int | Sequence[int] | None = None,
    legend: bool = False,
    xscale: str | None = None,
    yscale: str | None = None,
    aspect_equal: bool = False,
) -> None:
    """Zkontroluje náležitosti grafu a při první nesplněné vlastnosti selže.

    Kontrolují se všechny viditelné osy obrázku kromě os barevné škály
    (colorbar). Vlastnosti se kontrolují v tomto pořadí: počet os, popisek
    osy x, popisek osy y, titulek, měřítko x, měřítko y, poměr stran (po
    jednotlivých osách), pak počet čar a legenda. Hlásí se první nesplněná.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
        Kontrolovaný obrázek (např. z ``fig, ax = plt.subplots()``).
    n_axes : int or None, optional
        Požadovaný počet os (podgrafů). ``None`` = nekontroluje se.
    xlabel, ylabel : bool or str, optional
        ``True`` (výchozí) = každá osa musí mít neprázdný popisek; stačí, když
        ho má osa se sdílenou osou (``sharex``/``sharey``) nebo obrázek
        (``fig.supxlabel``/``fig.supylabel``). Text = popisek ho musí
        obsahovat (např. ``"[s]"``). ``False`` = nekontroluje se.
    title : bool or str, optional
        ``True`` = každá osa musí mít titulek, nebo obrázek musí mít
        ``fig.suptitle``. Text = některý z titulků ho musí obsahovat.
        ``False`` (výchozí) = nekontroluje se.
    n_lines : int, sequence of int or None, optional
        Počet čar (``Line2D`` v ``ax.lines``, tj. z ``ax.plot``, ``ax.axhline``
        apod.). Celé číslo = celkový počet přes všechny osy; posloupnost =
        počet pro každou osu zvlášť. ``None`` = nekontroluje se.
    legend : bool, optional
        ``True`` = obrázek musí obsahovat alespoň jednu viditelnou neprázdnou
        legendu (``ax.legend()`` nebo ``fig.legend()``). Výchozí ``False``.
    xscale, yscale : str or None, optional
        Požadované měřítko všech os (``"linear"``, ``"log"``, ``"symlog"``,
        ``"logit"``, ...). ``None`` = nekontroluje se.
    aspect_equal : bool, optional
        ``True`` = všechny osy musí mít stejné měřítko na obou osách
        (``ax.set_aspect("equal")``). Výchozí ``False``.

    Returns
    -------
    None
        Při úspěchu vypíše ``OK – graf splňuje kontrolu``.

    Raises
    ------
    AssertionError
        S českou zprávou pojmenovávající první nesplněnou vlastnost.
    TypeError
        Pokud `fig` není obrázek Matplotlibu nebo mají parametry špatný typ.
    ValueError
        Pokud mají parametry nepřípustnou hodnotu.

    Examples
    --------
    >>> import matplotlib
    >>> matplotlib.use("Agg")
    >>> import matplotlib.pyplot as plt
    >>> fig, ax = plt.subplots()
    >>> _ = ax.plot([1, 2], [3, 4])
    >>> check_figure(fig)
    Traceback (most recent call last):
    ...
    AssertionError: Graf nemá popisek osy x. Doplň ax.set_xlabel("veličina [jednotka]").
    >>> plt.close(fig)
    """
    # --- kontrola vstupů ---
    if isinstance(fig, Axes):
        raise TypeError(
            "check_figure očekává obrázek (Figure), ne osu (Axes). "
            "Předej `fig` z `fig, ax = plt.subplots()`, případně `ax.figure`."
        )
    if not isinstance(fig, (Figure, SubFigure)):
        raise TypeError(
            f"check_figure očekává matplotlib.figure.Figure, dostal jsem {type(fig).__name__}."
        )
    if n_axes is not None:
        if isinstance(n_axes, bool) or not isinstance(n_axes, int) or n_axes < 1:
            raise ValueError(
                f"`n_axes` musí být kladné celé číslo nebo None, dostal jsem {n_axes!r}."
            )
    for name, value in (("xlabel", xlabel), ("ylabel", ylabel), ("title", title)):
        _validate_bool_or_str(value, name)
    _validate_scale(xscale, "xscale")
    _validate_scale(yscale, "yscale")
    per_axis_lines: list[int] | None = None
    if n_lines is not None:
        if isinstance(n_lines, bool):
            raise TypeError("`n_lines` musí být celé číslo, posloupnost celých čísel nebo None.")
        if isinstance(n_lines, int):
            if n_lines < 0:
                raise ValueError("`n_lines` nesmí být záporné.")
        elif isinstance(n_lines, Sequence) and all(
            isinstance(k, int) and not isinstance(k, bool) and k >= 0 for k in n_lines
        ):
            per_axis_lines = list(n_lines)
        else:
            raise TypeError("`n_lines` musí být celé číslo, posloupnost celých čísel nebo None.")

    axes = _checked_axes(fig)
    n = len(axes)

    # --- počet os ---
    if n == 0:
        raise AssertionError("Obrázek neobsahuje žádný graf (osy). Vytvoř ho přes plt.subplots().")
    if n_axes is not None and n != n_axes:
        raise AssertionError(
            f"Obrázek má {n} podgrafů (os), očekávám {n_axes}. "
            f"Zkontroluj volání plt.subplots(nrows, ncols)."
        )
    if per_axis_lines is not None and len(per_axis_lines) != n:
        raise AssertionError(
            f"Obrázek má {n} podgrafů (os), ale `n_lines` udává počty čar pro "
            f"{len(per_axis_lines)} podgrafů."
        )

    # --- vlastnosti jednotlivých os ---
    for i, ax in enumerate(axes):
        name = _ax_name(i, n)
        for which, req in (("x", xlabel), ("y", ylabel)):
            if req is False:
                continue
            if not _has_label(ax, which, fig):
                raise AssertionError(
                    f'{name} nemá popisek osy {which}. Doplň ax.set_{which}label("veličina [jednotka]").'
                )
            if isinstance(req, str) and not _label_matches(ax, which, fig, req):
                getter = "get_xlabel" if which == "x" else "get_ylabel"
                raise AssertionError(
                    f"{name}: popisek osy {which} ({getattr(ax, getter)()!r}) "
                    f"neobsahuje očekávaný text {req!r}."
                )
        if title is not False:
            suptitle = _fig_text(fig, "_suptitle")
            if not (_has_title(ax) or suptitle):
                raise AssertionError(
                    f'{name} nemá titulek. Doplň ax.set_title("...") nebo fig.suptitle("...").'
                )
        for which, scale in (("x", xscale), ("y", yscale)):
            if scale is None:
                continue
            actual = ax.get_xscale() if which == "x" else ax.get_yscale()
            if actual != scale:
                raise AssertionError(
                    f"{name} má na ose {which} měřítko {actual!r}, očekávám {scale!r} ({_SCALES_HINT})."
                )
        if aspect_equal:
            aspect = ax.get_aspect()
            if not (aspect == "equal" or (isinstance(aspect, float) and aspect == 1.0)):
                raise AssertionError(
                    f"{name} nemá stejné měřítko na obou osách (aspect je {aspect!r}). "
                    f'Doplň ax.set_aspect("equal").'
                )

    if isinstance(title, str) and title:
        titles = [ax.get_title(loc=loc) for ax in axes for loc in ("left", "center", "right")]
        titles.append(_fig_text(fig, "_suptitle"))
        if not any(title in t for t in titles):
            raise AssertionError(f"Žádný titulek grafu neobsahuje očekávaný text {title!r}.")

    # --- počet čar ---
    if n_lines is not None:
        counts = [len(ax.get_lines()) for ax in axes]
        if per_axis_lines is not None:
            for i, (got, want) in enumerate(zip(counts, per_axis_lines, strict=True)):
                if got != want:
                    raise AssertionError(
                        f"{_ax_name(i, n)} obsahuje {got} čar (Line2D), očekávám {want}."
                    )
        elif sum(counts) != n_lines:
            raise AssertionError(
                f"Graf obsahuje {sum(counts)} čar (Line2D), očekávám {n_lines}. "
                "Počítají se čáry z ax.plot, ax.axhline apod."
            )

    # --- legenda ---
    if legend and not _legends(fig, axes):
        raise AssertionError(
            'Graf nemá legendu. Pojmenuj křivky (ax.plot(..., label="...")) a zavolej ax.legend().'
        )

    print("OK – graf splňuje kontrolu")
