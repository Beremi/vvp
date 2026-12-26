#!/usr/bin/env bash
# Materiály kurzu a stejné prostředí jako v repozitáři vyučujícího.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
COURSE_URL="${VVP_KURZ_URL:-https://github.com/Beremi/vvp}"
if [[ -d kurz/.git ]]; then
    if ! git -C kurz pull --ff-only; then
        echo "Kurz se nepodařilo aktualizovat. Zachovej své změny a vyřeš stav v kurz/." >&2
        exit 1
    fi
else
    git clone --single-branch "$COURSE_URL" kurz
fi
mkdir -p cviceni
# Při startu znovu ověří piny; pip už nainstalované verze nestahuje znovu.
bash kurz/.devcontainer/install.sh
python3 - <<'CHECK'
import sys
import dolfinx
import gmsh
import h5py
from mpi4py import MPI
from petsc4py import PETSc
assert sys.version_info[:2] == (3, 12), sys.version
assert dolfinx.__version__.startswith("0.10."), dolfinx.__version__
print("Python:", sys.executable, "DOLFINx:", dolfinx.__version__, "gmsh:", gmsh.__version__)
CHECK
python3 -m ipykernel install --user --name python3 --display-name "Python (vvp)"
if [[ "${1:-}" != "--start" ]] && command -v npm >/dev/null 2>&1; then
    npm install -g @github/copilot >/dev/null 2>&1 \
        || echo "Copilot CLI není dostupný; můžeš použít Copilot Chat." >&2
fi
echo "Hotovo. Začni v README.md. Pro výklad zvol Python (vvp), pro úlohy otevři terminál."
