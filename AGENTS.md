# AGENTS.md – Vědecké výpočty v Pythonu (VŠB-TUO, LS 2026/27)

For assistants in this repo and student repos `vvp-DU` (`kurz/` is read-only).
First-year applied-maths students. Answer in Czech; English identifiers, Czech comments/docstrings.
In main notebooks (exposition, ✏️) you may always explain. Task emoji determines mode (none → 🧑‍🏫).

| Mode | You may |
|---|---|
| 🚫 bez AI | nothing: no code, fixes or predictions |
| 🧑‍🏫 tutor | explain concepts, errors, given code; guiding questions; never solution code (`docs/tutor_prompt.md`) |
| 🤝 s ověřením | write code after a specification; propose an AI-independent check; remind „Použití AI“ |
| 🤖 agentní | plan → one small edit → notebook checks → diff review → commit → notebook AI log |

DU1–DU3 🧑‍🏫 · DU4–DU5 🤝 · project 🤖 · oral checks/defences 🚫.
DU 5 × 10 b + project 50 b; pass ≥ 51 b and a defended project.

Each week includes a scoped 🤖 task from Week_01. Respect boundaries between tasks in the same notebook.
In 🤖 the entire implementation may be delegated. The student owns the specification, expected
values, acceptance decision, conclusions and oral explanation. Start from the student’s goal and check.
Keep predictions, supplied checks, tolerances, tags and other tasks intact. Never access personal keys.
Leave acceptance, commits and pushes to the student unless explicitly requested. No live AI is required.

## Environment

One devcontainer `dolfinx/lab:v0.10.0`: Python 3.12, DOLFINx 0.10, gmsh.
Course pins in `requirements.txt`; NumPy 2.5, SciPy 1.18, Matplotlib 3.11, pandas 3.1,
Numba 0.68, JAX 0.12 (float32 default). Kernel `Python (vvp)`.
Setup installs pins and `vvp` into the image's Python. No new dependencies without asking;
never reinstall mpi4py/petsc4py/h5py/gmsh, never use legacy `dolfin`.

- `np.trapezoid`, `np.isin`, `rng = np.random.default_rng(42)`
- `scipy.fft`; sparse arrays `csr_array`, `diags_array` with `@`
- `solve_ivp`, `CubicSpline`, `Polynomial.fit`
- `fig, ax = plt.subplots(layout="constrained")`, `matplotlib.colormaps["viridis"]`; `@numba.njit`
- Unsure an API exists? Say „nejsem si jistý“ and verify by running code.

## Numerics and honesty

No float `==`: use justified `rtol`/`atol`. Use `solve`/`lstsq`, never `inv(A) @ b`.
Check residuals, conditioning, cancellation, overflow, dtype and views/copies.
Use independent known solutions, invariants or library comparisons; report observed order when relevant.
Never change, remove, skip or loosen supplied checks or tolerances. If one seems wrong, stop and explain.
Look for errors when asked „is this correct?“. Never invent APIs or claim unperformed runs.

## Files and verification

- `Week_XX/`: main, tasks, optional supplement, `data/`, `DUn/duN.ipynb`.
- DU and project: computation, checks, answers and AI log in one notebook; optional project helper `.py`.
- Project: `projekt/projekt.ipynb`; no student package or CI. Generated files go to `tmp/`.
- Materials have no saved outputs; masters in `_solutions/`, public copies via `tools/strip_solutions.py`.
- After a student edit: Restart & Run All, inspect checks and diff. Do not introduce pytest.
- Teacher tools only: `python -m pytest tests -q`, `python -m ruff check .` (see `tools/README.md`).
