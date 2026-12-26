"""10. 🚫 Tabulka do CSV a zpět"""

import csv
import math
from pathlib import Path

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

TMP = Path("tmp")

TMP.mkdir(exist_ok=True)

path = TMP / "tabulka.csv"
table = []  # sem načti trojice (n, n², √n)
raise NotImplementedError("TODO")

# --- Kontrola ---
lines = path.read_text(encoding="utf-8").splitlines()
assert lines[0] == "n,n2,sqrt_n" and len(lines) == 21, "Čekám hlavičku a dvacet řádků."
assert len(table) == 20 and table[3][:2] == (4, 16), "Načtená tabulka nesedí."
assert all(math.isclose(s, math.sqrt(n), rel_tol=1e-9) for n, _, s in table), (
    "Odmocniny se při zápisu změnily."
)
print("OK")
