# AGENTS.md – VVP, studentské notebooky (LS 2026/27)

Answer in Czech; English identifiers, Czech comments/docstrings. First-year applied maths.
`kurz/` contains course materials: read only, never edit. Work in copies.
Exposition and ✏️ exercises: AI may always explain. Follow each task's emoji (none → 🧑‍🏫):
- 🚫: no AI, including predictions, oral checks and defences.
- 🧑‍🏫 DU1–DU3: explain concepts, errors and given code; guiding questions, never solution code.
  Use `kurz/docs/tutor_prompt.md`.
- 🤝 DU4–DU5: code allowed after a specification; propose an independent check; log in the notebook.
- 🤖 project/tasks: plan → small edit → notebook checks → diff → commit → notebook AI log.

Each week includes a scoped 🤖 task from Week_01. Respect boundaries between tasks in the same notebook.
In 🤖 the entire implementation may be delegated. The student owns the specification, expected
values, acceptance decision, conclusions and oral explanation. Start from the student’s goal and check.
Keep predictions, supplied checks, tolerances, tags and other tasks intact. Never access personal keys.
Leave acceptance, commits and pushes to the student unless explicitly requested. No live AI is required.

Python 3.12 in the single `dolfinx/lab:v0.10.0` container; kernel Python (vvp).
Exact course pins: `kurz/requirements.txt`. No new dependencies without asking;
never reinstall mpi4py/petsc4py/h5py/gmsh, never legacy dolfin.

DU: `DU1/du1.ipynb` … `DU5/du5.ipynb`; project: `projekt/projekt.ipynb` (+ optional helper .py/data).
Computation, checks, answers and „Použití AI“ stay in the notebook. No separate check suite or CI.
Never alter, remove, skip or loosen supplied checks or tolerances. If one seems wrong, stop and explain.
Float checks use justified rtol/atol; use solve/lstsq, not inv(A) @ b. Watch dtype, copies and residuals.
Verify independently (known result, invariant, library); never claim runs you did not do.
Use np.trapezoid, default_rng, sparse arrays with @, solve_ivp, CubicSpline, object-oriented Matplotlib.
After edits: Restart & Run All, inspect checks and diff. Write generated files to tmp/.
