"""10. 🚫 Strukturované pole"""

import numpy as np

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

particles = by_mass = ...
raise NotImplementedError("TODO")

# --- Kontrola ---
assert particles.dtype.names == ("name", "mass", "charge"), (
    "Pole: name, mass, charge (v tomto pořadí)."
)
assert particles.dtype["charge"] == np.int8 and particles.dtype["name"] == np.dtype("U10")
assert particles["mass"][particles["name"] == "neutron"][0] == 1.67493e-27, (
    "Hmotnost neutronu není opravená."
)
print("OK: tato část kontroly prošla.")

# --- Kontrola ---
assert list(by_mass["name"]) == ["elektron", "proton", "neutron"], (
    "by_mass má být seřazené podle hmotnosti."
)
np.testing.assert_array_equal(by_mass["charge"], [-1, 1, 0])
print("OK")
