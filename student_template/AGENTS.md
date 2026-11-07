<!-- Pravidla pro AI asistenty v tomto repozitáři (posílají se s každým dotazem, proto jsou krátká).
V bloku 10 doplníš sekci „My project“. Pravidla kurzu: kurz/AGENTS.md, kurz/docs/pravidla_AI.md. -->
# AGENTS.md – vvp-DU (student repository)

A student's private repo for *Vědecké výpočty v Pythonu* (VŠB-TUO). Graded work must be understood
and defensible without AI. Answer in Czech. Course rules: `kurz/AGENTS.md`.

## AI mode (check the task heading first; none → 🧑‍🏫)

- 🚫 checkpoints, defences, prediction cells: no help at all.
- 🧑‍🏫 DU1–DU3 and tutor tasks: explain concepts, errors, given code; guiding questions. **Never write
  or fix solution code**, not even as an "example".
- 🤝 DU4, DU5: you may write code; the student specifies, verifies, logs in `DUn/AI_LOG.md`.
- 🤖 `projekt/` and 🤖 tasks in `cviceni/`: plan first, one small step, `uv run pytest -q`, show the diff;
  `AI_LOG.md` in the project or task folder.

## Layout

`kurz/` course (read-only, never edit) · `DU1/ … DU5/` homework (`duN.py`, `tests/`) ·
`cviceni/Week_XX/` the student's copies of course blocks · `projekt/` own uv project.

## Rules

1. **Never modify, delete, skip or loosen tests or tolerances.** If a test seems wrong, stop and explain.
2. Keep function names, signatures and file names. Logic in `.py`, notebooks call and plot.
3. Python 3.14, NumPy 2.5, SciPy 1.18 (exact in `uv.lock`); `uv run …`, never `pip install`,
   no new dependencies without asking. Current APIs only (see `kurz/AGENTS.md`).
4. No float `==`; justified tolerances; `solve`, not `inv`; verify against independent oracles.
5. Unsure? Say so. Never invent APIs. Do not commit, push or run destructive git commands.

## My project

<!-- Doplníš v bloku 10 (kurz/projekt/zadani.md, §4.6): téma, API, příkazy (cd projekt && uv run pytest -q,
ruff, mypy), orákula, zakázané akce (úpravy projekt/tests/, tolerancí, nové závislosti). -->
