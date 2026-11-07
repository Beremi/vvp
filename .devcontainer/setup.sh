#!/usr/bin/env bash
# Příprava prostředí kurzu v Dev Containeru / Codespace.
# Spouští se automaticky (updateContentCommand); ručně: bash .devcontainer/setup.sh
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

echo "==> Prostředí kurzu: uv sync --frozen (přesně podle uv.lock)"
uv sync --frozen

echo "==> Registrace Jupyter jádra 'Python (vvp .venv)'"
uv run --frozen python -m ipykernel install --user --name vvp --display-name "Python (vvp .venv)"

# GitHub Copilot CLI (volitelné, od bloku 10). Selhání instalace nevadí.
if command -v npm >/dev/null 2>&1; then
    echo "==> Instalace GitHub Copilot CLI (best effort)"
    npm install -g @github/copilot >/dev/null 2>&1 \
        || echo "    Copilot CLI se nepodařilo nainstalovat; kurz funguje i bez něj."
fi

echo
echo "Hotovo. V notebooku vyber jádro 'Python (vvp .venv)'."
echo "Copilot CLI (volitelné): spusť 'copilot' a přihlas se příkazem /login."
