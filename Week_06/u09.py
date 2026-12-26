"""9. 🚫 Bez mezivýsledků (`out=`)"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

rng = np.random.default_rng(42)
A = rng.random(1_000)
B = rng.random(1_000)
expected_result = (A + B) * (-A / 2)  # kontrolní výpočet obvyklou cestou
raise NotImplementedError("TODO")
print(A[:3])

# --- Kontrola ---
np.testing.assert_allclose(A, expected_result, rtol=1e-15, err_msg="Výsledek má být v poli A.")
print("OK")
