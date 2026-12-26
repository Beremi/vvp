"""2. 🚫 Továrna na Taylorův polynom"""

import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def make_taylor_exp(n):
    raise NotImplementedError("TODO")


# --- Kontrola ---
p5 = make_taylor_exp(5)
cell_values = [c.cell_contents for c in (p5.__closure__ or [])]
assert any(isinstance(v, tuple) and len(v) == 6 for v in cell_values), (
    "Uzávěr má obsahovat n-tici 6 koeficientů."
)
for x in [-0.5, 0.0, 0.3, 1.0]:
    exact = sum(x**k / math.factorial(k) for k in range(6))
    assert math.isclose(p5(x), exact, rel_tol=1e-14), f"p5({x}) nesedí s přímým součtem."
assert math.isclose(make_taylor_exp(20)(1.0), math.e, rel_tol=1e-15), (
    "Stupeň 20 má dát e na plnou přesnost."
)
print("OK")
