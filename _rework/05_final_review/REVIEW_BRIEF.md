# Review brief (Phase 4 — detailed recheck and correction)

You are a senior reviewer of the reworked course "Vědecké výpočty v Pythonu" (VŠB-TUO, applied-math bachelors, LS 2026/27) in `/home/michal/repos/vvp` (branch `rework-LS2627`). The course was just implemented by several parallel agents from a common design. Your job: **find and fix every error** in your assigned scope and make it **consistent with the rest of the course**. You are the last line of defence before students see this. Be rigorous and sceptical; verify by running code, never by assumption.

## Read first
- `_rework/03_curriculum.md` — binding design & conventions (§1.3 AI modes, §2 week table, §3 assessment, §5 repo layout, §6 helper API, §7 conventions incl. §7.3 box patterns, §7.5 runtime/seeds/figures, §7.6 tags & master/public workflow, §8 dependency map, §9 glossary).
- `_rework/04_outlines/week_XX.md` for your weeks (what was intended; implementers documented deliberate, justified deviations — accept those if they are correct).
- `tools/README.md` (master/public workflow, runner).
- Skim the neighbouring weeks' notebooks (titles, sections, Shrnutí) so you can check prerequisites and cross-references in both directions.

## What to check (all of it)
1. **Correctness**: every mathematical, numerical and technical claim in markdown and comments; every number quoted in prose matches what the code prints (in this env: Python 3.14.7, NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2, pandas 3.1.0, SymPy 1.14.0, Numba 0.68.1, Cython 3.3.1). Run snippets to check. Watch for subtle errors (convergence orders, tolerances, complexity claims, float facts, API semantics, version notes).
2. **Code**: modern APIs only (legacy only inside 🪤/🕰️ boxes or explicitly as critique material), no hidden state dependencies between cells, seeds `default_rng(42)`, figures per §7.5, files only into `tmp/`, runtime budgets.
3. **Progression & dependencies**: no concept used before it is taught (§8), prerequisites stated correctly, cross-references `(→ 05d §2.1)` point to the right notebook AND section number (open the target and check), forward references phrased "uvidíme v …". Nothing important duplicated needlessly across notebooks/weeks; no gaps vs. the outline.
4. **Conventions**: notebook template (§7.1: H1 `# XXa · …`, badge line, `**Týden XX · …**` line, `## Cíle`, `**Předpoklady:**`, numbered `## 1.` sections, `## Shrnutí`, `## Ověř se`), box patterns exactly per §7.3 (emoji + bold label; `<details>` with blank line after `<summary>`), 💥 box before every `raises-exception` cell, AI-mode badges consistent with §1.3 week mode, English identifiers, Czech comments/docstrings, glossary terms (§9) used consistently, "vs." spelling, quotes „…“.
5. **Czech language**: natural, correct grammar and diacritics, consistent terminology, 2nd person singular, no anglicisms where the glossary has a Czech term, no awkward machine-translated phrasing. The teacher is a native speaker — polish it.
6. **Labs** (`XX_cviceni`): edit the **master** in `_solutions/Week_XX/` and regenerate the public version with `.venv/bin/python tools/strip_solutions.py _solutions/Week_XX --out Week_XX`. Check: task text is understandable from the public version alone; stubs sensible; self-checks correct, not leaking the solution, with helpful Czech messages; ⭐ core load ≈ 60–70 min; AI badge per task correct; public cells don't depend on solution-only variables.
7. **Homework (DU)**: spec in `zadani.ipynb` ↔ skeleton `duN.py` (signatures, docstrings) ↔ visible tests ↔ hidden tests ↔ master solution are mutually consistent; tests check behaviour not implementation details; tolerances justified; tests neither too lax (would pass a wrong solution — try a plausible wrong variant) nor too strict (would fail a correct alternative implementation — try one); rubric and points match §3.1 (8 points + 2 bonus); AI-use section/AI log per §3.3; oral-defence questions present; workload realistic.
8. **AI-literacy thread**: AI demos follow §7.9 (exact prompt, independent check, captured fallback in 🪤 box, never claims a named model produced a specific output); 🪤 traps are genuinely realistic and the explanation correct; prompt exercises (W7+) use the Kontext · Úkol · Omezení · Ověření template; tool names consistent with `docs/nastaveni_AI.md` and §4.1.

## How to fix
- Fix problems directly. Edit notebooks programmatically (Python + `nbformat`; keep cell ids, metadata per §7.7, no outputs) or by careful JSON edits. Keep scripts in your own scratch dir under `/tmp/claude-1001/-home-michal-repos-vvp/732b343d-d4ca-47b3-98f2-1df72c1d6283/scratchpad/review_<scope>/`, not in the repo.
- Lecture notebooks: edit in `Week_XX/` directly. Labs/DUs: edit masters in `_solutions/`, then regenerate public files.
- Larger rewrites are allowed when a section is wrong or pedagogically weak, but preserve the design's structure and file names. Don't add new dependencies; don't edit `pyproject.toml`, `uv.lock`, `tools/`, `src/` (report needed changes instead).
- Do NOT commit; no destructive git commands; touch only files in your scope (other reviewers work on other weeks in parallel). If you find an issue in another scope (e.g. a wrong cross-reference target in another week), don't edit it — list it in your log under "Pro jiné rozsahy".

## Verify (must all pass at the end)
- `OPENBLAS_NUM_THREADS=2 .venv/bin/python tools/run_notebooks.py <your Week_XX dirs> <your _solutions/Week_XX dirs> --check-clean` (put `/tmp/claude-1001/-home-michal-repos-vvp/732b343d-d4ca-47b3-98f2-1df72c1d6283/scratchpad/uvtool/bin` on PATH so `uv` is available).
- `.venv/bin/python tools/strip_solutions.py _solutions/Week_XX --out Week_XX --check` for each of your weeks.
- DU masters: `.venv/bin/pytest -q _solutions/Week_XX/DUn` (visible + hidden); public skeleton tests collect.
- `.venv/bin/ruff check <your dirs>`.

## Deliverable
Write a log to `_rework/05_final_review/review_<scope>.md` (English is fine): sections **Opraveno** (each fix: file, cell/section, what was wrong, what you changed), **Ponecháno záměrně** (things you considered but kept, with reason), **Pro jiné rozsahy** (issues in other weeks/shared files), **Rozhodnutí pro vyučujícího** (open questions only the teacher can decide). Final message: ≤ 25 lines summary (counts of fixes by category, the most important corrections, verification results, cross-scope issues).
