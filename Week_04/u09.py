"""9. 🚫 SymPy jako příprava na DU2"""

import math

import sympy as sym

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

POINTS = [-1.0, -0.3, 0.2, 0.9, 1.7]
sympy_values = []
raise NotImplementedError("TODO")
print(sympy_values)

# --- Kontrola ---
REFERENCE = [
    2.404416815324956,
    0.8088292477920851,
    0.357295068721163,
    0.005679814847599444,
    0.11429257871596865,
]
assert len(sympy_values) == len(POINTS), "Čekám jednu hodnotu pro každý bod."
for t, got, ref in zip(POINTS, sympy_values, REFERENCE, strict=True):
    assert math.isclose(got, ref, rel_tol=1e-12), f"V bodě {t} vyšlo {got}, čekám {ref}."
print("OK")
