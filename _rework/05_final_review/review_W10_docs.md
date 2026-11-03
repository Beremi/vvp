# Review W10 + projekt + shared docs/infrastructure (Phase 4)

Scope: `Week_10/`, `_solutions/Week_10/`, `projekt/`, `docs/`, `README.md`, `AGENTS.md`, `CLAUDE.md`,
`.github/copilot-instructions.md`, `student_template/`, `.devcontainer/`, `.vscode/`, `.github/workflows/ci.yml`.

All checks were verified by running code: the notebooks were executed with outputs saved and compared with the prose, and I also ran the numkit
package (`uv sync --locked`, ruff, `mypy --strict`, pytest, doctests, `uv build` → wheel → tests in a clean
env), `statistiky/check_mutants.py` in all three modes, a simulated student repository (template `uv sync --frozen
--no-group kurz`, `uv lock --check` with `kurz/` symlinked, DU1 tests from the root and from the folder, the projekt
"Jak začít" flow incl. `uv add --dev`), and a real `uv init/add` for the captured output in 10c. I also checked that the GitHub
action / Docker image versions exist (checkout v7, setup-uv v10, configure-pages v6, upload-pages-artifact v5,
deploy-pages v5, python:3.14.9-slim-trixie).

## Opraveno

### Correctness (numbers, claims)
1. **`_solutions/Week_10/10_cviceni.ipynb` §3.3, 🧮 box (cell w10l-034)**: The box claimed that Heron with abs. tol 1e-12 "nekonverguje" for
   `1234567.0**2` and that the condition "nemůže nikdy platit". This is false: `fnc(1234567.0**2, 1e-12, 100)` returns
   `(1234567.0, 25, 'Converged')` because the value is a perfect square and x² rounds exactly to a. I rewrote the box around
   `2e12`, which really gives 100 iterations and "Not converged", and explained that convergence happens only by luck (when fl(x²) == a). I added
   `(2e12, 1e-12, 100)` to `check_refactoring`.
2. **10d §6 transcript (w10d-019)**: The transcript showed `test_matches_scipy` failing with `ValueError: … shapes`. It actually fails with
   `AssertionError: … (shapes (10,), (11,) mismatch)` (see the real run in §6.1). Fixed.
3. **10c §2 captured `uv add` output (w10c-011)**: Changed "Resolved 4 packages" to **3** (verified with a real run). Changed the
   interpreter version to 3.14.9 to match the Codespaces image the output path refers to.
4. **10a §7 (w10a-063)**: The text said the course CI runs notebooks via `pytest --nbmake`. It actually uses `tools/run_notebooks.py`. Rewritten
   (nbmake is still mentioned as the generic tool).
5. **10b §3 (w10b-024)**: The list of rules that ruff "neopraví automaticky" was incomplete. Added UP035 and noted that B006 only has an
   `--unsafe-fixes` fix (as the ruff output shows).
6. **projekt/zadani.md §7**: The teacher's check command `uv run jupyter nbconvert …` fails in the project env because nbconvert is
   not a dependency. It only appeared to work locally because of a system nbconvert. Changed to `uv run --with nbconvert jupyter nbconvert …`.
7. **projekt/temata.md, topic A**: The discrete maximum principle was stated without conditions. It holds for implicit Euler and
   explicit Euler with r ≤ 1/2, but **not** for Crank–Nicolson with large r. Stated this. For the r = 0.6 instability test, added that
   a smooth sin(πx) initial condition only shows the blow-up after ≈ 110 steps (simulated), so the test should use high-frequency data.

### 10d as the pivot to agentic work
8. 10d §6 was relabelled from "Zachycená relace" to **"Modelová relace"**, with an honest description: it is not a record of a specific model,
   but the test output matches the real run in §6.1. The §6.2 wording was updated accordingly, and the lab 6.1 reference likewise (§7.9: never present
   invented output as a captured output of a model).
9. 10d §1.1: Mentioned the VS Code **Plan** mode. Fixed the quota statement: unlimited completions, and agents consume **AI kredity**,
   not "prémiové požadavky". This makes it consistent with `docs/nastaveni_AI.md` and `02_ai_landscape.md` §4.
10. 10d §2.6: Added session hygiene: short or fresh sessions (`/clear`), and give the agent the traceback plus the function, not the whole notebook.
11. 10d §4 git table: Added "zahodit celý krok agenta (i nové soubory)" → `git stash -u`.
12. 10d demo code: `.*_cache` is now excluded when copying numkit into the demo repo (a stray `.ruff_cache` was being committed). The `git()`
    helper no longer prints empty lines.
13. Lab 6.1: Added a step to commit the copied `numkit_agent` before the agent works, so the agent's diff is clean. Added a hint that `mypy` in numkit is strict
    **including tests** (test functions need `-> None`), otherwise step 5 fails. Added how the agent sees the nested `numkit_agent/AGENTS.md`:
    run the CLI in that folder, or add it via `#file` in VS Code.

### Lab load and texts
14. **⭐ load**: The lab had 10 ⭐ tasks (≈ 110 min estimated). I demoted **3.3 Refaktor**, **4.1 `uv build`** and **5.1 `AGENTS.md`** to ➕.
    5.1 is explicitly marked as mandatory project prep by the W11 consultation. The remaining ⭐ load (1.1, 1.2, 2.1, 2.2, 3.1, 3.2, 6.1) is
    ≈ 75–85 min. See the teacher decision below.
15. Lab 3.1: Added "…a zase ji odstraň" after injecting the deliberate mypy error (otherwise the self-check fails on the base file).
16. Lab self-check messages: "na správném simpsonovi/bisect" → "na správné funkci simpson/bisect" (×3).
17. Public `Week_10/10_cviceni.ipynb` regenerated from the master.

### Conventions, forward references, Czech
18. 10a/10b forward references written as "(→ 10b)/(→ 10c)" were changed to "uvidíme/uvidíš v 10b/10c" (×4, §7.8).
19. 10c §3.1: A 🪤 box with no code and no "Kde je chyba?" (pattern misuse) was changed to ⚠️ Pozor.
20. 10b §4.5: `except ValueError, KeyError:` (PEP 758, 3.14-only, looks like Python 2 to students and AI) was changed to
    `except (ValueError, KeyError):`, as used everywhere else in the course.
21. 10b badge: "nejlevnější automatické recenzenty" → "automatičtí recenzenti" (grammar).
22. 10b §3: Explained that pre-commit is set up in the course repo and is optional in the student's `vvp-DU` (it is not in the template deps).

### Shared docs / infrastructure
23. **Default AI mode** (cross-scope finding from W01–02, curriculum §1.3): A task without a badge has the mode of its week, not 🧑‍🏫. I synced
    `docs/pravidla_AI.md` §1, `README.md`, `AGENTS.md`, `student_template/AGENTS.md` and `.github/copilot-instructions.md`
    (fallback 🧑‍🏫 only if the week mode is unknown).
24. `docs/odevzdavani.md`: Both test commands are now documented as equivalent: `uv run pytest DUn` from the root, and `python -m pytest -q` in
    the DU folder (as the DU notebooks say). Own test files must have unique names (`test_du1_moje.py`), because
    the template's `pythonpath` + rootdir would make two `tests/test_moje.py` files collide.
25. `docs/review_checklist.md` §11 (native-code boundary) was aligned item by item with 13d §6: dtype/size, C/F order, dimensions, ownership and lifetime,
    error codes, GIL and threads, boundary test.
26. `AGENTS.md`: Added meson 1.12.1 and ninja 1.13.2 (just added to `uv.lock` for `numpy.f2py -c`). All other listed versions were re-checked
    against `uv.lock`.
27. **`student_template/uv.lock` was stale** after meson/ninja were added to the course env (`uv lock --check` failed). Regenerated with
    `uv lock` (minimal: +meson, +ninja, nothing else changed). Verified with `uv lock --check` and `uv sync --frozen --no-group kurz`.
28. `student_template/AGENTS.md`: Added a git rule (the agent does not commit, push or run destructive git commands; the student commits), consistent with
    `numkit/AGENTS.md` and 10d. The project mypy command changed from `uv run mypy src` to `uv run mypy` (as in the lab and zadani).
29. `docs/nastaveni_AI.md`: "AI kreditů (prémiové požadavky)" → "(dříve „prémiové požadavky“)".
30. `projekt/zadani.md` checklist: "výstupy nejsou uložené (pre-commit nbstripout)" was not achievable, because the template has no
    pre-commit or nbstripout. It now says outputs may stay (the teacher re-executes anyway).

## Ponecháno záměrně
- 10a uses `trapezoid` instead of the outline's `simpson` for the analytic, order and mutation demos. Simpson tests are deliberately left to lab 2.1
  (numkit has no Simpson tests). This is consistent and correct.
- numkit has `requires-python >=3.12` and ruff target py312 while `.python-version` is 3.14. That is legitimate for a library (it uses PEP 695 `type`).
- CI `ruff format --check src tools tests` (not `Week_*`): this is deliberate and matches the pre-commit config (notebooks contain intentional
  unformatted examples). `--max-seconds 300` per notebook is lenient but covers the 12e/f and 13b/c exceptions.
- CI `notebooks` job sets only `OMPI_MCA_rmaps_base_oversubscribe`. GitHub runners are not root, so the `OMPI_ALLOW_RUN_AS_ROOT*` vars
  are only needed in Codespaces. Both devcontainers set all three OMPI vars plus `UV_LINK_MODE` and `PYTHONDONTWRITEBYTECODE` (§5.4).
- The README Codespaces badge links to "create repo from template" (`github.com/new?template_name=…`), not to a codespace on the
  template. This is intentional (students must open Codespaces on their own private repo) and is commented in the README.
- The statistiky buggy module has `# type: ignore[index]` on the float index. This is a slight hint, but students read the code only after writing their tests.
- 10c, 10d and lab 4.1 need network (`uv build` downloads hatchling) and `uv`/`git` on PATH. They are guarded by `shutil.which`, and GitHub runners
  have both.
- `check_mutants.py` behaves as documented. The template test alone gives a baseline that passes and 0/4 killed, with hints. The reference tests
  on the buggy module fail the baseline. The reference tests on the fixed module give `4/4 mutantů zabito`.

## Pro jiné rozsahy
- **Week_13/13d §6**: "(patří i do tvého `docs/review_checklist.md`)" reads oddly. Suggest "(je i v `docs/review_checklist.md` §11)". The doc now matches the 7 items.
- **Week_07/07_cviceni**: The lab tells students to log in `cviceni/AI_LOG.md`, but the student template ships `AI_LOG.md` in the repo root
  (`AI_LOG_sablona.md` allows both). Suggest using the root `AI_LOG.md`.
- **Week_08/08a §4**: There are subsections 4.2 and 4.3 but no `### 4.1` heading.
- **Week_05/06 labs**: The badge reads `🚫 **Režim AI: bez AI**` without the closing period/sentence (minor template deviation).
- **Week_06/DU3** says "Výstupy v notebooku nech", while other DUs say nothing. Harmless, but the wording should be consistent across DUs.
- **`_rework/03_curriculum.md`**: §4.3 item 1 ("default 🧑‍🏫") contradicts §1.3 ("week's mode"). The docs now follow §1.3.

## Rozhodnutí pro vyučujícího
1. **Lab 10 ⭐ load**: 3.3, 4.1 and 5.1 were demoted to ➕ (5.1 is marked mandatory for the project by W11). If you prefer the outline's
   original ⭐ set, expect ≈ 110 min. Alternatively, drop 3.2 or 2.2 instead.
2. `docs/pravidla_AI.md` cites VŠB TUO_LEG_24_002 **čl. 5 odst. 2** (generating test materials during exams), **čl. 4 odst. 3**
   (AI not a co-author) and **čl. 5 odst. 1** (language edits). I could not verify these article numbers against the PDF summary in
   `02_ai_landscape.md` §3.4. Please check them.
3. 10d §6 is now framed as a "modelová" (illustrative) session. If you record a real session in January, you can paste it there and
   call it "zachycená" again.
4. Project report: keep outputs in `report.ipynb` (current text) or require stripped outputs? The latter needs pre-commit + nbstripout added to
   the student template.
5. Microsoft 365 Copilot Chat availability for students still needs confirmation by CIT (marked 🔄 in `nastaveni_AI.md`).

## Verification (final)
- `OPENBLAS_NUM_THREADS=2 .venv/bin/python tools/run_notebooks.py Week_10 _solutions/Week_10 --check-clean` → 6/6 OK (58.6 s total;
  10a 15.8 s, lab master 32 s).
- `tools/strip_solutions.py _solutions/Week_10 --out Week_10 --check` → OK (28 files).
- `ruff check .` (whole repo) → clean. `pytest tests -q` → 64 passed.
- numkit: `uv sync --locked`, ruff check + format, `mypy` (strict) → clean, 47 tests + 6 doctests pass, wheel builds and tests pass in
  a fresh env.
- Student template: `uv lock --check` OK (after regeneration), `uv sync --frozen --no-group kurz` OK, DU1 tests collect from the root and from the folder.
- Week 10 has no DUs.
