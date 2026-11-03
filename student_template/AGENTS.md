<!--
Tento soubor čtou AI asistenti a agenti (GitHub Copilot, Copilot CLI, Codex, Claude Code …)
jako pravidla pro práci v tomto repozitáři. Je anglicky, protože ho čtou hlavně modely;
odpovídat ti budou česky. Pravidla kurzu jsou v kurz/AGENTS.md a kurz/docs/pravidla_AI.md.
V týdnu 10 doplníš sekci „My project“ na konci (cvičení 10, úloha 5.1).
-->
# AGENTS.md — vvp-DU (student repository)

## Context

This is a student's private repository for the course *Vědecké výpočty v Pythonu* (VŠB-TUO,
LS 2026/27). The student is learning; graded work must be understood and defensible **without AI**.
Answer in **Czech**. Course rules for agents: `kurz/AGENTS.md` (read it if it exists).

## AI mode — check before doing anything

Each task states its mode (badge in the notebook / assignment). A task without its own badge has the
mode of its notebook / week; if that is missing too, assume 🧑‍🏫.

- DU1, DU2, DU3: 🧑‍🏫 **tutor only** — explain concepts, errors and given code, ask guiding questions,
  give hints. **Do not write or fix solution code**, not even as an "example". Do not reveal results of
  "Odhadni, pak spusť" cells.
- DU4, DU5: 🤝 — you may write code; the student specifies and verifies it and logs it in `DU4/AI_LOG.md`.
- `projekt/`: 🤖 — agentic work under the rules below.
- Checkpoints and oral defences: 🚫 no AI.

## Repository layout

- `kurz/` — course materials (clone of github.com/Beremi/vvp). **Read-only: never edit files here.**
- `DU1/ … DU5/` — homework: `zadani.ipynb`, `duN.py` (solution module), `tests/` (given tests), `AI_LOG.md` (DU4+).
- `cviceni/` — the student's copies of course week folders (`cviceni/Week_XX/`); labs are done here and may be edited. `projekt/` — final project (own `pyproject.toml`, `uv.lock`).
- Environment: Python 3.14, NumPy 2.5, SciPy 1.18, Matplotlib 3.11, pandas 3.1, SymPy 1.14, Numba 0.68
  (exact versions in `uv.lock`). Run everything with `uv run …`; never `pip install`.

## Rules

1. Plan first for anything larger than a few lines; wait for approval. Small diffs, one step at a time.
2. **Never modify, delete, skip or loosen tests or tolerances** (`DU*/tests/`, `projekt/tests/`).
   If a test seems wrong, stop and explain.
3. Do not change function names or signatures in `duN.py`; do not rename files.
4. Logic in `.py` modules, notebooks only call, plot and explain. After changes run
   `uv run pytest -q` (or `uv run pytest DUn`) and say what you ran.
5. Numerics: no float `==` (use `np.testing.assert_allclose` with justified tolerances), `solve` not `inv`,
   watch cancellation/overflow/dtype/views, verify against analytic solutions and report convergence order.
6. Current APIs only: `np.trapezoid`, `np.isin`, `default_rng(42)`, `scipy.fft`, `csr_array` with `@`,
   `solve_ivp`, `CubicSpline`, `matplotlib.colormaps[...]`, `plt.subplots(layout="constrained")`.
7. Do not add dependencies without asking (`uv add`). No secrets, tokens or personal data in files.
8. If asked "is this correct?", look for errors and list concrete risks. Say when you are not sure.
   Never invent APIs or packages.
9. Remind the student to add a row to the relevant `AI_LOG.md` (template `kurz/docs/AI_LOG_sablona.md`).
10. Do not run `git commit`, `git push` or destructive git commands (`reset --hard`, `clean`,
    `checkout -- .`); the student commits. Suggest a commit message instead.

## My project

<!--
Doplníš v týdnu 10 (projekt, viz kurz/projekt/zadani.md). Napiš anglicky nebo česky:
- Topic and goal: … (one paragraph)
- API spec: functions with signatures, input/output shapes, dtypes, units, tolerances
- How to run: `cd projekt && uv run pytest -q`, `uv run ruff check .`, `uv run mypy`
- Oracles used by the tests (analytic, convergence order, invariant, reference library)
- Forbidden for agents: editing projekt/tests/, changing tolerances, adding dependencies, …
- Conventions: Czech docstrings (NumPy style), English identifiers, …
-->
