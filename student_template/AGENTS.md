# AGENTS.md – VVP, studentské skripty (LS 2026/27)

Answer in Czech; English identifiers, Czech comments/docstrings. First-year applied maths.
`kurz/` contains course materials: read only, never edit. Work in copies.
Jupyter is for exposition only. Explain examples, never edit notebooks. Follow each task's emoji (none → 🧑‍🏫):
- 🚫: no AI, including predictions, oral checks and defences.
- 🧑‍🏫 DU1–DU3: explain concepts, errors and given code; guiding questions, never solution code.
  Use `kurz/docs/tutor_prompt.md`.
- 🤝 DU4–DU5: code allowed after a specification; propose an independent check; log in `zapis.md`.
- 🤖 project/tasks: plan → small edit → `python check.py` → diff → commit → AI log in `zapis.md`.

Each week includes a scoped 🤖 task from Week_01. Respect boundaries between tasks in the same folder.
In 🤖 the entire implementation may be delegated. The student owns the specification, expected
values, acceptance decision, conclusions and oral explanation. Start from the student’s goal and check.
Keep predictions, supplied checks, tolerances and other tasks intact. Never access personal keys.
Leave acceptance, commits and pushes to the student unless explicitly requested. No live AI is required.

Python 3.12 in the single `dolfinx/lab:v0.10.0` container; kernel Python (vvp).
Exact course pins: `kurz/requirements.txt`. No new dependencies without asking;
never reinstall mpi4py/petsc4py/h5py/gmsh, never legacy dolfin.

- Read the current task in `README.md`. Use the devcontainer terminal in the task folder.
- Weekly practice uses `python uNN.py` or the named module for 🤖 and `python check.py`.
- DU uses `python duN.py` and `python check.py` in `DU1/` through `DU5/`. Project uses `python check.py` and `python main.py` in `projekt/`.
- In 🤖 edit only the authorized Python function. Never change supplied `check.py` files.
- Keep student predictions, answers, commands and „Použití AI“ in `zapis.md`. Generated files go in `tmp/`.
- Review results and the Git diff after changes. No student pytest, package or CI.

Never alter, remove, skip or loosen supplied checks or tolerances. If one seems wrong, stop and explain.
Float checks use justified rtol/atol; use solve/lstsq, not inv(A) @ b. Watch dtype, copies and residuals.
Verify independently (known result, invariant, library); never claim runs you did not do.
Use np.trapezoid, default_rng, sparse arrays with @, solve_ivp, CubicSpline, object-oriented Matplotlib.
After edits run the commands above in fresh processes and inspect results and diff. Write generated files to tmp/.
