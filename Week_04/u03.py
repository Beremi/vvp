"""3. 🤝 Líná posloupnost `Squares`"""

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


class Squares:
    raise NotImplementedError("TODO")


# --- Kontrola ---
s = Squares(10)
assert len(s) == 10 and s[3] == 9 and s[-1] == 81, "Délka a kladný či záporný index nesedí."
assert s[2:8:2] == [4, 16, 36] and s[::-3] == [81, 36, 9, 0], "Řezy nesedí."
big = Squares(10**12)
assert list(Squares(4)) == [0, 1, 4, 9] and big[-1] == (10**12 - 1) ** 2, (
    "Prvky počítej až při přístupu."
)
try:
    s[10]
except IndexError:
    pass
else:
    raise AssertionError("Index za koncem má vyhodit IndexError.")
print("OK")
