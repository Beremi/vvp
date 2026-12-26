"""10. 🚫 Měření jako `@dataclass(frozen=True)`"""

from dataclasses import FrozenInstanceError, dataclass

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

raw = [(2.0, -1.5, "°C"), (0.5, 3.2, "m"), (1.0, 4.0, "°C"), (0.0, 1.1, "m"), (3.0, 7.0, "Pa")]


@dataclass(frozen=True, order=True)
class Measurement:
    raise NotImplementedError("TODO")


data = []  # seřazený seznam Measurement
by_unit = {}  # jednotka -> seznam měření
raise NotImplementedError("TODO")


def describe(m):
    raise NotImplementedError("TODO")


# --- Kontrola ---
assert [m.t for m in data] == [0.0, 0.5, 1.0, 2.0, 3.0], "Data mají být seřazená podle času."
assert sorted(by_unit) == ["Pa", "m", "°C"] and len(by_unit["°C"]) == 2, (
    "Seskupení podle jednotek nesedí."
)
assert [describe(m) for m in data] == ["délka", "délka", "teplota", "mráz", "neznámé"], (
    "describe nesedí."
)
try:
    data[0].value = 0
except FrozenInstanceError:
    pass
else:
    raise AssertionError("Measurement má být neměnná (frozen=True).")
print("OK")
