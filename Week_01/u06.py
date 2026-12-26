"""6. 🚫 Git: tři commity a větev"""

import subprocess
from pathlib import Path

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

TMP = Path("tmp")

TMP.mkdir(exist_ok=True)

REPO = TMP / "git-ukol"


def git(*args):
    """Spustí git v repozitáři REPO a vrátí jeho výstup jako text."""
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True).stdout


# --- Kontrola ---
assert len(git("log", "--oneline").splitlines()) >= 3, "Čekám aspoň tři commity."
assert "funkce2" in git("branch", "--merged", "main"), "Větev funkce2 má být sloučená do main."
assert git("show", "main:vypocet.py").count("def ") >= 2, "Na main čekám dvě funkce ve vypocet.py."
print("OK")
