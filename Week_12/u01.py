"""1. 🚫 Předpověď před výpočtem"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

predictions = {}
raise NotImplementedError("TODO")

# --- Kontrola ---
truth = {"l2_ratio": 0.1**2 / 0.05**2, "water_dofs_change": False, "water_shift": 25.0 - 20.0}
assert predictions.keys() == truth.keys(), "Doplň všechny tři klíče."
np.testing.assert_allclose(
    [predictions["l2_ratio"], predictions["water_shift"]],
    [truth["l2_ratio"], truth["water_shift"]],
    rtol=0,
    atol=1e-12,
    err_msg="Zkontroluj poměr chyb a změnu teploty.",
)
assert predictions["water_dofs_change"] is False, "Počet neznámých určuje síť a prostor funkcí."
print("OK")
