#!/usr/bin/env bash
# Příprava tvého Codespace / Dev Containeru pro repozitář vvp-DU.
#
#   bash .devcontainer/setup.sh           # úplná příprava (spouští se při vytvoření)
#   bash .devcontainer/setup.sh --start   # jen aktualizace kurz/ a .venv (při každém startu)
#
# Co se děje:
#   1. Materiály kurzu se naklonují do kurz/ (nebo se stáhnou novinky: git pull --ff-only).
#      Složka kurz/ je v .gitignore – do tvého repozitáře se necommituje.
#   2. uv sync vytvoří .venv podle pyproject.toml + uv.lock. Skupina závislostí
#      "kurz" instaluje balík vvp z kurz/ v editovatelném režimu, takže
#      `from vvp.verify import …` funguje a notebooky z kurz/ mají všechny knihovny.
#   3. Zaregistruje se Jupyter jádro "Python (vvp .venv)".
set -uo pipefail

KURZ_URL="${VVP_KURZ_URL:-https://github.com/Beremi/vvp}"
MODE="${1:-}"

cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 1

warn() { echo "VAROVÁNÍ: $*" >&2; }

# --- 1. materiály kurzu v kurz/ -------------------------------------------------
if [[ -d kurz/.git ]]; then
    echo "==> Aktualizuji materiály kurzu (git -C kurz pull --ff-only)"
    if ! git -C kurz pull --ff-only --quiet; then
        warn "Materiály v kurz/ se nepodařilo aktualizovat."
        warn "Nejspíš jsi v kurz/ něco změnil/a. Změny si zkopíruj jinam a pak spusť:"
        warn "    git -C kurz restore . && git -C kurz pull --ff-only"
    fi
else
    echo "==> Klonuji materiály kurzu do kurz/"
    git clone --quiet --single-branch "$KURZ_URL" kurz \
        || warn "Klonování $KURZ_URL selhalo (síť?). Zkus později: bash .devcontainer/setup.sh"
fi

# --- 2. prostředí .venv -----------------------------------------------------------
lock_before="$(sha256sum uv.lock 2>/dev/null || true)"
if [[ -f kurz/pyproject.toml ]]; then
    echo "==> uv sync (prostředí podle uv.lock, včetně balíku vvp z kurz/)"
    # Bez --frozen: když kurz mezitím přidal knihovnu, uv minimálně aktualizuje
    # uv.lock (ostatní verze zůstanou) a doinstaluje ji.
    uv sync
    status=$?
else
    echo "==> uv sync --frozen --no-group kurz (kurz/ chybí, balík vvp nebude k dispozici)"
    uv sync --frozen --no-group kurz
    status=$?
fi
if [[ $status -ne 0 ]]; then
    warn "uv sync selhal. Spusť ho v terminálu ručně a přečti si chybovou hlášku."
    [[ "$MODE" == "--start" ]] || exit "$status"
fi
if [[ "$(sha256sum uv.lock 2>/dev/null || true)" != "$lock_before" ]]; then
    echo "Pozn.: uv.lock se aktualizoval podle nové verze kurzu – commitni ho (git add uv.lock)."
fi

[[ "$MODE" == "--start" ]] && exit 0

# složka pro kopie bloků (cp -r kurz/Week_XX cviceni/ musí vytvořit cviceni/Week_XX)
mkdir -p cviceni

# --- 3. Jupyter jádro + volitelné nástroje (jen při vytvoření) ------------------
echo "==> Registrace Jupyter jádra 'Python (vvp .venv)'"
.venv/bin/python -m ipykernel install --user --name vvp --display-name "Python (vvp .venv)" \
    || warn "Jádro se nepodařilo zaregistrovat; v notebooku vyber interpret .venv/bin/python."

if command -v npm >/dev/null 2>&1; then
    echo "==> Instalace GitHub Copilot CLI (volitelné, od bloku 10)"
    npm install -g @github/copilot >/dev/null 2>&1 \
        || warn "Copilot CLI se nepodařilo nainstalovat; k ničemu povinnému ho nepotřebuješ."
fi

cat <<'EOF'

Hotovo.
   • Materiály kurzu: složka kurz/ (needituj je tam – kopíruj si je ven)
   • Nový DU:         cp -r kurz/Week_03/DU1 DU1
   • Testy:           uv run pytest
   • Jádro notebooků: Python (vvp .venv)
   • Copilot CLI:     spusť `copilot` a přihlas se příkazem /login (od bloku 10)
EOF
