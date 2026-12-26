"""7. 🚫 Nejmenší čtverce"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

rng = np.random.default_rng(42)
x = np.linspace(0, 3, 100)
c_true = np.array([1.0, -2.0, 0.5])
y = c_true[0] + c_true[1] * x + c_true[2] * x**2 + rng.normal(0.0, 0.1, size=x.size)
V = c_lstsq = c_normal = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
assert V.shape == (100, 3), "V má mít tvar (100, 3) se sloupci 1, x, x²."
se = 0.1 * np.sqrt(np.diag(np.linalg.inv(V.T @ V)))  # směrodatná chyba koeficientů
assert np.all(np.abs(c_lstsq - c_true) < 4 * se), (
    "Koeficienty jsou dál od pravdy, než šum dovoluje."
)
np.testing.assert_allclose(
    c_normal, c_lstsq, rtol=1e-8, err_msg="Pro stupeň 2 se obě metody shodují."
)
print("OK")
