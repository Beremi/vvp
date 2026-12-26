#!/usr/bin/env bash
# Společná instalace pro kurz, studentskou šablonu a CI.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

python3 -m pip install --no-cache-dir -r requirements.txt -e .

# Obraz lab:v0.10.0 obsahuje HDF5, ale může chybět jeho rozhraní pro Python.
# Existující sestavení h5py ponecháme včetně případné podpory MPI.
python3 - <<'PYTHON'
import importlib.util
import subprocess
import sys

if importlib.util.find_spec("h5py") is None:
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "--no-cache-dir", "--only-binary=:all:",
         "--no-deps", "h5py==3.16.0"],
        check=True,
    )
PYTHON
