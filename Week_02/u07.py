"""7. 🚫 Spoření"""

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def years_to_target(target, rate, deposit):
    """Počet let, po kterých zůstatek poprvé dosáhne target."""
    raise NotImplementedError("TODO")


print(years_to_target(1_000_000, 0.09, 12_000))

# --- Kontrola ---
assert years_to_target(12_000, 0.09, 12_000) == 1, (
    "Po prvním vkladu je na účtu přesně 12 000 Kč: 1 rok."
)
assert years_to_target(120_000, 0.0, 12_000) == 10, "Bez úroků je 120 000 Kč po 10 letech."
assert years_to_target(1_000_000, 0.09, 12_000) == 25, (
    "Pro 1 000 000 Kč nesedí počet let: pořadí úroku a vkladu?"
)
print("OK")
