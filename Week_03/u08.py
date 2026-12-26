"""8. 🚫 Fibonacciho generátor"""

from itertools import islice

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def fibonacci():
    raise NotImplementedError("TODO")


def first_n(gen, n):
    raise NotImplementedError("TODO")


# --- Kontrola ---
assert first_n(fibonacci(), 10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34], "Prvních deset členů nesedí."
assert first_n(fibonacci(), 0) == [], "Nula prvků má dát prázdný seznam."
assert first_n(iter("abc"), 5) == ["a", "b", "c"], "Z krátkého vstupu vrať dostupné prvky."
print("OK")
