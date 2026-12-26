"""5. 🚫 Rozbij a oprav kontrolovaný výpočet"""

import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def derivative_demo(f, x, h):
    """Odhadne první derivaci centrální diferencí."""
    return (f(x + h) - f(x - h)) / (2 * h)


# --- Kontrola ---
assert math.isclose(derivative_demo(math.sin, 1, 1e-5), math.cos(1), rel_tol=1e-9), (
    "Derivace sin v bodě 1 má být cos(1): zkontroluj jmenovatel."
)
print("OK")
