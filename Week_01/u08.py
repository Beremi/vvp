"""8. 🧑‍🏫 Ověř asistenta"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

print("nainstalovaná verze NumPy:", np.__version__)
print("existuje np.float_?", hasattr(np, "float_"))
assert int(np.__version__.split(".")[0]) >= 2, "Kurz počítá s NumPy 2."
assert not hasattr(np, "float_"), "V NumPy 2 už alias np.float_ není."
print("OK")
