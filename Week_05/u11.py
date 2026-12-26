"""11. 🚫 Indexy sousedů na mřížce"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def grid_edges(n):
    """Indexy koncových uzlů vodorovných a svislých hran mřížky n × n."""
    raise NotImplementedError("TODO")


# --- Kontrola ---
left, right, up, down = grid_edges(3)
np.testing.assert_array_equal(left, [0, 1, 3, 4, 6, 7])
np.testing.assert_array_equal(right, [1, 2, 4, 5, 7, 8])
np.testing.assert_array_equal(up, [0, 1, 2, 3, 4, 5])
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
np.testing.assert_array_equal(down, [3, 4, 5, 6, 7, 8])
assert len(grid_edges(10)[0]) == 90, "Mřížka 10 × 10 má 90 vodorovných hran."
print("OK")
