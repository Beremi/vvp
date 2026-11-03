# Course-wide consistency audit (Phase 4b)

Scope: whole repo except `pyproject.toml`, `uv.lock`, `tools/`, `src/`. Labs/DUs edited in `_solutions/`, public files
regenerated with `tools/strip_solutions.py`. Lecture notebooks edited directly. All edits were scripted (nbformat; ids,
metadata and tags preserved). Audit scripts are in the session scratchpad (`audit/*.py`), not in the repo.

## Opraveno

### 1. Cross-references (all notebooks + md)
- Extracted 412 `(→ …)` references (notebook, `§n.m`, `Týden NN`, `DUn`, and multi-target forms like `(→ 02b §5, 03b §7)`),
  plus bare `XXy §n` mentions and `docs/*.md §n`. All resolve to existing notebooks/headings: **0 broken**.
- Forward references rephrased as "uvidíme v …" (6): 10c→10d, 10d→týden 12, 11a→11c, 12b→13a, 12d→13a,
  `_solutions/Week_12/12_cviceni` (solution text) →13a.
- Week mentions in prose unified to `v týdnu 7` (lowercase, no leading zero; `(→ Týden 07)` and the
  `**Týden 07 · …**` header keep two digits): 03a, 03b, 05a, 05b, 05d, 06a, 06b, 06c, 08d; labs 05, 06, 07, 08; DU3, DU4;
  `kontrolni_test_1_ukazka.md`, `kontrolni_test_2_ukazka.md` (17 files).
- Arrow lists unified `(→ a, b)` instead of `(→ a, → b)`: 07 lab, 11a, 11b, 11c; Předpoklady of 12e/12f now name the
  content with an arrow ("měření, model nákladů … (→ 12a–12d)").

### 2. Notebook template (§7.1)
- Checker over all 84 notebooks (H1, badge block, week line, Cíle, „Po projití…“, Předpoklady, numbered H2/H3, Shrnutí,
  Ověř se last, Jak pracovat / Co dál) – remaining deviations are only the intentional ones listed below.
- W05/W06: 7 lectures + 2 labs had no blank line between H1 and badge → fixed.
- AI badges of 🚫/🧑‍🏫 weeks unified: W05/W06 lectures now use the W02 form
  `🚫 **Režim AI: bez AI u předpovědí, jinak AI jako tutor.**` (7 files); W05/W06 lab badges got a complete bold label
  ending with a period (`🚫 **Režim AI: bez AI, u úloh označených 🧑‍🏫 AI jako tutor.**`).
- Lab week lines unified to `**Týden XX · cvičení · ~90 min** (z toho …)`: labs 05, 06, 07.
- Lab task headings unified to `### n.m ⭐|➕|🏆 Název <badge>`; mixed badges as `🚫 (kód) / 🧑‍🏫 (vysvětlení)`:
  05 lab 4.4 and §6, 06 lab 1.3 and §4, 04 lab §6, 10 lab 6.1, 13 lab 4.1 and 4.2 (8 headings; 🤖 moved to the end).
- `## Co dál` in labs 05/06: blank line after heading, "Příští týden (→ Týden NN)", due phrasing "v neděli N. týdne"
  everywhere (labs 05–08, 10).

### 3. Box patterns (§7.3) and `<details>`
- 💥 box must be the last line before the `raises-exception` cell: extra explanation moved before the box in 05c and 06c.
- 09 lab 4.2: the four traps now all start `🪤 **AI past.** (x) Tento kód napsal asistent na zadání „…“`; trap (c) had no
  🪤 box at all and the 💥 box stood before the task text → fixed.
- 12 lab 2.1: non-standard `> 💡 …` blockquote → `> ⚠️ **Pozor.**`.
- 11 lab (master only): 6 teacher notes used the tutor emoji (`> 🧑‍🏫 *Poznámka pro vyučující:*`) → `**Poznámka pro vyučujícího:**`.
- `<details>`: all balanced, all have a blank line after `<summary>` and before `</details>`; 10 summaries without emoji
  (`Odpověď` in 08c, 08d) → `💡 Odpověď`.
- Every `raises-exception` cell is preceded by the exact 💥 box, every 💥 box is followed by such a cell, all tags valid.
- Inbox item: added the missing 🔮 demo of `t = ([1, 2], "a"); t[0] += [4]` (TypeError, list changed anyway) at the end
  of 02a §4 (4 cells: 🔮+💥 box, raising cell, `print(t)`, 💡 explanation) – checkpoint 1 relies on it.

### 4. Terminology and language
- **Gender forms: convention `/a`** (`použil/a`, `ověřil/a`) and `sám/sama`. Replaced every `(a)` form (≈ 60 occurrences in
  01a, 01b, 01c, 02d, labs 01, 02, 04, DU1–DU3 masters) and `sám(a)`; generic 2nd-person "sám" in badges/instructions
  → "sám/sama" (02d, 03b ×2, 03c, 04b, 07a, 07b ×2).
- "vs" → "vs." in 4 Czech code strings/comments (06a, 06b, 12b, 06 lab). Markdown already used "vs." everywhere.
- Czech dash: em dash `—` → en dash `–` (Czech typography; 2/3 of the course already used `–`): 250 in markdown of
  20 files (03a, 03c, 04a, 04b, 08c, 08d, 09a, 09b, 11a–11c, labs 07–09, DU4, DU5, checkpoint-2 sample and variants)
  + 9 in Czech code strings/comments (09a, 09 lab, DU4 `du4.py`/tests, `generate_kmity.py`, `Week_12/workload.py`).
- **Decimal separator rule**: decimal comma in Czech prose and in LaTeX (`0{,}5`; list separator `;` when items contain
  decimal commas), decimal point in code, inline code, outputs and when quoting a Python value literally (e.g. "vrátí 2.0").
  Converted ≈ 90 LaTeX decimals (03 lab, DU1, DU2, 07 lab, 08 lab, 08a, DU4, 11c, checkpoint sample 2, test2_C) and
  15 prose quantities (06a, 06b, 08c ×4, 08d, DU1, 07/08 labs, DU4 ×3, test2_B/C).
- Glossary: "plovoucí čárka" → "plovoucí řádová čárka"/"float" (02b title, 01a, 12b ×2, checkpoint-2 sample).
- Lab tasks are "úloha" everywhere (W09–W11 labs used "úkol"): 23 replacements in labs 09–11 + references in 11d,
  `docs/nastaveni_AI.md`, `projekt/zadani.md` (×2), `student_template/AGENTS.md`. ("úkol" stays for DU parts and for
  the task given to an agent.)
- Tool names per `docs/nastaveni_AI.md`: "M365 Copilot Chat" → "Microsoft 365 Copilot Chat" (DU4/DU5 `AI_LOG.md`,
  `AI_LOG_sablona.md` ×2, `tutor_prompt.md`). Other names (GitHub Copilot Student, Copilot Chat Ask/Agent, Copilot CLI,
  ChatGPT Study Mode, Claude Learning mode, Codex CLI) were already consistent.
- Project rubric name in labs 12/13: „Performance evidence“ → kritérium „Důkazy výkonu“ v `projekt/rubrika.md`.
- Czech quotes: no straight `"…"` left in Czech prose (only fixed `"My project"` in `student_template/AGENTS.md`).

### 5. Homework DU1–DU5 uniformity
- Same structure in all five: header `**Týden XX · domácí úkol · 8 b + 2 b bonus · odevzdání v neděli N. týdne · odhad
  práce A–B h**` (estimates from outlines: 5–7, 6–8, 5–7, 6–8, 6–8 h; DU4 had a different header, DU5 had no due week),
  Instrukce k odevzdávání, `### Hodnocení (8 b + 2 b)` as a *Část | Body* table (DU4/DU5 had inline text), Motivace,
  numbered parts (DU3 `Část 1:` → `## 1.`), Ověření, `## Bonus (+2 b)…` (DU1 Bonus A/B are now `###` under it; DU4
  `## 7. ➕ Bonus (2 b)` and DU5 `Bonus (2 b)` renamed), Příprava na obhajobu (**added to DU4**, its questions were
  hidden in the rubric paragraph), `Použití AI` (DU1–3) / `AI log` (DU4–5) as the last cell (DU4 had AI log before Bonus).
- Instructions text identical in all DUs (DU-specific only: module name, hidden-test list, DU2 defence note):
  `**Termín:** viz LMS (neděle N. týdne, 23:59)`, copy command, tests via `python -m pytest -q` in `DUn` or
  `uv run pytest DUn` from root (matches `docs/odevzdavani.md` §2.4; DU4 said bare `pytest -q`), Restart & Run All ≤ 2 min,
  AI disclosure per mode, oral defence, bonus cap.
- **Stored outputs policy unified** (DU3 said "Výstupy v notebooku nech", others nothing): all DUs, the
  `docs/odevzdavani.md` checklist and its standard text now say "Výstupy z posledního běhu v něm klidně nech (vyučující ho
  stejně spustí znovu)" – same wording as `projekt/zadani.md`.
- `docs/odevzdavani.md`: standard "Instrukce" block replaced by the new template + description of the section order;
  automatic/human point split corrected to the actual rubrics (tests 3–4 b, human part 4–5 b; was ≈5/≈3); same fix in
  01a §2 (was "asi 3 z 8").
- Release/due weeks checked in DU headers, lab "Co dál", README, docs, student_template: all match §2
  (DU1 3→5, DU2 4→6, DU3 6→8, DU4 8→10, DU5 9→11).
- AI-log column names now identical everywhere (`Datum | Nástroj / model | K čemu | Klíčový prompt (zkráceně) | Výsledek
  | Jak ověřeno`): `student_template/AI_LOG.md` header (had "Výsledek (převzato / upraveno / odmítnuto)"),
  curriculum §3.3, column emphasised as **Jak ověřeno** in `ai_tahak.md`, `student_template/AI_LOG.md`, DU4/DU5.

### 6. Integration checklist (§10) and dependency map (§8)
- Legacy-API grep over all notebooks, `.py` and `.md`: every hit is inside a 🪤/🕰️ box, a self-check asserting absence
  (05 lab §6), a list of things to avoid (docs, AGENTS.md, 06b Shrnutí, 10b/10d/10c tables, prompt-exercise constraints),
  the 07a pyplot comparison cell, 07c `cmap="jet"`/pyplot critique, the 10b/`messy.py` ruff demo, or a Fortran routine
  named `trapz` (13d). Nothing to fix.
- §8 grep (matplotlib < W7, NumPy < W5, dataclass < W4, pytest authoring < W10, SciPy < W8, …): only accepted
  exceptions remain (see Ponecháno).

### 7. Docs ↔ course
- README week table and file names match the folders; docs mode-by-week table matches §1.3; "úloha bez odznaku má režim
  svého týdne" consistent in README, `pravidla_AI.md`, 01a (inbox item already resolved).
- `AGENTS.md` repo map: added `.pre-commit-config.yaml`/`LICENSE` and the week extras (`priklad_testu/`, `tests_XX/`,
  checkpoint samples, `numkit/ statistiky/ messy/`, `workload.py`, `c/`).
- `student_template/` README/AGENTS/workflow consistent with DU folder layout (`DUn/tests`, `conftest.py`, run from DU folder).
- `_rework/03_curriculum.md` §3.3 column names updated to the docs template.

### 8. Metadata / stray files
- All 84 notebooks: kernelspec/language_info exactly per §7.7, nbformat 4.5, unique cell ids, no outputs, no extra
  cell metadata. `git status --untracked-files=all`: nothing outside expected paths, no `tmp/`, `__pycache__`, caches.

### Cross-scope inbox – status
All items closed: DU5 „Indexy sousedů na mřížce“ (already fixed), 02a `t[0] += [x]` (added), 11c „vs.“ (already fixed),
08a §4.1 (exists), gender forms (unified), AI-log columns (unified), W12/W13 lab week line (present), W05/W06 badge
period (fixed), DU3 outputs (unified). Lab ⭐ load, aku.csv, VŠB article numbers, M365 availability → teacher (below).

## Ponecháno záměrně
- Single-task lab sections as `## n. 🏆 Název <badge>` (9 labs) and the range heading `### 1.1–1.9 ⭐` in lab 04 –
  a consistent second pattern, splitting them would only add empty headings. 🪤 after the difficulty mark
  (`### 4.4 ⭐ 🪤 …`) kept as a visual trap marker (6 headings). 13 lab `## 5. ⭐ Konzultace projektu` has no AI badge.
- DU-specific `## 0. Příprava` (DU4, DU5) and `### Jak pracovat` (DU1) – setup cells, not graded parts.
- 🪤 box wording adapted where grammar requires it (plural "Tyto tři úryvky…", "agent", "testovací sadu", 11c
  illustrative transcript); 04b and 11c quote prompts/AI answers as plain blockquotes (not boxes); 13 lab prompt
  template `> **Kontext:** …` likewise.
- 12e/12f Shrnutí are comparison tables (case studies), not 4–8 bullets.
- Solution-note headings in masters vary („Vzorová odpověď“, „Řešení“, „Poznámka pro vyučujícího“) – teacher-only, stripped.
- §8 exceptions: 01a/01 lab environment-check cells import NumPy/SciPy/Matplotlib/Numba; 01 lab `hasattr(np, "float_")`
  in the "ověř asistenta" task; W2 lab self-checks use comprehensions/`try`; one-line exception classes in W3; DU3 uses a
  ready-made Matplotlib helper (prose says Matplotlib comes in W7); `scipy.linalg`/`cdist` as reference libraries in W6;
  08 lab 5.2 trap contains a `def test_…` to *read*, not author.
- Decimal point kept where a Python value is quoted (`2.0`, `1.4142135623730949`, `−2.0`, 0.4 in `arange` output),
  in prompts given to an assistant (01b, 11b) and in the parser input ‚2.5 km‘ (10b).
- English `vs` in `AGENTS.md` (English text). Em dashes in English/Markdown files for agents (`AGENTS.md`) untouched.
- Time estimates in "Jak pracovat s cvičením" (≈ 60 / 60–70 / 70 min) left as written by slice reviewers.

## Rozhodnutí pro vyučujícího
1. **Point split in DUs**: curriculum §3.2 says ≈ 5 automatic + ≈ 3 human; the reviewed DU rubrics give tests 3–4 b and
   human parts 4–5 b. Docs and 01a now describe the rubrics as they are. Rebalance the rubrics if you want §3.2.
2. **Decimal separator rule** chosen above (comma in Czech prose/LaTeX, point for Python values). Revert to points
   if you prefer "math = code" notation; the change touched ≈ 105 places listed in §4.
3. **Badge form of 🚫/🧑‍🏫 weeks**: W02, W05, W06 lectures now all carry `🚫 … bez AI u předpovědí, jinak AI jako tutor`
   (W05/W06 had 🧑‍🏫). Alternative: give all lectures 🧑‍🏫 and keep 🚫 only on labs.
4. **Stored outputs in DUs**: now "allowed, teacher re-runs". If you want stripped outputs, add nbstripout to the student
   template and change one sentence in each DU + docs.
5. Still open from slice reviews: lab ⭐ loads (W02–W04, W08–W12 at 75–90 min), `aku.csv` column meaning,
   VŠB article numbers in `pravidla_AI.md`, Microsoft 365 Copilot Chat availability (CIT), timing asserts in labs 09/11/12/13,
   Codespace check of W13 in January.

## Ověření (final run)
- `run_notebooks.py Week_* _solutions/Week_* --check-clean -j 8`: **84 prošlo, 0 selhalo** (400 s).
- `strip_solutions.py --check`: all 13 weeks identical.
- `pytest -q` masters: DU1 55, DU2 40, DU3 33, DU4 34, DU5 31 passed. Public `tests/` collect: 11, 13, 20, 12, 16.
- `.venv/bin/pytest tests -q`: 64 passed. `.venv/bin/ruff check .`: All checks passed.

---

# Aplikace pedagogického auditu

Source: `_rework/05_final_review/audit_pedagogy.md`. Same workflow: masters + `strip_solutions.py`, lectures edited
directly, all edits scripted.

## Aplikováno

### P1
- **P1-1 Working copy = whole week folder.** `cp -r kurz/Week_XX cviceni/` + open `cviceni/Week_XX/XX_cviceni.ipynb`:
  01a §6 (tree + rule, lecture notebooks "spouštěj, neukládej"), 01b (rescue command), lab 01 (Jak pracovat, 1.1 step 5,
  2.7 save/`git add cviceni/Week_01`, 3.3 fallback `../../kurz/…`), `student_template/README.md` (§2 tree, §3 rule),
  `student_template/AGENTS.md`, course `AGENTS.md` (student-repo layout); new bullet in "Jak pracovat" of labs 02–13;
  lab 03 4.1 (revert check via `diff … ../../kurz/Week_03/priklad_testu/demo.py`); lab 11 2.2 (`DU2_DIR` tries
  `../../DU2`, then `../Week_04/DU2`) and 🏆 4 (`numkit` path with `../../kurz/…` fallback); lab 13 4.1 prompt
  (`cviceni/Week_13`, never `kurz/`). `student_template/pyproject.toml` already has `norecursedirs` with `cviceni`
  (copied `DUn/tests` inside week folders are not collected). Week folders are small (≤ 0.8 MB each).
- **P1-2 ⭐ budget.** All 53 demotions of the audit table applied (labs 02–13; lab 06 §4 section heading). Lab 10 1.1
  "aspoň 5 dalších" + check `n_passed >= 6`. Every "Jak pracovat" first bullet is now
  `⭐ úlohy udělej na cvičení (dohromady asi NN min[; checkpoint/consultation note]), ➕ doma, 🏆 je výzva.` with
  NN = 65/60/65/65/50/70/50/65/70/65/55/65/55 (labs 01–13). "Co dál" updated in labs 07, 08, 09.
  **Dependency check** (AST over master code cells, names used by every ⭐ task vs names defined only in ➕/🏆 tasks):
  one real dependency found and removed – lab 03 1.3 check used `first_n` from the now-➕ 1.2 → replaced by
  `list(islice(...))`. (Remaining hit W13 2.1 → `run_mpi` is a false positive: defined in the §2 intro cell.)
- **P1-3 Honest minutes + samostudium** for 08a–08d (25/25/20/20 min), 11a–11d, 12a, 12c, 12d (`~10 min (ukázka §1–§2)`),
  12e (`~15 min (§1–§6)`): header `… · samostudium: §…**` and heading suffix *(samostudium)*. 08a §2 got a ⚠️ box with
  the one fact DU4 needs (`ellipk(m)`, $m = k^2$, period formula) since §2.3 is now self-study.
- **P1-4** DU4 §3a reuses lab 08 2.2 (interface identical; checked against `du4.py` docstring); DU4 header effort
  8–10 h. Lab 08 "Co dál" points to 2.2 and the ➕ warm-ups 2.3/3.3.
- **P1-5** `projekt/temata.md` B and C: `numkit` functions may be reused, points only for what is new (B: `heun_step`
  + implicit Euler with Newton; C: Golub–Welsch + Romberg), removed from "Rozšíření"; oracles updated (implicit Euler
  stable on the stiff test, Romberg order); `projekt/zadani.md` "Jak začít" comment.

### P2
- P2-1 lab 10 order bullet (1.1 → 1.2 → **6.1** → 2.1 → 2.2). P2-2 lab 12 4.1 → `⭐ Rozpočet 10× s agentem 🤖` with the
  5-step agent protocol (module `tmp/moments.py`, plan, `assert_allclose` after each step, AI log); check unchanged.
- **P2-3** new lab 10 task **6.3 ➕ Recenze záplaty od agenta 🚫**: `_solutions/Week_10/numkit_patch/agent.diff`
  (→ public `Week_10/numkit_patch/agent.diff`; correct `cumulative_trapezoid`, regression test `rel=1e-14 → 1e-6`,
  rename `n → num_intervals`, helper with `np.trapz`). A runnable cell applies it to `tmp/numkit_review` with `git apply`
  (verified in both runs) and shows the diff; `findings` dict + self-check (test file, rename, `trapz`).
- P2-4 completions-off bullet in labs 07–13. P2-5 "(postup: `docs/overovaci_checklist.md`)" in the 🤖 prompt boxes of
  08a, 08c, 08d, 09a, 09b, 11b, 12a, 12c, 12e, 13a, 13c and labs 07, 08, 09 (13d → `review_checklist.md`, see below);
  `review_checklist.md` named in lab 10 6.2 and lab 13 4.2.
- P2-6 🧮 stability box in 09a §7 (+ Shrnutí bullet; $\lambda_{\max}$ formula checked against `eigsh`: 3.99621 = 3.99621).
- P2-7 🧮 error-propagation box in 08c §5 + a 4-line Monte Carlo check cell (σ_T: 2.92e-3 linear vs 2.93e-3 MC);
  merged into the existing `curve_fit` Shrnutí bullet (kept ≤ 8 bullets).
- P2-8 `bench` explained in 09a §1. P2-9 `loadtxt` hint in lab 08 3.3. P2-10 DU1 Q1.3 and lab 09 2.2 old-course
  wording removed.
- **P2-11** checkpoint 1: sample Úloha 2 → cancellation item (`(1 - cos x)/x²` vs `2 sin²(x/2)/x²`, verified 0.0 vs 0.5);
  variants A/B/C item 2 replaced (not added, to keep 10 points) by `sqrt(x+1)-sqrt(x)`, `(x+1)**2 - x**2` for $10^8$,
  and the small root of $x^2 + 10^8x + 1$; all outputs verified in Python 3.14.
- P2-12 samostudium marks in 02a, 02b, 02c, 04b, 05a, 05c, 06b, 06c, 07b, 10b, 10c, 13a, 13d (none is examined in
  the checkpoint samples/variants; DU2/lab 04 use of `staticmethod`/`classmethod` is given code or ➕).
- P2-13 weekly rhythm bullet in README and 01a §6. P2-14 DU1 effort 6–8 h (audit; was 5–7 h from the outline),
  DU2 6–8 h, DU4 8–10 h. P2-16 🧑‍🏫 boxes in 05d §3 and 06c §3; tutor-prompt reminder in DU1–DU3 instructions and in the
  `docs/odevzdavani.md` template. P2-17 03a 🧮 no longer gives DU1 Q1.2's formula; 08d §3.1 refers back to 02c/03a.
- P2-18 DU5 bonus 3 reuses lab 09 4.1; master solution now checks $n = 2,\dots,15$, $\varepsilon \in \{0{,}1;\ 2\}$.
- P2-19 curriculum §7.8: ⭐ budget policy + samostudium convention (also used by the template checker).

### P3 (cheap and safe ones)
- P3-1 (done before). P3-2 Richardson 🧮 box in 08a §4.2 (checked: estimate 6.45e-3 vs true error 6.43e-3, n = 16).
  P3-3 lab 12 1.2 heading „(navazuje na DU1)“. P3-4 "vyžádej si plán" in lab 09 4.1. P3-6 lab 05 §6 → NEP 50 dtype
  quiz with `tutor_check` dict and self-check (truth verified: `float32`, `OverflowError`, `float64`). P3-7 02b Shrnutí
  in its own cell. P3-8 08a §3.1 opening sentence refers to 07a §3.1.

## Odchylky od auditu (s důvodem)
- DU5 bonus range $n = 2,\dots,15$ instead of $1,\dots,15$: for $n = 1$ the `kron` construction with corner entries 1
  gives $L = 2$, not 0 (a single cell has no neighbours); the master check would fail.
- 13d prompt box points to `docs/review_checklist.md` (§11 boundary checklist), not `overovaci_checklist.md` – the task
  is a boundary review.
- Lab 12 4.1 heading keeps the course convention (badge at the end): `### 4.1 ⭐ Rozpočet 10× s agentem 🤖`.
- Checkpoint variants: item 2 replaced, not added (keeps 10 points / 8 items).
- ⭐ minute totals: the audit's rubric numbers are used as the stated budget. Slice reviewers estimated ~20 % lower;
  no reviewer finding was contradicted (e.g. W06 3.5 stays ⭐ in both).

## Neaplikováno (odloženo)
- P3-5 (diff/AI-log-shaped 🪤 in 10a/12c/13d): rewrite of trap content; P2-3 is the main instance.
- P3-8 second half (rewrite 08a §3.1 demo on the trapezoid rule): cell rewrite, not needed for consistency.
- Teacher-decision items T1–T9 (below): not implemented by design.

## Rozhodnutí pro vyučujícího (z pedagogického auditu §9)
- **T1** ⭐ budget: confirm the policy and the 53 demotions after timing the first run; optional W09 3.1 → ➕ (≈ 58 min);
  small participation weight for labs?
- **T2** W08/W09 rebalancing: samostudium marks applied (option A); option B (move 08d + lab 08 §4 to W09) not done.
- **T3** W12 shape (12d/12e as self-study vs. lab walkthrough) – headers now say ~10/~15 min + samostudium, rest open.
- **T4** consultations/oral checks: W11 "10 min" and W13 "každý/každá na 10 minut" in 30 min are infeasible for ~20
  students; suggested 3-minute stand-up + written project-status issue; budget DU defences across W5–W11.
- **T5** W9–W11 peak (DU4 due W10, DU5 W11, project milestone W11): move DU5 to W12, move the milestone, or trim DU5 §6.
- **T6** project topics B/C: P1-5 applied; alternatively drop B and C.
- **T7** samostudium convention adopted provisionally (curriculum §7.1/§7.8); confirm it is excluded from checkpoints.
- **T8** checkpoint 1 cancellation item (applied to sample and A/B/C – confirm); W05/06 reviewer items (C5 retake,
  B8/C8 difficulty, DU3 mask checked manually).
- **T9** inherited: DU1 short formula, DU4 normalised fit test, `aku.csv`, wall-clock asserts (lab 11 2.4), January
  Codespace run of W13, free-threaded Numba note, VŠB article numbers, project report outputs, Microsoft 365 Copilot
  Chat availability, re-recording 10d.

## Ověření (po aplikaci)
- `run_notebooks.py Week_* _solutions/Week_* --check-clean -j 8`: **84 prošlo, 0 selhalo** (399 s).
- `strip_solutions.py --check`: all 13 weeks OK. DU masters: 55, 40, 33, 34, 31 passed; public DU tests collect
  (11, 13, 20, 12, 16). `pytest tests -q`: 64 passed. `ruff check .`: All checks passed.
- Re-run of the consistency checkers: 420 cross-references, 0 broken; template, boxes, `<details>`, 💥/tags OK;
  `git status`: only expected paths (+ new `Week_10/numkit_patch/agent.diff`).
