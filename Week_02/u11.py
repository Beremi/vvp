"""11. 🚫 Najdi chybu v kódu od asistenta"""

import itertools

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def max_of_three(x, y, z):
    """Vrátí největší ze tří čísel."""
    if x > y and x > z:
        result = x
    if y > x and y > z:
        result = y
    if z > x and z > y:
        result = z
    return result


print(max_of_three(3, 7, 5), max_of_three(9, 1, 4), max_of_three(1, 2, 3))

failing_input = None  # trojice (x, y, z), na které max_of_three selže
raise NotImplementedError("TODO")


def max_of_three_fixed(x, y, z):
    """Vrátí největší ze tří čísel; funguje i pro shodná čísla."""
    raise NotImplementedError("TODO")


# --- Kontrola ---
assert failing_input is not None, "Zapiš do failing_input trojici, na které max_of_three selže."
try:
    broken = max_of_three(*failing_input) != max(failing_input)
except UnboundLocalError:
    broken = True
assert broken, f"Na vstupu {failing_input} vrací max_of_three správně: hledej jiný vstup."
for triple in [(1, 2, 3), (2, 2, 1), (5, 5, 5), (-1, 0, 0), (0.5, -2.0, 0.5)]:
    for x, y, z in itertools.permutations(triple):
        assert max_of_three_fixed(x, y, z) == max(x, y, z), (
            f"max_of_three_fixed{(x, y, z)} nevrací {max(x, y, z)}."
        )
print("OK")
