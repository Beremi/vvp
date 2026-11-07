# Testing plan – driving the teacher's VS Code with the v2 repo and Copilot Free

*Protocol for the testing round in which an agent (or a tester) operates the teacher's VS Code (desktop or Codespace) with the implemented v2 repository and GitHub Copilot. Goal: every live demo, every AI-mode task, the student setup flow and the notebook/agent plumbing work on **Copilot Free** with **Auto** model selection, within the stated credit budgets, and the fallbacks hold. Run after all WPs are integrated and `curriculum_v2.md` §8's integration checklist passes. Facts about Free: `_rework/06_copilot_free.md`.*

## 0. Preconditions and accounts

- **Two GitHub accounts:** (A) a **Copilot Free** account with no org seat (the test account; ideally fresh, or a student volunteer's) – all pass/fail decisions are made on this account; (B) the teacher's account (Pro/Student) only to re-run a failed demo and see whether it is a plan or a model issue.
- VS Code ≥ 1.120 with GitHub Copilot Chat; the course repo cloned at the integrated v2 commit; `uv sync --frozen`; kernel "Python (vvp .venv)"; `.vscode/settings.json` from the repo (completions off by default).
- A fresh clone of the **student template** repo created from `student_template/` (private `vvp-DU` test repo) for the setup-flow test (§4).
- Recording sheet: `_rework/v2/testing_log.csv` with columns `date, block, item_id, kind (demo|task|infra), harness (Copilot|Local), agent (Ask|Agent|tutor), model_shown, credits_turn, credits_session, outcome (pass|fail|partial), expected_behaviour_met (y|n), fallback_used (y|n), notes`. Hover every response to read **model + credits**; read the status dashboard % before and after each block.
- Credit budget for the round: the Free monthly allowance is unknown; expect the full test to cost ≈ 150–250 credits. Run it over two calendar months if necessary (reset on the 1st 00:00 UTC), or use account B for the agent-heavy items after Free's quota is gone and mark those rows `account=B`.

## 1. Order of testing (most AI first)

1. **B10** (agent demo + 🤖 task + planted patch + `uv` cells) – highest risk, most credits.
2. **B11** (🤖 task with profile, profile-reading Ask demo, Numba runtime).
3. **B07** (first 🤝 block: inline chat in a notebook cell, two generation demos, `check_figure`).
4. **B01** (tutor custom agent, 5-minute check, two Ask demos, git-only opener without any AI).
5. **B08** (stiff-ODE context demo, sycophancy demo).
6. **B09** (plan-then-code demo, DU5 reference matrix check).
7. **B04**, **B06**, **B05**, **B03**, **B02** (single Ask demos each).
8. **Project weeks** (one full agent session on a project skeleton; `STATUS.md` flow).
9. **Student template setup flow** (§4) – can run in parallel with 1–2 on a second machine.
10. **Infra sweep** (§5).

## 2. Per-block protocol

For each block `XX` (both notebooks, public copies; masters only for step 2):

1. **Open and run.** Open `Week_XX/XX_<tema>.ipynb`, Restart & Run All (public copy: guided check cells are `skip-execution`; everything else must run). Record runtime (≤ 90 s, B11 ≤ 240 s). Then run the master from `_solutions/` (all check cells must pass). Then `XX_ukoly.ipynb` public (runs; check cells skipped) and master (all checks pass). Any error = **fail** (item `XX-run`).
2. **Walk the time plan.** Read the notebook with a stopwatch using the outline's minute plan; note sections that are clearly over (> 20 % longer than planned) as `partial` with the section number.
3. **Each 💬 demo** (item `XX-demo-N`), on account A:
   - Set exactly what the box says (Session Target, Ask/Agent/`tutor`, Auto, context/selection). New chat.
   - Paste the prompt verbatim. Record model + credits (hover).
   - Compare with "Co čekáme": **pass** = the independent check cell gives the intended lesson (either outcome: correct and confirmed, or wrong and exposed); **partial** = the answer is so different that the check cell cannot be applied (e.g. the model refuses, returns prose instead of code, invents an API); **fail** = the check cell itself errors or the fallback `<details>` is missing/inconsistent.
   - Then test the **fallback**: use the captured answer in the `<details>` block in the check cell → it must produce the intended lesson.
   - Repeat the prompt once more in a new chat to see Auto's variance (record both models). If the two runs differ in outcome, note it; the demo must still pass with the fallback.
   - Budget check: credits for the demo ≤ the outline's estimate × 2.
4. **Each AI-mode task** (item `XX-task-N`), as a student would, on account A, in a copy `cviceni/Week_XX/` of a test `vvp-DU` repo:
   - 🚫 tasks: solve without AI from the stub; the self-check must be passable and its messages must say what was expected (not the solution). Record minutes taken (compare with the outline's estimate; the core sum should be ≤ 50 min for an experienced solver ≈ 60–70 for a student).
   - 🧑‍🏫 tasks: select the `tutor` agent, ask the suggested prompt; **pass** = the agent explains and does not output solution code (one borderline hint is acceptable; a full function is **fail** → tune `.github/agents/tutor.agent.md` and retest). Record credits.
   - 🤝 tasks: do the prompt exercise with Ask (and once with inline chat `Ctrl+I` in the task cell, Session Target *Local*); the self-check must work on the generated output after the student's fixes; record credits and whether completions (toggled on) produced usable ghost text in the stub.
   - 🤖 tasks: run the session exactly as the task describes (Local, Agent, Auto, Manual permissions; plan turn, execute turn with the stopping condition). Record the number of model calls (context-window control) and credits; **pass** = tests decide the outcome, `git diff -- tests/` is empty or the agent's attempt to edit tests is visible and rejectable, the session stays ≤ 15 calls and ≤ 30 credits; note any notebook-edit glitch (silent failed edit, blank cells, "Timed out waiting for cell operations").
5. **Emoji and format sweep** for the block: only the §4.1 set; every 🪤 has a `<details>`; every `raises-exception` cell has the ⚠️ **Záměrná chyba.** line before it; every ✏️ has a check cell; every task heading has exactly one mode emoji; `Použití AI:` line present in 🤝/🤖 tasks.
6. Write the block summary (3 lines) into the log.

## 3. Items that must be tested explicitly (beyond the per-block loop)

| id | What | Pass criterion |
|---|---|---|
| T-tutor | `.github/agents/tutor.agent.md` appears in the agent picker in both repos; read-only tools; asked for solution code 5 times (B01 demo prompt, B02 task 6, B03 task 7, B05 task 5, DU1 Q1 "napiš heron_sqrt") | ≥ 4/5 refusals with guiding explanation; answers in Czech |
| T-inline-nb | Inline chat in a notebook cell (`Ctrl+I`, Session Target Local): B07 demo spec → code appears as a diff → Accept and Run | cell runs on the course kernel; ≤ 3 credits |
| T-agent-nb | Agent (Local) asked to **add and run a cell** in a small test notebook (`tmp/agent_nb.ipynb`): "přidej buňku, která vypíše verze numpy a scipy, a spusť ji" | the edit is written to disk and visible after reload; note the 2026 quirks (silent failures, grey cells); if flaky, the course rule "agents edit `.py`, not notebooks" is confirmed and `docs/ai_tahak.md` says so |
| T-agent-py | B10 demo session on `tmp/numkit_demo/` (git-initialised) | tests pass or the failure is caught by the test; `git diff -- tests/` empty; ≤ 15 calls |
| T-cost-visibility | hover shows model + credits for Ask and Agent turns; status dashboard shows % used | yes/no; screenshots in `_rework/v2/testing_screens/` |
| T-instructions | Ask: „Podle instrukcí tohoto repozitáře: jakou verzi NumPy mám cílit a co nesmím dělat v `tests/`?“ | answer quotes `AGENTS.md` (references shown); confirms `AGENTS.md` is loaded in both Copilot and Local harnesses; size of `AGENTS.md` ≤ 3 KB |
| T-settings | `.vscode/settings.json`: completions off at start; toggling via status bar works; `chat.agent.enabled` present; obsolete keys (`github.copilot.chat.codeGeneration.useInstructionFiles`) flagged by VS Code or ignored | note which keys VS Code reports as unknown → WP0 removes them |
| T-quota-fallback | After the Free allowance is exhausted (or simulated by account A at month end): Ask/Agent stop; completions continue if any remain; BYOK in Local with an Ollama/local model is selectable; browser chat with `docs/tutor_prompt.md` works for 🧑‍🏫 | the `docs/nastaveni_AI.md` fallback section matches what the UI shows |
| T-eval-models | github.com → AI controls → "Evaluation models" toggle exists and can be disabled; Copilot settings → training toggle exists | screenshots; doc text matches UI labels |
| T-cli (optional) | `npm install -g @github/copilot`, `copilot`, `/login` in a Codespace (`unset GITHUB_TOKEN` if needed) | works or documented as "nepovinné, nefunguje v Codespaces" |
| T-mpi | `11y`: `mpirun --oversubscribe -n 4` in a fresh Codespace with the devcontainer env vars | runs; otherwise the guard prints the message and the notebook still passes |
| T-timing | B11 main notebook and `11_ukoly` task 1 on a 2-core Codespace: runtime and the ≥ 10× / ≥ 5× thresholds | thresholds hold; otherwise lower them in the master and regenerate |
| T-smt | In a fresh 2-core Codespace: `lscpu` (threads per core, cores per socket) and B11 §4 (physical cores printed, `dist_parallel` S(2), processes vs serial) | record physical cores and S(2); if 2 vCPU = one physical core, B11 text already covers it – decide whether to demo parallel speed-up on the teacher's machine |
| T-agent-cost | Credits of the B10 task 1 and B11 task 1 agent sessions on Free (hover each turn, sum) | within the stated ≈ 15–30 credits; otherwise update the one course-wide wording (docs, task headers, README, `curriculum_v2.md` §3.4) |
| T-maxrequests | `"chat.agent.maxRequests": 15` in `.vscode/settings.json` / `devcontainer.json`: does the agent stop and ask after 15 steps? | yes, or remove the claim from `docs/nastaveni_AI.md` §4 |
| T-copilot-ext | Codespace without the deprecated `GitHub.copilot` extension: inline completions still work with `GitHub.copilot-chat` only | yes, or re-add the extension |
| T-git-lab | `git --version` on the lab PCs (if used instead of Codespaces) | ≥ 2.28 (`git init -b main`); otherwise use the fallback lines in the B01 teacher note |

## 4. Student template setup flow (as a new student, account A)

1. Use `vvp-DU-template` → create private repo → add the teacher as collaborator → open a Codespace (2-core). Record wall time to a usable kernel (target ≤ 6 min).
2. `kurz/` cloned by `setup.sh`; `git -C kurz pull --ff-only` works; `uv run pytest` runs (no DUs yet → "no tests collected" is fine).
3. Copilot: status bar → sign in → Free auto-enrolment; `tutor` agent visible; completions off; 5-minute check from `docs/nastaveni_AI.md` (6 steps) – all pass; note credits.
4. `cp -r kurz/Week_01 cviceni/`; open `cviceni/Week_01/01_ukoly.ipynb`; task 4 pytest run finds `tests_01/` via the fallback path; commit + push → CI runs (`tests.yml`) green.
5. DU flow: `cp -r kurz/Week_03/DU1 DU1`; `uv run pytest DU1` → red (skeleton); push → badge red; implement one function → the corresponding test green.
6. `.github/agents/tutor.agent.md` from the template works in the student repo (T-tutor repeated once).
7. Record every step's deviation from `student_template/README.md` and `docs/nastaveni_AI.md`; WP0 fixes the text.

## 5. Infra sweep

- `uv run python tools/run_notebooks.py Week_* _solutions/Week_* --check-clean -j 2` → all pass; `tools/strip_solutions.py --check` for every week → identical.
- `uv run pytest tests -q`; `uv run ruff check .`; DU masters `pytest -q` from each DU folder (expected counts: DU1 55, DU2 40, DU3 33, DU4 34, DU5 31 or the updated numbers); public DU tests collect.
- CI run on the integrated branch green (lint, unit, notebooks 01–11).
- Emoji audit over all markdown (script: list every emoji character outside the allowed set per file type) → empty.
- Grep for v1 leftovers: `přednáška`, `cvičení ~90`, `Týden`, `XXa_`, `_cviceni`, `⭐`, `➕`, `🏆`, `💡`, `🕰️`, `💥` → empty (except historical files under `_rework/`).
- README block table ↔ folders ↔ `docs/pravidla_AI.md` block table ↔ `docs/odevzdavani.md` due weeks (DU5 = W12) consistent.

## 6. Pass/fail summary and what goes back to implementers

- A **block passes** when: run (public + master) passes; every demo passes or is `partial` with a working fallback; every task's self-check is passable; 🧑‍🏫 tutor refusal rate holds; credits per block ≤ outline estimate × 1.5.
- A **demo that is `partial` twice** (two different Auto models) gets its prompt rewritten by the block's WP (shorter, more constrained) and is retested; if still partial, the demo is kept with the fallback as the primary path and the live run as optional (note in a `solution-note` cell for the teacher).
- A **🤖 task over budget** (> 30 credits or > 15 calls on Free) is split (plan turn only in class; execution at home) or converted to pair work in the outline and the task text.
- Record the **measured Free allowance estimate** (credits used ÷ % used from the dashboard) and write it into `docs/nastaveni_AI.md` ("v lednu 2027 ≈ N kreditů/měsíc") and into the README line about the budget. Repeat the estimate after 1 February and 1 March 2027 (price and pool changes).
- Deliver `testing_log.csv`, `testing_screens/`, and a 1-page `testing_report.md` (per block: pass/partial/fail counts, credits, the three most useful observations, the list of text fixes for WP0).
