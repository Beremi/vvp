"""9. 🚫 Sčítání"""

import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

results = {}  # n -> (cyklus, sum, fsum, n * 0.1)
raise NotImplementedError("TODO")

# --- Kontrola ---
assert sorted(results) == [10, 100, 10**6], "Spočítej všechny tři hodnoty n."
for n, (loop, builtin_sum, fsum, product) in results.items():
    assert math.isclose(fsum, product, rel_tol=1e-15) and math.isclose(
        builtin_sum, fsum, rel_tol=1e-15
    ), "sum, fsum a násobení se mají shodovat v mezích zaokrouhlování."
    assert math.isclose(loop, product, rel_tol=1e-9), f"Cyklus pro n = {n} je úplně mimo."
print("OK")
