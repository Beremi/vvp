"""Kontroly pro oscillation.py. Tento soubor ponech beze změny."""

import numpy as np
from oscillation import plot_oscillation

from vvp.figcheck import check_figure

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

fig_osc, t_zero = plot_oscillation()

# --- Kontrola ---
check_figure(fig_osc, legend=True, xlabel="[s]", ylabel="[")
t_ref = (np.pi / 2 + np.arange(13) * np.pi) / 4
t_ref = t_ref[t_ref <= 10]
assert len(t_zero) == len(t_ref), f"Na [0, 10] s je {len(t_ref)} průchodů nulou, máš {len(t_zero)}."
np.testing.assert_allclose(
    t_zero, t_ref, atol=1e-3, err_msg="Časy průchodů nulou nesedí s cos(4t) = 0."
)
assert len(fig_osc.axes[0].get_lines()) >= 4, "Čekám signál, dvě větve obálky a značky nul."
print("OK")
