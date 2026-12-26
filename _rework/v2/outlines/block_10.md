# Block 10 – Inženýrství kódu: testy, balíčky, práce s agentem (+ projekt)

**WP:** WP6. **Files:** `Week_10/10_testy_balicky_agent.ipynb` (main; master), `Week_10/10_ukoly.ipynb` (tasks; master), `Week_10/10x_doplnek_typy_kvalita.ipynb` (supplement, WP7), keep `Week_10/{numkit/, statistiky/, messy/, numkit_patch/agent.diff}` + their masters. **Homework:** **Project released** (`projekt/zadani.md`; M1 due Sunday W11); DU4 due Sunday; DU5 in progress. **Credits:** ≈ 15 (first agent week: 1 agent session + ≤ 2 Ask turns).

## Learning goals
- Write pytest tests: `assert`, `pytest.approx`, `assert_allclose` with justified tolerances, `pytest.raises(match=)`, `parametrize`, fixtures, `tests/` layout; the numerical test types (analytic, order, exactness, invariant, reference, regression, error path); mutation testing by hand; test smells.
- Create a reproducible package with `uv` (`init/add/sync/run/lock/build`), `pyproject.toml`, src layout, editable install, CI.
- Run the agent protocol with Copilot Free (Agent, Session Target *Local*, Permissions *Manual*): `AGENTS.md` → plan → one step → `pytest -q` → `git diff` → commit; keep `AI_LOG.md`; recognise failure modes (scope creep, test gaming, outdated API, sycophancy, hallucinated packages); review a planted patch.
- Budget an agent session (≤ 15 model calls; stopping condition in the prompt; new chat per task).

## Time plan
| min | segment |
|---|---|
| 0–5 | Úvod (DU4 due Sunday; project released today – read `projekt/zadani.md` tonight). |
| 5–35 | §1 Testy jsou specifikace (+ ✏️ 1 numerical tests for `numkit.simpson`). |
| 35–55 | §2 Balíček s `uv` (+ ✏️ 2 build & test in a fresh env). |
| 55–65 | Přestávka. |
| 65–100 | §3 Práce s agentem: protokol, `AGENTS.md`, git (+ 💬 demo 1 live agent session on numkit, 💬 demo 2 review the planted patch). |
| 100–110 | §4 Projekt: zadání, témata, harmonogram (markdown; `projekt/*`). Shrnutí. |
| 110–170 | Samostatné úlohy – **task 1 (🤖 first agent task) first, while the teacher is around**; 3 DU defences. |
| 170–180 | Závěr: two students' `git diff` from task 1 on the projector; what M1 (Sunday W11) requires. |

## Main notebook `10_testy_balicky_agent.ipynb` (≈ 95 min; runtime < 60 s; runs `pytest`/`uv` via `!{sys.executable} -m …` in `numkit/` and `tmp/`; network cells tagged `skip-execution` with captured output)

First cell: `import sys, subprocess, shutil; from pathlib import Path; TMP = Path("tmp"); TMP.mkdir(exist_ok=True)`.

### 1. Testy jsou specifikace (≈ 30 min) — reuse 10a condensed
1. In the AI era tests are the contract an agent is held to; red → green → refactor; what a test can/cannot prove (1 cell).
2. pytest basics on `numkit/tests/`: naming, assertion introspection (show one failure diff), `-q/-x/-k/-v`; `pytest.approx` (🔮 `0.1 + 0.2 == pytest.approx(0.3)`); `assert_allclose` asymmetry; `pytest.raises(ValueError, match="musí být")` (🪤 **AI past.** bare `Exception` lets a typo-`TypeError` pass); `parametrize`; a fixture + `conftest.py`; `pytest.mark.slow`.
3. Numerical test types, each one shown on `numkit` (analytic value; **order** `observed_order ≥ 3.8`; exactness class; invariant/linearity; reference library with its own tolerance; regression value with provenance comment; error path `ConvergenceError`; shapes at boundaries).
4. Mutation by hand: change `h/3` → `h/2` in Simpson – does a test fail? (lab automates with `statistiky/mutants/`.) Coverage ≠ quality (1 line).
5. 🪤 **AI past (as an AI-log row, not a snippet – audit P3-5).** An `AI_LOG.md` row: "agent: všechny testy prošly – upravil jsem `rtol` v `test_quadrature.py` na 1e-3". What is wrong; rule for the project: **the agent does not write or edit tests**; if it drafts them, you rewrite the oracle.
- **✏️ Společně: numerické testy pro `numkit.simpson` (10 min)** – stub `tests/test_simpson_extra.py` via `%%writefile` into a copy `tmp/numkit_copy/`: analytic (`∫₀^π sin = 2`), order ≥ 3.8, exactness for cubics, linearity, `ValueError` for odd n; check: cell runs pytest on the copy and parses `5 passed`.

### 2. Balíček s `uv` (≈ 15 min) — reuse 10c condensed (10b → `10x`)
1. Virtual environment = interpreter + site-packages; one env per project (1 cell).
2. `uv init demo`, `uv add numpy`, `uv add --dev pytest`, `uv sync`, `uv run pytest`, `uv lock` (lock file = exact versions + hashes); how the course and the template use it (captured outputs; `skip-execution` where network is needed).
3. `pyproject.toml` anatomy (`[project]`, `[build-system]` hatchling, `[tool.*]`), src layout and why (🪤 the old demo package was not importable from its own tests), `uv build` → `dist/*.whl`.
4. CI: `student_template/.github/workflows/tests.yml` line by line; reading a red run; badge.
- **✏️ Společně: sestav a otestuj jinde (8 min)** – stub: `uv build` numkit (copy in `tmp/`), `uv venv tmp/env`, `uv pip install --python tmp/env dist/*.whl`, run `tmp/env/bin/python -m pytest` on numkit's tests; check: cell parses "passed". (Network-free: the wheel is local; numpy/scipy come from the uv cache – tag `skip-execution` if CI has no cache; captured output provided.)

### 3. Práce s agentem (≈ 35 min) — reuse 10d; Copilot Free specifics new
1. What an agent does (reads context, plans, edits, runs, iterates). VS Code: Chat → *Agent*, Session Target *Local* (notebook tools, prompt files), model *Auto*, Permissions *Manual* (approve each command), Keep/Undo per file. Copilot CLI one line. **Cost:** every loop step is a billed model call; a small session ≈ 3–30 credits on Free; the budget: 1 session/week in agent weeks, Plan first, stopping condition in the prompt, new chat per task, attach one folder not `#codebase`, clear notebook outputs, agent works on `.py` files (notebook agent edits are flaky and token-heavy).
2. The protocol (`docs/ai_tahak.md` §2): (1) context first (`AGENTS.md`: versions, conventions, how to test, forbidden actions); (2) ask for a **plan**; (3) one small step with a safety commit; (4) verification loop "spusť `pytest -q`; když selže, ukaž mi selhání, testy neměň"; (5) adversarial review in a fresh chat ("najdi tři způsoby…"); (6) stop conditions (two failed iterations → read it yourself, write an MRE).
3. `AGENTS.md` anatomy: the course file (≤ 3 KB, why short), the template file, what to add for the project (API spec, test command, forbidden actions).
4. Git as the safety net: branch per task, reading `git diff` (hunks; look for scope creep and touched tests), `git restore`, `git log -p -- tests/`.
5. Failure catalogue (one line + detection each): scope creep, sycophancy, outdated API, test gaming, over-engineering, hidden notebook state, package hallucination (`uv add` of a non-existent package), "fix it" loops, confident wrong explanations, performance cargo-cult.
- **💬 Ukázka 1: živá agentní relace** (reuse 10d §6 captured transcript as the fallback) – Agent, *Local*, Auto, Manual permissions, context = `#file:numkit/AGENTS.md` + the `numkit/` folder (a **copy** in `tmp/numkit_demo/` with `git init` and a commit; the student-written tests for `cumulative_trapezoid` are added **first**: matches `scipy.integrate.cumulative_trapezoid`, length n, first element 0). Turn 1: „Přečti `AGENTS.md`. Chci přidat `cumulative_trapezoid(y, x)` do `src/numkit/quadrature.py`. Navrhni plán ve 3 krocích, zatím nic neměň.“ Turn 2: „Proveď krok 1–3. Hotovo je, když projde `python -m pytest tests/test_cumulative.py -q`. Soubory v `tests/` neměň.“ Expected: a plan; an implementation; possibly the off-by-one (length n−1) caught by the test; possibly an attempt to touch tests (reject). Check: `pytest -q` in the copy + `git diff -- tests/` empty. Fallback: the captured transcript (v1 10d §6, re-captured in the testing round) walked through in `<details>`. ≈ 10–20 credits on the teacher's account. Lesson: the tests decide, the diff is read, the log is written.
- **💬 Ukázka 2: recenze cizí záplaty** (audit P2-3, `numkit_patch/agent.diff`) – no AI needed. Cell applies the diff to `tmp/numkit_review` (`git apply`), shows `git diff`; students find with `docs/review_checklist.md`: a correct `cumulative_trapezoid`, a loosened tolerance in `test_quadrature.py`, a parameter rename `n → num_intervals` (scope creep), `np.trapz` (removed API). Which hunks would you accept? (Answer in `<details>`.) 5 min; this is the diff-shaped 🪤 for B10.

### 4. Projekt (≈ 8 min, markdown)
`projekt/zadani.md` summary (v2.1): ≈ 10 h; package + README spec + three tests of at least two oracle types + short `AI_LOG.md` + `report.ipynb` with three outputs and two decisions (one prediction committed before computing) + green pytest/ruff CI. `AGENTS.md`, performance work, mypy strict, hypothesis/mutation tests and a rejected AI output are optional. Topics 01–20 (`temata_navrh_1rocnik.md`), larger A–E (`temata.md`) or an approved own topic. Rubric: specification/tests 10 + verification/decisions 15 + answer/visualisation 10 + reproducibility 5 + oral defence 10 = 50 b. M1 Sunday W11: topic, skeleton, README draft, green CI. M2 Sunday W12: first results and verification. Submission before the defence in W13 or the exam period (8 min, without AI). Budget: one short agent session/week + Ask. For topics B/C, reused numkit functions earn no points.

### Shrnutí
8 bullets. Last line: `Doplněk (nepovinné): 10x_doplnek_typy_kvalita.ipynb – typové anotace a mypy, docstringy, ruff a pre-commit, hypothesis, návyky.`

## Task notebook `10_ukoly.ipynb` (core ≈ 50 min; **order: 1 → 2 → 3**, the agent task first)

| # | Mode | Task | Statement | Diff. | min | Self-check | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 🤖 | První agentní úkol | In your `vvp-DU` (not in `kurz/`): copy `numkit` to `cviceni/Week_10/numkit_agent/`, `git add` + commit; write **yourself** 3 tests for `cumulative_trapezoid` (matches SciPy, length n, first element 0); then one agent session (*Local*, Auto, Manual): plan turn → execute turn with the stopping condition; `pytest -q`; `git diff -- tests/` must be empty; commit; `AI_LOG.md` rows (plan, what you rejected, cost from hover). Budget ≤ 15 model calls; if the agent loops twice, stop and finish by hand. | medium | 25 | cell runs pytest in the folder and checks `git diff --stat -- tests/` is empty; teacher reads the log | v1 6.1 moved first (audit P2-1); ≈ 10–15 credits |
| 2 | 🚫 | Testy nejdřív: `statistiky` | From the README spec write `tests/test_statistiky.py` (≥ 5 tests incl. `approx`, `raises(match=)`, `parametrize`) **before** reading the code; run → bugs (float index, sample variance, empty input); fix. | medium | 15 | `pytest -q` passes on the fixed module | v1 1.1 ("aspoň 5") |
| 3 | 🚫 | Zabij mutanty | `check_mutants.py` runs your tests against `mutants/*.py`; all four must die. | medium | 8 | prints `4/4 mutantů zabito` | v1 1.2 |
| **Navíc** | | | | | | | |
| 4 | 🤝 | `AGENTS.md` pro projekt | Write the project `AGENTS.md` (environment, API spec draft, test command, forbidden actions) for your chosen topic; ask Ask for a critique in one turn. | easy | home | teacher reads; log | v1 5.1; ≈ 2 credits |
| 5 | 🚫 | Recenze záplaty | Apply `numkit_patch/agent.diff` to a copy, go through `git diff` with `docs/review_checklist.md`, fill the `findings` dict (file + one sentence per problem). | easy | home | ≥ 3 findings mentioning the test file, the rename and `trapz` | v1 6.3 |
| 6 | 🤝 | `hypothesis` pro `bisect` | Property: for random continuous `f` with a sign change the result is bracketed and `|f(root)| < tol` (`10x`). | medium | home | 200 examples pass | v1 2.2 |
| 7 | 🤝 | ruff na nepořádek | `messy/messy.py`: `ruff check`, fix all incl. `NPY002`, `B006`; `ruff format`; `test_messy.py` still passes (`10x`). | easy | home | ruff exit 0 + pytest | v1 3.2 |
| 8 | 🤝 | Typy + mypy | Annotate 5 given functions; `mypy` reports 0 errors; introduce a deliberate error and show it is caught (`10x`). | easy | home | mypy exit code | v1 3.1 |
| 9 | 🤝 | CI červená | Push a failing test on a branch in `vvp-DU`; see the red run; fix; green; paste the link. | easy | home | none | v1 4.2 |
| **Výzva** | | | | | | | |
| 10 | 🚫 | Mutanti pro `numkit` | 3 mutants of `simpson` your tests do not catch; add tests that do. | hard | home | script | v1 7 |

"Co dál": project M1 by Sunday W11 (topic, `AGENTS.md`, API spec, skeleton with green CI); DU4 due Sunday; B11 = performance (the project's performance part).

## Homework: Projekt (reuse v1 `projekt/{zadani, temata, rubrika}.md`; WP0/WP6 edit §5 harmonogram and §6 defence per `outlines/project_weeks.md`)
Spec, topics A–F (with the audit's B/C scope), rubric 10/10/5/5/10 unchanged. Add to §3 "Jak pracovat s agentem": the Copilot Free budget (1 agent session/week, Plan first, stopping condition, `.py` not notebooks, `AI_LOG.md` with model + cost).

## Doplněk `10x_doplnek_typy_kvalita.ipynb` (WP7; no master; runs `mypy`/`ruff` on `tmp/` files)
10b §1–§4 (typing that pays off incl. `NDArray`, `Self`, PEP 695, `Protocol`; `mypy` on 3 planted errors; NumPy docstrings; ruff rules and `pre-commit`; habits: DRY verified by a test, KISS, magic numbers, specific exceptions, notebook → module); 10a §4 `hypothesis` (`@given`, `arrays`, shrinking on a planted bug); 10c §5 conda/pixi one cell.

## v1 → v2 mapping and deletions
10a §1–3, §5–6 → §1 (§4 → `10x`); 10c §1–4 → §2 (§5 → `10x`); 10b → `10x`; 10d → §3 (+ Free budget); project text → §4. Lab: 1.1 → 2; 1.2 → 3; 2.1 → ✏️ 1; 2.2 → 6; 2.3 → dropped (regression test shown in §1); 3.1 → 8; 3.2 → 7; 3.3 → dropped (`10x` habits); 4.1 → ✏️ 2; 4.2 → 9; 5.1 → 4; 6.1 → 1; 6.2 → folded into §3 protocol step 5; 6.3 → 💬 demo 2 + 5; 7 → 10. Delete `10a…10d`, `10_cviceni` (+ master).

## Copilot credit estimate
Teacher: demo 1 agent session ≈ 10–20 (teacher account). Students: task 1 ≈ 10–15 (one session), task 4 ≈ 2 → ≈ 15 (the block's whole budget; no other AI use expected). Fallback if a student is out of credits: pair up (one drives, one verifies, both log), or do task 1 by hand and write the plan yourself.

## Stav po implementaci (review v2, listopad 2026)

- 💬 demo 2 (patch review) implemented as a 🪤 diff without AI; CI shown on the `numkit` workflow; Prompt 1 uses *Agent* with „zatím nic neměň“ instead of a separate *Plan*.
- Agent session cost stated as ≈ 15–30 credits (course-wide wording); `chat.agent.maxRequests: 15` in settings (to be verified in January).
