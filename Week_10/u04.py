"""4. 🚫 Recenze záplaty"""

from pathlib import Path

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")

print(Path("numkit_patch/agent.diff").read_text(encoding="utf-8"))

findings = {}
raise NotImplementedError("TODO")

# --- Kontrola ---
assert len(findings) == 3 and all(isinstance(v, str) and v.strip() for v in findings.values()), (
    "Vyplň tři nálezy s důvodem i způsobem ověření."
)
print("OK – věcný obsah ještě projdi s vyučujícím")
