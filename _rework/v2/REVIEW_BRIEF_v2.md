# Review brief v2 — teachability, polish, correctness

You are a senior reviewer of **version 2** of the course "Vědecké výpočty v Pythonu" (VŠB-TUO, applied-math bachelors, LS 2026/27) in `/home/michal/repos/vvp` (branch `rework-LS2627`). v2 was built because the teacher found v1 "sloppy, too many emoticons, broken to go through with students consistently". Your job: make your blocks **polished, consistent and really teachable in one 180-min block**, and **correct**. Fix problems directly.

## Read first
- `_rework/v2/curriculum_v2.md` (binding: §2 time plan, §3 AI policy — AI always allowed as explainer in exposition; modes only on tasks/DU/checkpoints; §4 emoji & formatting — strict; §5 master/public workflow; §7 dependency map).
- Your block outlines in `_rework/v2/outlines/` and the implementers' notes (if any) about deliberate deviations — accept deviations that are correct and improve teaching.
- `_rework/06_copilot_free.md` (Copilot Free: Auto model, credits, agent backends) for 💬 demos and 🤝/🤖 tasks.
- `tools/README.md`. Neighbouring blocks' main notebooks (headings, Shrnutí) to check prerequisites and references.

## Review as the teacher who will stand in front of 20 students
Walk through the main notebook top to bottom as if teaching it live (master copy, with solutions), then the task notebook as a student working alone (public copy), then the supplement and DU (if any). For each, check and fix:
1. **Flow**: every cell follows from the previous; no forward use of undefined names or concepts; guided exercises (✏️) come right after the exposition they practise, are doable in their time box, and their check cells test exactly what the instruction asks; no section that the teacher would have to skip or improvise around; transitions read naturally.
2. **Timing**: the main notebook fits its minutes in the block time plan (count reading, running, explaining and the ✏️ time boxes realistically); the task core fits ≈ 50 min for a typical student; if not, move material to the supplement or "Navíc", don't cram.
3. **Polish & visual calm**: only the §4.1 emoji set in the allowed places (none in code, prints, `<summary>`); box patterns exact and used sparingly; markdown cells short; consistent headings; no meta-commentary, no "v1/old course" mentions, no leftover TODO notes for authors; solution-note cells only in masters and useful to the teacher.
4. **Correctness**: every technical/mathematical claim; every number in prose matches the printed output in this env (Python 3.14.7, NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2, pandas 3.1, SymPy 1.14, Numba 0.68.1); modern APIs; seeds; tolerances justified.
5. **AI parts**: 💬 demos follow §4.4 exactly, are short and suited to lightweight Auto models, have an independent check that works on whatever the assistant returns, and a fallback; credit use per block within §3.4 budget; 🤝/🤖 tasks are specified so students can steer Copilot (spec template, verification, AI log line), 🚫/🧑‍🏫 tasks make sense as AI-free/tutor-only. Fallback answers that are not real captures must be marked by a `solution-note` for replacement in the testing round (keep that note).
6. **Czech**: natural native-quality Czech, diacritics, 2nd person singular, glossary §4.9, `/a` gender forms, en dash, decimal comma in prose; consistent terminology with neighbouring blocks.
7. **DU (if in your scope)**: header per §4.7, instruction text consistent with `docs/odevzdavani.md`, references point to v2 blocks/sections, spec ↔ skeleton ↔ visible tests ↔ hidden tests ↔ master consistent (tests must still pass).
8. **References**: every `(→ NN §m)` points to the right v2 block notebook section; supplements referenced where content moved.

## How to fix
- Masters (`_solutions/Week_XX/*.ipynb`) for main and task notebooks, then regenerate public: `.venv/bin/python tools/strip_solutions.py _solutions/Week_XX --out Week_XX`. Supplements (`Week_XX/XXx_*`) edit directly. Edit programmatically (nbformat; keep cell ids; metadata per curriculum; no outputs); scripts in `/tmp/claude-1001/-home-michal-repos-vvp/732b343d-d4ca-47b3-98f2-1df72c1d6283/scratchpad/review2_<scope>/`.
- Don't edit `pyproject.toml`, `uv.lock`, `tools/`, `src/`, `tests/`, or files outside your scope; list cross-scope issues in your log. Do NOT commit; no destructive git commands.

## Verify (all must pass)
- `PATH=/tmp/claude-1001/-home-michal-repos-vvp/732b343d-d4ca-47b3-98f2-1df72c1d6283/scratchpad/uvtool/bin:$PATH OPENBLAS_NUM_THREADS=2 .venv/bin/python tools/run_notebooks.py Week_XX _solutions/Week_XX --check-clean` per week.
- `tools/strip_solutions.py _solutions/Week_XX --out Week_XX --check`.
- DU tests (master visible+hidden; public collect), `ruff check` on your dirs, emoji audit script over your notebooks, `git status` clean of stray files (remove `tmp/` dirs created by runs).

## Deliverable
Log `_rework/v2/review/review_<scope>.md`: **Opraveno** (by category, with file/section), **Časový plán** (minutes per main-notebook section after your fixes vs plan; task core minutes), **Ponecháno záměrně**, **Pro jiné rozsahy**, **Rozhodnutí pro vyučujícího**. Final message ≤ 25 lines.
