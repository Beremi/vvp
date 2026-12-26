"""Kontroly pro safe_log.py. Tento soubor ponech beze změny."""

import math
import warnings

from safe_log import safe_log

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola ---
assert math.isclose(safe_log(math.e), 1), "Logaritmus e má být 1."
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    assert math.isnan(safe_log(0)) and math.isnan(safe_log(-3)), "Pro nekladné x vrať nan."
assert len(caught) == 2 and all(issubclass(w.category, RuntimeWarning) for w in caught), (
    "Čekám dvě varování RuntimeWarning."
)
print("OK")
