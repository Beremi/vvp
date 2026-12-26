"""1. 🚫 Účty a prostředí"""

import importlib.util
import shutil
import sys

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

# --- Kontrola prostředí ---
assert sys.version_info[:2] == (3, 12), (
    f"Běžíš v Pythonu {sys.version.split()[0]}, kurz používá 3.12: otevři terminál ve vývojovém kontejneru."
)
packages = [
    "numpy",
    "scipy",
    "matplotlib",
    "pandas",
    "sympy",
    "numba",
    "jax",
    "dolfinx",
    "gmsh",
    "vvp",
]
missing = [name for name in packages if importlib.util.find_spec(name) is None]
assert not missing, f"Chybí balíky {missing}: znovu sestav vývojový kontejner kurzu."
assert shutil.which("git"), "Chybí git: otevři prostředí kurzu."
print(f"Python {sys.version.split()[0]}")
print("OK")
