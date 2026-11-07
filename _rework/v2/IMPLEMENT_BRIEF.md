# Implementation brief v2 (all work packages)

You are one of 8 parallel implementer agents building **version 2** of the course "Vědecké výpočty v Pythonu" in `/home/michal/repos/vvp` (branch `rework-LS2627`).

## Read first
- `_rework/v2/curriculum_v2.md` — binding design and conventions (§2 time plan, §3 AI policy, **§4 emoji & formatting — exact and strict**, §5 layout & master/public workflow, §7 dependency map, §8 your work package).
- Your block outline(s) in `_rework/v2/outlines/`.
- `tools/README.md` (master → public workflow, runner).
- `_rework/06_copilot_free.md` if your block has 💬 demos or 🤝/🤖 tasks (Copilot Free facts: Auto model, credits, agent backends).

## Why v2 exists (teacher's feedback — keep it in mind on every cell)
v1 was "sloppy, lots of emoticons, broken to go through with students consistently". v2 must be **polished and teachable in one 180-min block per week**: one main notebook the teacher walks through in order (exposition ↔ ✏️ guided exercises ↔ occasional 💬 live Copilot demo), one task notebook for independent work, optional supplement. **Exposition never forbids AI.** Use only the emoji set of §4.1 — nothing else anywhere (also not in `<summary>`, code or prints). Calm, clean, consistent formatting; short markdown cells; no clutter, no meta-commentary, no references to "the old course/v1".

## v1 sources (content is verified — reuse it, condense it, polish it)
- v1 notebooks were removed from the working tree. Read them from git: `git show c3583ab:Week_05/05a_ndarray_a_dtype.ipynb` (list: `git ls-tree -r c3583ab --name-only | grep ipynb`). Convert for reading: `git show c3583ab:PATH > /tmp/x.ipynb && jupyter nbconvert --to markdown --stdout /tmp/x.ipynb`.
- v1 **masters with solutions** (lab solutions, teacher notes) are in a read-only snapshot: `/tmp/claude-1001/-home-michal-repos-vvp/732b343d-d4ca-47b3-98f2-1df72c1d6283/scratchpad/v1_solutions/Week_XX/`.
- v1 review/audit logs with verified facts and decisions: `_rework/05_final_review/*.md`.
- Kept files are already in their v2 places (DU folders, data, supporting dirs; `Week_11/{workload.py,c/,tests_11/}`, `Week_09/data/{aku.csv,senzory.csv,generate_senzory.py,README.md}`). Week_12/Week_13 are empty (WP0 writes their README).

## Workflow
- Main notebook AND task notebook are written as **masters** in `_solutions/Week_XX/` (solutions between `# --- ŘEŠENÍ ---` / `# --- KONEC ŘEŠENÍ ---`, check cells tagged `needs-solution`, teacher notes as markdown cells tagged `solution-note`), then generated: `.venv/bin/python tools/strip_solutions.py _solutions/Week_XX --out Week_XX`. Supplements (`XXx_doplnek_*`) are written directly in `Week_XX/` (no master). Masters need copies of supporting dirs/data they use (the tool copies non-notebook files from masters to public — keep both in sync; DU folders already have this setup).
- Author notebooks programmatically (Python + `nbformat`, scripts in your own scratch dir `/tmp/claude-1001/-home-michal-repos-vvp/732b343d-d4ca-47b3-98f2-1df72c1d6283/scratchpad/v2_<wp>/`, not in the repo). nbformat 4.5 with cell ids; metadata: kernelspec `{"name": "python3", "display_name": "Python (vvp .venv)", "language": "python"}`, language_info `{"name": "python"}`; no outputs.
- Czech: full diacritics, 2nd person singular, natural native-quality Czech (§4.8), glossary §4.9. Code identifiers English; comments/docstrings Czech.
- Every number quoted in prose must match what the code prints in this env (Python 3.14.7, NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2, pandas 3.1, SymPy 1.14, Numba 0.68.1). Run and check.
- Time realism: the main notebook must fit its minutes in the block time plan when taught (count reading + running + guided exercise time); the task core must fit ~50 min. If content doesn't fit, move it to the supplement, don't cram.
- 💬 demos: exact format §4.4 (prompt, expected behaviour, independent check cell, captured fallback in `<details>`), designed for Copilot Free (Auto, short prompts, ≤ 3 per block). Never claim a specific named model produced the captured output.
- Do NOT commit; no destructive git commands; touch only files in your scope (other WPs work in parallel). Do not edit `pyproject.toml`, `uv.lock`, `tools/`, `src/`, `tests/` — report needed changes.

## Verify before finishing
- `PATH=/tmp/claude-1001/-home-michal-repos-vvp/732b343d-d4ca-47b3-98f2-1df72c1d6283/scratchpad/uvtool/bin:$PATH OPENBLAS_NUM_THREADS=2 .venv/bin/python tools/run_notebooks.py Week_XX _solutions/Week_XX --check-clean` for each of your weeks (masters, public, supplements all run).
- `.venv/bin/python tools/strip_solutions.py _solutions/Week_XX --out Week_XX --check`.
- DU masters (if your weeks have DUs): `cd _solutions/Week_XX/DUn && ../../../.venv/bin/pytest -q`; public tests collect.
- `.venv/bin/ruff check Week_XX _solutions/Week_XX`.
- Emoji audit: a script that lists every emoji in markdown/code of your notebooks; only the §4.1 set may appear, in the allowed places.
- `git status --short Week_XX` — no stray files (no `tmp/` contents, no build artefacts).

## Final message (≤ 25 lines)
Files created/deleted, minutes estimate per main-notebook part vs time plan, verification results, deviations from the outline and why, needed shared changes, open issues.
