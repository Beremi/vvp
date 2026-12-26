"""2. 🚫 První funkce a kontrola"""

import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def greet(name):
    """Vrátí pozdrav "Ahoj, <name>!"."""
    raise NotImplementedError("TODO")


def circle_area(r):
    """Vrátí obsah kruhu o poloměru r."""
    raise NotImplementedError("TODO")


# --- Kontrola ---
assert greet("Ada") == "Ahoj, Ada!", "greet má vrátit pozdrav se jménem a vykřičníkem."
assert math.isclose(circle_area(1), math.pi), "Jednotkový kruh má obsah π."
assert math.isclose(circle_area(0), 0, abs_tol=1e-15), "Nulový poloměr má dát nulový obsah."
print("OK")
