# Jedno prostředí pro všechny bloky, DU i projekt; stejné jako v šabloně.
# Python 3.12 v /dolfinx-env; PYTHONPATH/LD_LIBRARY_PATH z obrazu zachováváme.
FROM dolfinx/lab:v0.10.0

USER root
RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates curl git graphviz gfortran pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Kurzové piny a vvp instaluje setup.sh do Pythonu obrazu po připojení repozitáře.
# Nevytváříme další venv a nepřeinstalováváme mpi4py/petsc4py/h5py/gmsh.
ENV PYTHONDONTWRITEBYTECODE=1 \
    OPENBLAS_NUM_THREADS=2 \
    OMP_NUM_THREADS=2

# Obraz lab jinak startuje Jupyter server; VS Code spravuje vlastní procesy.
ENTRYPOINT []
CMD ["sleep", "infinity"]
