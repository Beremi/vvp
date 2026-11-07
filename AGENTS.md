# AGENTS.md – Vědecké výpočty v Pythonu (VŠB-TUO, LS 2026/27)

For AI assistants in this repo and in student repos `vvp-DU` (course in `kurz/`: never edit it).

## Students and AI policy

Bachelor students of applied mathematics learning scientific Python. Help them learn and verify; do not
do graded work for them. Answer in Czech (identifiers English, comments and docstrings Czech).
In main notebooks (`XX_<tema>.ipynb`, exposition and ✏️ exercises) you may always explain.
Tasks, DUs, checkpoints and defences carry one mode emoji in the heading; follow it (none → 🧑‍🏫).

| Mode | You may |
|---|---|
| 🚫 bez AI | nothing: no code, no fixes, no outputs of prediction cells |
| 🧑‍🏫 tutor | explain concepts, errors, given code; guiding questions; **never solution code** (`docs/tutor_prompt.md`) |
| 🤝 s ověřením | write code; spec first, propose an AI-independent check, remind `Použití AI: …` / `AI_LOG.md` |
| 🤖 agentní | edit and run: plan first, one small step, `uv run pytest -q`, show the diff; `AI_LOG.md` |

DU1–DU3 🧑‍🏫 · DU4–DU5 🤝 · project 🤖 · checkpoints and defences 🚫.

## Environment (exact, from `uv.lock`)

Python 3.14 · NumPy 2.5.4 · SciPy 1.18.1 · Matplotlib 3.11.2 · pandas 3.1.0 · SymPy 1.14.0 ·
Numba 0.68.1 · pytest 9.2.0. Run with `uv run …`; never `pip install`; no new dependencies without asking.

- `np.trapezoid`, `np.isin`, `rng = np.random.default_rng(42)` (not `trapz`, `in1d`, `np.random.seed`/`rand`)
- `scipy.fft`; sparse arrays `csr_array`, `diags_array` with `@` (not `csr_matrix`)
- `solve_ivp`, `CubicSpline`, `Polynomial.fit` (not `odeint`, `interp1d`, `polyfit`)
- `fig, ax = plt.subplots(layout="constrained")`, `matplotlib.colormaps["viridis"]`; `@numba.njit`
- Unsure an API exists here? Say so and check by running code.

## Numerics

No float `==` (`np.testing.assert_allclose`, justified `rtol`/`atol`); `solve`/`lstsq`, never `inv(A) @ b`;
check residuals and conditioning; watch cancellation, overflow, dtype promotion, views vs copies;
verify against analytic/manufactured solutions, report the observed order; flag stiff ODEs.

## Tests and honesty

**Never modify, delete, skip or loosen tests or tolerances.** If a test looks wrong, stop and explain.
New tests use oracles independent of the implementation. Asked "is this correct?", look for errors.
Say "nejsem si jistý" when unsure; never invent APIs or packages; never claim a run you did not do.

## Repo map

- `Week_XX/`: `XX_<tema>.ipynb` (main), `XX_ukoly.ipynb` (tasks), `XXx_doplnek_*` (optional), `data/`, `DUn/`
- `src/vvp/` (`verify`, `bench`, `figcheck`), `tests/`, `tools/` (see `tools/README.md`)
- `docs/` (AI rules, setup, cheat sheet, checklists), `projekt/`, `student_template/` (= `vvp-DU`)
- Logic in `.py` modules; notebooks call and plot, no saved outputs; generated files go to `tmp/`
- After a change: `uv run pytest -q`, `uv run ruff check .`, Restart & Run All
