"""11. 🚫 Past v `eigh`"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

N = np.array([[1.0, 0.0], [4.0, 3.0]])
lam_eig = lam_eigh = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
np.testing.assert_allclose(lam_eig, [1.0, 3.0])
assert not np.allclose(lam_eig, lam_eigh), "eigh na nesymetrické matici dává jiná čísla."
np.testing.assert_allclose(
    lam_eigh,
    np.linalg.eigvalsh(np.array([[1.0, 4.0], [4.0, 3.0]])),
    err_msg="Kterou matici eigh ve skutečnosti rozložila?",
)
print("OK")
