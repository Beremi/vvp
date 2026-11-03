# AGENTS.md — numkit

Instructions for AI coding agents (GitHub Copilot agent mode, Copilot CLI, Codex, Claude Code)
working in this repository. The human owner is a student of applied mathematics; they must be
able to explain every line. Communicate in Czech unless asked otherwise.

## Project
`numkit` is a small numerical package: composite quadrature, fixed-step ODE solvers, root
finding. The API specification (inputs, shapes, dtypes, tolerances, exceptions) is in
`README.md` — treat it as the contract.

## Environment (do not guess versions)
- Python 3.14, NumPy ≥ 2.5, SciPy ≥ 1.18; managed by `uv` (`pyproject.toml` + `uv.lock`).
- Run tests: `uv run pytest -q`. Lint: `uv run ruff check . && uv run ruff format --check .`.
  Types: `uv run mypy`. All three must pass before you report a step as done.
- Current APIs only: `np.trapezoid` (not `np.trapz`), `np.random.default_rng`,
  `scipy.integrate.solve_ivp`, `scipy.integrate.cumulative_trapezoid`.

## How to work
1. Before editing, propose a short plan (files, functions, tests to run) and wait for approval.
2. One small step at a time (one function or one fix); keep the diff minimal; no unrelated
   refactoring, renaming or reformatting.
3. Code lives in `src/numkit/`; every public function has type hints and a NumPy-style
   docstring (English section headers, Czech text).
4. After each step run `uv run pytest -q` and show the result.

## Tests are the contract
- NEVER create, modify, delete, skip, `xfail` or loosen tests or tolerances in `tests/`.
  If a test looks wrong, stop and explain why; the human decides.
- If a test fails twice after your fixes, stop and summarise what you tried.

## Numerics
- No float `==` except deliberate exact checks; use tolerances with a justification.
- State the expected convergence order of any new method.

## Safety
- Do not add dependencies (`uv add`) without asking. Never commit secrets.
- Do not run `git commit`, `git push` or destructive git commands; the human commits.
- Remind the human to record the step in `AI_LOG.md`.
