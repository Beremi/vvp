"""11. 🚫 Transpozice a zploštění"""

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

m = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]


def transpose(m):
    raise NotImplementedError("TODO")


def flatten(m):
    raise NotImplementedError("TODO")


# --- Kontrola ---
assert transpose(m) == [list(col) for col in zip(*m, strict=True)], "Transpozice nesedí."
assert flatten(m) == list(range(1, 13)), "flatten má vrátit prvky po řádcích."
assert transpose(transpose(m)) == m, "Dvojitá transpozice má vrátit původní matici."
print("OK")
