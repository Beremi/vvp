"""4. 🤝 Porovnej výsledek se známou funkcí"""

import deska
import numpy as np
from mpi4py import MPI

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

assert MPI.COMM_WORLD.size == 1, "Skript spouštěj v jednom procesu."


def square_study(ns):
    raise NotImplementedError("TODO")


# --- Kontrola ---
h_study, errors_study, p_study = square_study([8, 16, 32])
np.testing.assert_allclose(h_study, 1.0 / np.array([8, 16, 32]), rtol=0, atol=1e-15)
assert (
    np.shape(errors_study) == (3,)
    and np.all(np.isfinite(errors_study))
    and np.all(errors_study > 0)
    and np.all(np.diff(errors_study) < 0)
), "Vrať tři kladné konečné chyby, které klesají."
assert abs(p_study - 2) < 0.1, f"Na této úloze čekám řád přibližně 2, vyšlo {p_study:.3f}."
print(np.column_stack((h_study, errors_study)))
print(f"pozorovaný řád: {p_study:.3f}")
print("OK")
