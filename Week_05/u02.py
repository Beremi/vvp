"""2. 🤝 Konstrukce"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

border = board_slices = board_tile = sub = inner = m9 = m9_f32 = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
expected_border = np.ones((5, 5), dtype=int)
expected_border[1:4, 1:4] = 0
np.testing.assert_array_equal(border, expected_border, err_msg="(a) okraj jedničky, vnitřek nuly")
expected_board = np.array([[(i + j) % 2 for j in range(8)] for i in range(8)])
np.testing.assert_array_equal(board_slices, expected_board, err_msg="(b) šachovnice z řezů")
np.testing.assert_array_equal(board_tile, expected_board, err_msg="(b) šachovnice z np.tile")
expected_sub = np.zeros((5, 5), dtype=int)
expected_sub[[1, 2, 3, 4], [0, 1, 2, 3]] = [1, 2, 3, 4]
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
np.testing.assert_array_equal(sub, expected_sub, err_msg="(c) čísla 1–4 na první poddiagonále")
assert inner.shape == (10,) and inner.min() > 0 and inner.max() < 1, "(d) 10 hodnot uvnitř (0, 1)"
np.testing.assert_allclose(np.diff(inner), 1 / 11, err_msg="(d) hodnoty mají být rovnoměrné")
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
np.testing.assert_array_equal(m9, np.arange(9).reshape(3, 3), err_msg="(e) m9")
assert m9_f32.dtype == np.float32 and not np.shares_memory(m9, m9_f32), "(e) kopie typu float32"
print("OK")
