"""4. 🧑‍🏫 Polykání výjimek"""

import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def mean_of_measurements(raw):
    values = []
    for item in raw:
        try:
            values.append(float(item))
        except:  # noqa: E722
            pass
    return sum(values) / len(values)


data = ["1.5", "2.5", "3,5", "2.0", "n/a"]
print(mean_of_measurements(data))


def parse_number(s):
    try:
        return float(s.strip().replace(",", "."))
    except ValueError as e:
        raise ValueError(f"Řetězec {s!r} není číslo.") from e


def mean_of_measurements_fixed(raw):
    raise NotImplementedError("TODO")


# --- Kontrola ---
assert math.isclose(mean_of_measurements_fixed(["1.5", "2.5", "3,5", "2.0"]), 2.375), (
    "Průměr má být 2.375."
)
try:
    mean_of_measurements_fixed(data)
except ValueError as e:
    assert "4" in str(e), "Zpráva má obsahovat index chybné položky (4)."
else:
    raise AssertionError("Pro 'n/a' má funkce vyhodit ValueError.")
print("OK")
