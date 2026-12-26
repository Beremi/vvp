#!/usr/bin/env bash
# Příprava společného prostředí po připojení repozitáře.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

bash .devcontainer/install.sh
python3 - <<'CHECK'
import sys
import dolfinx
import gmsh
import h5py
from mpi4py import MPI
from petsc4py import PETSc
assert sys.version_info[:2] == (3, 12), sys.version
assert dolfinx.__version__.startswith("0.10."), dolfinx.__version__
print("Python:", sys.executable)
print("DOLFINx:", dolfinx.__version__, "gmsh:", gmsh.__version__)
print("MPI:", MPI.Get_version(), "PETSc:", PETSc.Sys.getVersion(), "h5py:", h5py.__version__)
CHECK
# python3 je jméno uložené v metadatech všech kurzových notebooků.
python3 -m ipykernel install --user --name python3 --display-name "Python (vvp)"
if command -v npm >/dev/null 2>&1; then
    npm install -g @github/copilot >/dev/null 2>&1 \
        || echo "Copilot CLI se nepodařilo nainstalovat; můžeš použít Copilot Chat." >&2
fi
echo "Hotovo. Pro výklad vyber jádro Python (vvp). Skripty spouštěj v terminálu podle Week_01/README.md."
