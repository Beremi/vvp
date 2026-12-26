"""5. 🧑‍🏫 Tři chyby od asistenta"""

import time

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# (a) matice s cond ≈ 1e12 a známým řešením
rng = np.random.default_rng(42)
n = 50
Q1, _ = np.linalg.qr(rng.normal(size=(n, n)))
Q2, _ = np.linalg.qr(rng.normal(size=(n, n)))
A = Q1 @ np.diag(np.logspace(0, -12, n)) @ Q2.T
x_true = rng.normal(size=n)
b = A @ x_true
x_ai = np.linalg.inv(A) @ b  # asistent: „inverze je přímočará a stejně přesná“


# (b)
def is_singular(M):
    """Asistent: „matice je singulární, když je determinant prakticky nulový“."""
    return abs(np.linalg.det(M)) < 1e-10


print(is_singular(0.01 * np.eye(10)))


# (c)
def smooth_step(t):
    """Hladký schod: 0 pro t < 0, t² na [0, 1), 1 dál."""
    return 0.0 if t < 0 else (t * t if t < 1 else 1.0)


smooth_step_fast = np.vectorize(smooth_step)  # asistent: „vektorizovaná, tedy rychlá verze“
xs = rng.uniform(-1, 2, size=50_000)

err_inv = err_solve = cond_I = speedup = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
assert err_inv > 10 * err_solve, "inv má být výrazně horší než solve – počítáš chybu vůči x_true?"
assert is_singular(0.01 * np.eye(10)) and np.isclose(cond_I, 1.0), (
    "cond_I: podmíněnost matice 0.01·I"
)
assert speedup < 3, (
    f"np.vectorize vyšlo {speedup:.1f}× rychlejší – měř stejnou úlohu na stejném poli."
)
print("OK")
