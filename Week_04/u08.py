"""8. 🚫 Vlastní výjimka s atributy"""

import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


class ConvergenceError(RuntimeError):
    def __init__(self, iterations, residual):
        raise NotImplementedError("TODO")


def newton(f, df, x0, tol=1e-12, max_iter=50):
    raise NotImplementedError("TODO")


# --- Kontrola ---
assert math.isclose(newton(lambda x: x * x - 2, lambda x: 2 * x, 1), math.sqrt(2), rel_tol=1e-12), (
    "Kořen x² - 2 nesouhlasí."
)
try:
    newton(lambda x: x * x + 1, lambda x: 2 * x, 0.5, max_iter=30)
except ConvergenceError as error:
    assert error.iterations == 30 and error.residual >= 1, (
        "Výjimka má nést počet kroků a poslední reziduum."
    )
    assert isinstance(error, RuntimeError) and "30" in str(error), (
        "Zkontroluj předka a zprávu výjimky."
    )
else:
    raise AssertionError("Pro x² + 1 čekám ConvergenceError.")
print("OK")
