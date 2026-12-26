"""7. 🧑‍🏫 Comprehension s tutorem"""

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def odd_values_comprehension(d):
    return {k: [x for x in v if x % 2] for k, v in d.items()}


def odd_values_loops(d):
    raise NotImplementedError("TODO")


# --- Kontrola ---
sample = {"a": [1, 2, 3, 4, 5], "b": [2, 4], "c": [], "d": [-3, -2, 7]}
expected = {"a": [1, 3, 5], "b": [], "c": [], "d": [-3, 7]}
assert odd_values_loops(sample) == expected, "Ve slovníku mají zůstat jen liché hodnoty."
assert odd_values_loops(sample) == odd_values_comprehension(sample), (
    "Verze s cykly dává jiný výsledek."
)
print("OK")
