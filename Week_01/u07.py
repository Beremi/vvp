"""7. 🚫 Git: konflikt sám/sama"""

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
notes = (REPO / "poznamky.md").read_text(encoding="utf-8")
assert all(marker not in notes for marker in ["<<<<<<<", "=======", ">>>>>>>"]), (
    "V souboru zůstaly značky konfliktu."
)
assert git("log", "--merges", "--oneline").strip(), "V historii chybí slučovací commit."
assert git("status", "--porcelain") == "", "Repozitář není čistý: dokonči merge."
print("OK")
