"""7. 🚫 Reprodukovatelná náhoda"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

rng = samples = samples_again = ...
same_next = None
raise NotImplementedError("TODO")

# --- Kontrola ---
assert samples.shape == (1000,), "samples má mít 1000 prvků."
assert abs(samples.mean() - 10) < 3 * 2 / np.sqrt(1000), "Průměr je moc daleko od 10 – parametry?"
np.testing.assert_array_equal(samples, samples_again, err_msg="Stejné semínko má dát stejná čísla.")
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
assert same_next is not None, "Vyplň odhad same_next."
assert same_next == (rng.random() == np.random.default_rng(42).random()), (
    "Odhad same_next nesedí – generátor si pamatuje stav."
)
print("OK")
