# Prostředí kurzu Vědecké výpočty v Pythonu (LS 2026/27)
# Stejný obraz používá i šablona studentského repozitáře (student_template/.devcontainer/).
#
# Verze jsou připnuté (ověřeno 2026-11-02); před semestrem je případně posuň:
#   python: https://hub.docker.com/_/python  (zůstaň na 3.14.x — Numba pro 3.15 zatím není)
#   uv:     https://github.com/astral-sh/uv/releases
FROM python:3.14.9-slim-trixie

# build-essential, gfortran, pkg-config: Cython, cffi, f2py, překlad C (blok 11, doplňky)
# libopenmpi-dev, openmpi-bin: mpi4py a mpirun (doplněk 11y)
# graphviz: kreslení grafů volání z profilerů (blok 11)
RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential \
        ca-certificates \
        curl \
        gfortran \
        git \
        graphviz \
        libopenmpi-dev \
        openmpi-bin \
        pkg-config \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.13.6 /uv /uvx /usr/local/bin/
