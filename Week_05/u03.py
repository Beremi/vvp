"""3. 🚫 Indexování"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

m = np.arange(30).reshape(5, 6)
row3 = last_col = every_second_col = sub = rev_rows = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
np.testing.assert_array_equal(
    row3, [12, 13, 14, 15, 16, 17], err_msg="row3: třetí řádek má index 2"
)
np.testing.assert_array_equal(last_col, [5, 11, 17, 23, 29], err_msg="last_col má být 1-D pole")
assert every_second_col.shape == (5, 3), f"every_second_col má tvar {every_second_col.shape}"
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
np.testing.assert_array_equal(every_second_col[0], [0, 2, 4])
np.testing.assert_array_equal(
    sub, [[1, 3], [13, 15], [25, 27]], err_msg="sub: řádky 0, 2, 4 × sloupce 1, 3"
)
np.testing.assert_array_equal(
    rev_rows[:, 0], [24, 18, 12, 6, 0], err_msg="rev_rows: řádky pozpátku"
)
print("OK")
