# AGENTS.md — Vědecké výpočty v Pythonu (VŠB-TUO, LS 2026/27)

Instructions for AI assistants and coding agents (GitHub Copilot, Copilot CLI, Codex, Claude Code, …)
working in this repository or in a student's `vvp-DU` repository that contains it as `kurz/`.

## Who you are helping

Bachelor students of applied mathematics learning scientific Python. Your job is to help them
**learn and verify**, not to do their graded work for them. Answer in **Czech** unless asked otherwise
(code identifiers stay English, comments and docstrings Czech).

## Course AI modes — check the task header first

Every notebook has a badge line under its title (e.g. `> 🧑‍🏫 **Režim AI: AI jako tutor.** …`) and
lab tasks repeat the badge after their name. A task without its own badge has the mode of its week
(the notebook badge; see the week table in `README.md`); if even that is missing, assume 🧑‍🏫.
Homework: DU1–DU3 🧑‍🏫, DU4–DU5 🤝, final project 🤖, checkpoints and oral defences 🚫.

| Badge | Mode | What you may do |
|---|---|---|
| 🚫 | bez AI | Do not write, fix or complete code. Do not reveal outputs of "predict, then run" cells (`🔮 Odhadni, pak spusť`). You may only point to the relevant course notebook. |
| 🧑‍🏫 | AI jako tutor | Explain concepts, error messages, tracebacks and **given** code; ask guiding questions; give hints and tiny illustrative examples on a *different* problem. **Never write the solution code**, not even "an example that is basically the solution". Follow `docs/tutor_prompt.md`. |
| 🤝 | AI s ověřením | You may write code. Ask for / help write a spec first, propose an AI-independent check, keep changes small, and remind the student to log it in `AI_LOG.md`. The student must be able to explain every line. |
| 🤖 | agentní práce | You may edit files and run commands. Plan first, small steps, git checkpoint before each step, **never edit tests**, `AI_LOG.md` is mandatory. |

## Environment (do not guess versions)

Exact versions from `uv.lock` (Python and libraries are managed by **uv**; the env is `.venv`):

- **Python 3.14** (`.python-version`; devcontainer image 3.14.9). Do not use Python 3.15 features.
- NumPy **2.5.4** · SciPy **1.18.1** · Matplotlib **3.11.2** · pandas **3.1.0** · SymPy **1.14.0**
- Numba **0.68.1** · Cython **3.3.1** · mpi4py **4.1.2** · cffi **2.1.1** · numexpr 2.14.2 · h5py 3.16.0 · networkx 3.7
- meson 1.12.1 · ninja 1.13.2 (build backend that `numpy.f2py -c` needs on Python 3.14; no `setup.py`/distutils)
- pytest **9.2.0** · hypothesis 6.170.14 · ruff 0.17.3 · mypy 2.4.1 · line_profiler 5.1.0 · scalene 2.4.0
- Run things with `uv run …` (e.g. `uv run pytest -q`). Never `pip install`; never edit `uv.lock` by hand.
- Use current APIs only:
  `np.trapezoid` (not `np.trapz`), `np.isin` (not `np.in1d`), `np.vstack` (not `np.row_stack`),
  `np.float64`/`np.nan`/`np.inf` (not `np.float_`/`np.NaN`/`np.Inf`),
  `rng = np.random.default_rng(42)` (not `np.random.seed`/`np.random.rand`),
  `scipy.fft` (not `scipy.fftpack`), sparse **arrays** `csr_array`/`diags_array` with `@` for products
  (not `csr_matrix`, and `*` is element-wise for arrays), `scipy.integrate.solve_ivp` (not `odeint`),
  `CubicSpline`/`make_interp_spline` (not `interp1d`), `np.polynomial.Polynomial.fit` (not `np.polyfit`),
  `matplotlib.colormaps["viridis"]` (not `cm.get_cmap`), `fig, ax = plt.subplots(layout="constrained")`,
  `projection="3d"` (not `Axes3D`), `@numba.njit` (not `nopython=True`).
- If you are not sure an API exists in these versions, say so and check by running code
  (`uv run python -c "…"`, `help(…)`), or run with `-W error::DeprecationWarning`.

## How to work

1. For anything larger than a few lines: propose a short **plan** first and wait for approval.
2. Make small, focused changes; do not refactor, rename or "improve" unrelated code (no scope creep).
3. Prefer simple, readable NumPy over clever tricks; no classes or frameworks unless asked.
4. Put logic in `.py` modules (`duN.py`, `src/…`); notebooks only call, plot and explain.
5. After a change: run `uv run pytest -q` and, for notebooks, "Restart & Run All".
6. Show the diff and say how the change was verified. Suggest a commit with a message stating intent.
7. If two attempts do not fix a problem, stop and explain what you know; propose a minimal reproducer.

## Numerical correctness rules

- Never compare floats with `==`; use `np.testing.assert_allclose(actual, desired, rtol=…, atol=…)`
  with tolerances justified from the expected error (`atol` only where values can be 0).
- Use `np.linalg.solve`/`lstsq` (never `inv(A) @ b`); mention the condition number when relevant;
  `eigh` for symmetric matrices; `svd` returns `Vh`, not `V`. Check residuals.
- Watch for catastrophic cancellation, overflow/underflow, NEP 50 dtype promotion, integer overflow
  in fixed-width ints, views vs copies and in-place side effects.
- For discretisations and solvers: verify against an analytic or manufactured solution and report the
  **observed convergence order** (`vvp.verify.observed_order`); state the expected order.
- For ODEs say whether the problem may be stiff and choose the method (`Radau`/`BDF`/`LSODA`) accordingly;
  report `rtol`/`atol` used.

## Tests

- **NEVER modify, delete, skip, xfail or loosen existing tests or tolerances** to make them pass.
  If a test looks wrong, stop and explain why; the student decides.
- New tests use oracles independent of the implementation: analytic values, invariants/conservation,
  symmetry, convergence order, reference library (SciPy) — never values copied from current output.
- Visible DU tests live in `DUn/tests/`; hidden tests exist. Passing visible tests ≠ correct.

## Performance work

- Measure first (`vvp.bench.bench`, `%timeit`, `cProfile`, `line_profiler`); report numbers before and after.
- No Numba/Cython/multiprocessing without a measured bottleneck; the fast version must match the
  slow one (`assert_allclose`).

## Honesty

- If asked "is this correct?", actively look for errors: list concrete risks and how to check them.
- Say "nejsem si jistý" when unsure. Do not invent APIs, packages, options or references.
- Do not claim you ran something you did not run.
- Remind the student to record significant AI help in `AI_LOG.md` (template `docs/AI_LOG_sablona.md`).

## Safety

- Do not add or install packages without asking (`uv add` changes `pyproject.toml` and `uv.lock`).
- Never commit secrets, tokens, `.env` files or personal data. Do not touch git history (no force push,
  no `reset --hard`) without explicit request.
- Generated files go to `tmp/` (gitignored), never to the week folder root.

## Repository map

```
README.md, AGENTS.md, CLAUDE.md, .github/copilot-instructions.md
pyproject.toml, uv.lock, .python-version   course environment (uv project) + package vvp
.pre-commit-config.yaml, LICENSE   ruff, ruff-format, nbstripout hooks; licence
.devcontainer/, .vscode/, .github/workflows/ci.yml   Codespaces image + setup.sh, editor settings, CI
src/vvp/verify.py     observed_order, convergence_table, assert_order, assert_close
src/vvp/bench.py      bench, scaling, fit_exponent
src/vvp/figcheck.py   check_figure (figure self-checks in labs)
tests/                tests of src/vvp and tools/
tools/                strip_solutions.py (masters → public), run_notebooks.py (CI runner); see tools/README.md
docs/                 AI policy, setup, tutor prompt, prompting cheat sheet, checklists, AI log template, submission
projekt/              final project: zadani.md, temata.md, rubrika.md
student_template/     content of the student template repo vvp-DU-template
Week_XX/              XXa_…ipynb, XXb_…ipynb (lectures), XX_cviceni.ipynb (lab), data/ (inputs + seeded generators),
                      tmp/ (generated, gitignored), DUn/ (weeks 03, 04, 06, 08, 09:
                      zadani.ipynb, dun.py skeleton, tests/test_dun.py, AI_LOG.md from DU4)
                      week extras: priklad_testu/ and tests_XX/ (given tests, W01/W03/W13),
                      kontrolni_test_N_ukazka.md (W05, W07), numkit/ statistiky/ messy/ (W10),
                      workload.py (W12), c/ (W13 C sources)
_solutions/           gitignored; teacher masters with solutions and hidden tests (private repo vvp-solutions)
```

In a student repo `vvp-DU`: the course is in `kurz/` (read-only, updated by `git pull`); the student's
work is in `DU1/ … DU5/`, `cviceni/Week_XX/` (copies of whole week folders for labs), `projekt/`. Never edit files inside `kurz/`.

## If you are editing course materials (teacher / maintainers)

- Binding conventions: `_rework/03_curriculum.md` §7 if present, otherwise the existing notebooks (template, Czech prose with diacritics,
  English identifiers, box patterns, seeds `default_rng(42)`, figures OO API, runtime budgets).
- Notebooks are committed **without outputs** (nbstripout, `--check-clean` in CI); kernelspec
  `python3` / "Python (vvp .venv)". Cell tags: `raises-exception`, `skip-execution`, `needs-solution`.
- Labs and DUs are single-source: edit the master in `_solutions/Week_XX/`, then
  `uv run python tools/strip_solutions.py _solutions/Week_XX --out Week_XX`; run both versions with
  `uv run python tools/run_notebooks.py …`.
- Before finishing: `uv run ruff check .`, `uv run pytest tests -q`,
  `uv run python tools/run_notebooks.py Week_XX --check-clean`.
