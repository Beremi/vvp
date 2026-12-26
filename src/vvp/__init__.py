"""Pomocné nástroje kurzu Vědecké výpočty v Pythonu (LS 2026/27).

Balík se do Pythonu společného kontejneru instaluje příkazem
``python -m pip install -r requirements.txt -e .``.
Moduly se importují samostatně, např.::

    from vvp.verify import observed_order, assert_order, assert_close
    from vvp.bench import bench, scaling, fit_exponent
    from vvp.figcheck import check_figure

Moduly
------
verify
    Ověřování numerických výsledků: pozorovaný řád konvergence, tabulka
    konvergence, porovnání s tolerancí.
bench
    Poctivé měření doby běhu (``time.perf_counter``, zahřátí, nejlepší z opakování)
    a odhad exponentu škálování.
figcheck
    Automatická kontrola náležitostí grafu z Matplotlibu (popisky os, legenda, ...).
"""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("vvp")
except PackageNotFoundError:  # pragma: no cover - balík není nainstalovaný
    __version__ = "0+unknown"

__all__ = ["__version__"]
