# 03 – Curriculum design: Vědecké výpočty v Pythonu, LS 2026/27

*Master design for the full redesign. Written for a team of parallel implementer agents who have **not** read the reviews. Everything an implementer needs that is common to all weeks is here; week-specific detail is in `04_outlines/week_XX.md`. Where this document and a week outline disagree, the week outline wins for that week's content and this document wins for conventions.*

**Assumptions (flag for the teacher):** 13 teaching weeks, each with one ~90 min lecture (přednáška) and one ~90 min lab (cvičení); ≈5 ECTS ≈ 125–150 h total student work, i.e. ≈ 3 h contact + ≈ 6–7 h independent work per week; students work in GitHub Codespaces (2 CPU, 8 GB) or local VS Code + Dev Containers; all students can obtain GitHub Copilot Student (verified) and one free chat assistant.

---

## 1. Philosophy and learning outcomes

### 1.1 What the course is now

The old course taught *how to write* scientific Python. In 2027 writing the code is cheap: an assistant produces correct NumPy/SciPy/Matplotlib code for course-level tasks most of the time, and the failures that remain are silent (numerically wrong but plausible, outdated API, weak tests, confident wrong explanations). The scarce skill is therefore to **own** scientific code, whoever typed it:

1. **Specify** it (inputs, shapes, dtypes, tolerances, invariants, acceptance tests).
2. **Read** it (predict what a snippet does; review a diff; spot a view/copy or broadcasting bug).
3. **Verify** it against something independent of the code and of the AI (analytic solution, convergence order, conservation law, reference library, manufactured solution).
4. **Make it fast** with a cost model and honest measurement.
5. **Make it reproducible** (environment, seeds, lock file, tests, CI, git).
6. **Steer tools** (prompting, context files, plan → small step → test → diff → commit; recognise failure modes).

Two threads run through all 13 weeks:

- **Numerics thread** (applied-math core): floating point and dtypes (W2, W5), conditioning (W6), convergence/error analysis and verification against analytic solutions (W3 finite differences → W7 convergence plots → W8 ODE/quadrature order → W9 PDE on a grid → W10 convergence tests in pytest → project), cost model (W12–13). Every week has at least one "numerics moment".
- **AI-literacy thread**: grows from *tutor only* (W1–6) to *pair with verification* (W7–9) to *agentic workflow* (W10–13 and the project). Every week from W2 has at least one "AI trap" (find the bug in assistant-written code) and from W7 at least one "prompt exercise".

### 1.2 Learning outcomes (student can, without AI unless stated)

| # | Outcome | Assessed by |
|---|---|---|
| O1 | Predict the behaviour of short Python snippets involving references, mutability, scope, default arguments, exceptions and iteration. | Checkpoint 1, labs W2–4 |
| O2 | Explain IEEE-754 consequences (`0.1+0.2`, epsilon, cancellation, overflow, NaN), choose tolerances, rewrite an unstable formula. | Checkpoint 1/2, DU1, labs |
| O3 | Predict shapes, dtypes, memory sharing (view/copy) and broadcasting results of NumPy expressions; estimate memory before allocating. | Checkpoint 2, DU3 |
| O4 | Solve linear systems, least squares, eigenproblems correctly (`solve` not `inv`, `cond`, `eigh`, SVD with `Vh`), and check residuals. | Lab W6, DU5, project |
| O5 | Produce publication-quality figures from a spec and critique misleading ones. | Lab W7, DU4, project |
| O6 | Use SciPy to integrate, solve ODEs, interpolate/fit, optimise; choose methods (stiffness, interpolation vs fitting) and read solver diagnostics. | DU4, labs W8–9 |
| O7 | Design independent numerical oracles (analytic, convergence order, invariants, reference) and encode them as pytest tests (`assert_allclose`, parametrize, hypothesis). | DU4–5, lab W10, project |
| O8 | Build a reproducible Python package (`pyproject.toml`, `uv`, lock file, ruff, mypy, CI). | Project |
| O9 | Profile, build a cost model, and accelerate code (vectorise, Numba, Cython, parallel) with before/after evidence; verify the fast version. | Lab W12–13, project |
| O10 | (with AI) Steer an assistant/agent: write a spec and context file, request a plan, work in small verified steps, review diffs, keep an AI log, recognise sycophancy, outdated APIs, test gaming and scope creep. | DU4–5, project, oral defence |
| O11 | Use git for everyday work and as the safety net for agents (diff, restore, small commits, branches, conflicts). | Lab W1, project |

### 1.3 AI modes

Four modes, shown as a badge on every notebook and every lab task. The badge is a one-line markdown blockquote right under the title (see §7.1).

| Badge | Name (CZ) | What the student may do | Tool settings |
|---|---|---|---|
| 🚫 | **bez AI** | No AI at all. Used for predict-then-run items, checkpoints, oral defence. | Inline suggestions off, chat closed. |
| 🧑‍🏫 | **AI jako tutor** | Ask for explanations of concepts, errors, tracebacks and of *given* code; ask for hints; ask "what should I read". **No code generation for the task** (not even "show me an example that is basically the solution"). Use Study/Learning modes or the course tutor prompt (`docs/tutor_prompt.md`). | Inline suggestions **off**; chat in Learning/Study mode. |
| 🤝 | **AI s ověřením** | AI may write code. The student must (a) specify the task, (b) verify the result with an AI-independent check, (c) record it in the AI log, (d) be able to explain every line. | Inline suggestions on; chat/agent mode allowed. |
| 🤖 | **agentní práce** | Agent mode / CLI agent edits files and runs tests. Rules: plan first, small steps, git checkpoints, agent never edits tests, AI log mandatory. | Agent mode on, AGENTS.md in repo. |

Default when a task has no badge: the week's mode. Predict-then-run items are **always 🚫**.

Mode by week: W1 🧑‍🏫 · W2 🚫/🧑‍🏫 · W3 🧑‍🏫 · W4 🧑‍🏫 · W5 🚫/🧑‍🏫 · W6 🚫/🧑‍🏫 · W7 🤝 · W8 🤝 · W9 🤝 · W10 🤝→🤖 · W11 🤝 · W12 🤝 · W13 🤖. DU1–DU3 🧑‍🏫, DU4–DU5 🤝, project 🤖, checkpoints 🚫.

Why the split: evidence (Anthropic RCT 2026, Bastani PNAS 2025, Lehmann et al.) shows that *substituting* AI for practice harms unassisted skill, while *complementary* use (explanations) does not. The mental models (Python object model, NumPy memory model, floating point) must be in the student's head; everything after W6 is about owning results produced with tools.

---

## 2. 13-week overview

| W | Theme (CZ title) | Lecture notebooks | Lab | Homework | AI mode |
|---|---|---|---|---|---|
| 01 | **Start: nástroje, Git, AI a první Python** | `01a_uvod_nastroje_a_AI`, `01b_git`, `01c_python_prvni_kroky` | `01_cviceni` | – (setup tasks) | 🧑‍🏫 |
| 02 | **Jádro Pythonu: objekty, čísla, funkce, ladění** | `02a_objekty_a_kontejnery`, `02b_cisla_a_plovouci_carka`, `02c_funkce_a_rizeni_toku`, `02d_ladeni_a_chyby` | `02_cviceni` | – | 🚫/🧑‍🏫 |
| 03 | **Iterace, výjimky, ověřování, moduly** | `03a_iterace_a_comprehension`, `03b_vyjimky_a_overovani`, `03c_retezce_soubory_moduly` | `03_cviceni` | **DU1 released** (due W5) | 🧑‍🏫 |
| 04 | **Prostory jmen, closures a OOP pro vědce** | `04a_prostory_jmen_a_closures`, `04b_tridy` | `04_cviceni` | **DU2 released** (due W6) | 🧑‍🏫 |
| 05 | **NumPy I: pole v paměti, dtype, indexování, view/copy** | `05a_ndarray_a_dtype`, `05b_vytvareni_poli`, `05c_indexovani_a_masky`, `05d_view_a_copy` | `05_cviceni` (+ **Checkpoint 1**) | DU1 due | 🚫/🧑‍🏫 |
| 06 | **NumPy II: broadcasting, ufunc, lineární algebra** | `06a_broadcasting`, `06b_ufunc_a_redukce`, `06c_linearni_algebra` | `06_cviceni` | **DU3 released** (due W8); DU2 due | 🚫/🧑‍🏫 |
| 07 | **Matplotlib: vědecká grafika a první práce s AI** | `07a_anatomie_grafu`, `07b_rozlozeni_a_typy_grafu`, `07c_grafy_s_AI` | `07_cviceni` (+ **Checkpoint 2**) | – | 🤝 |
| 08 | **SciPy I: integrace, ODR, interpolace/fitování, optimalizace** | `08a_scipy_mapa_a_overovani`, `08b_ode_solve_ivp`, `08c_interpolace_a_fitovani`, `08d_optimalizace` | `08_cviceni` | **DU4 released** (due W10); DU3 due | 🤝 |
| 09 | **SciPy II: řídké matice, FFT** | `09a_ridke_matice`, `09b_fft` | `09_cviceni` | **DU5 released** (due W11) | 🤝 |
| 10 | **Inženýrství kódu: testy, typy, prostředí, práce s agentem** | `10a_testovani_pytest`, `10b_typy_a_kvalita`, `10c_prostredi_a_balicky`, `10d_prace_s_agentem` | `10_cviceni` | **Project released** (due exam period); DU4 due | 🤝→🤖 |
| 11 | **SymPy a pandas: symbolika jako orákulum, data** | `11a_sympy_zaklady`, `11b_sympy_analyza_a_rovnice`, `11c_sympy_do_numpy`, `11d_pandas_a_data` | `11_cviceni` | DU5 due | 🤝 |
| 12 | **Výkon: měření, model nákladů, Numba, Cython** | `12a_benchmarking_a_profilovani`, `12b_model_nakladu`, `12c_numba`, `12d_cython_strucne`, `12e_pripadova_studie_vzdalenosti`, `12f_pripadova_studie_graf` | `12_cviceni` | project work | 🤝 |
| 13 | **Paralelismus, MPI a nativní kód; uzavření** | `13a_paralelismus_koncepty`, `13b_numba_parallel`, `13c_mpi`, `13d_nativni_kod` (+ optional `13x_*`) | `13_cviceni` (project consultations) | project | 🤖 |
| exam | Project submission + oral defence | | | | 🚫 at defence |

Rationale for the main structural changes vs. the old syllabus:
- Floating point, verification (`assert`, finite differences) and modules move into weeks 2–3; `while` moves to W2.
- NumPy gets the full two weeks it needs (memory model and broadcasting were under-taught); file I/O moves next to pandas (W11).
- SciPy gets two weeks (ODE/fitting/optimisation were superficial and `solve_ivp`/`curve_fit` were absent; sparse+FFT deserve a week).
- Software engineering (W10) becomes the pivot to agentic work and releases the project.
- Performance/parallel/native shrink from 3 weeks to 2 (cost model and measurement instead of a 10-tool tour); raw C-API, Cython-OpenMP and cffi API mode become optional notebooks.

---

## 3. Assessment

### 3.1 Components (100 points)

| Component | Points | When | AI mode | Notes |
|---|---|---|---|---|
| Checkpoint 1 (Python object model + floats) | 10 | start of lab W5, 20 min, paper | 🚫 | gate: ≥ 5 points required (one retake in W6) |
| Checkpoint 2 (NumPy memory model, broadcasting, conditioning) | 10 | start of lab W7, 20 min, paper | 🚫 | gate: ≥ 5 points required (one retake in W8) |
| DU1–DU5 | 5 × 8 = 40 | see table §2 | DU1–3 🧑‍🏫, DU4–5 🤝 | each has +2 bonus; bonus only fills lost points (cap 40 total). Deadlines: Sunday 23:59 of the week stated as "due". |
| Final project + oral defence | 40 | released W10; due in exam period (date: teacher) | 🤖 (defence 🚫) | rubric §3.4 |
| Weekly labs | 0 | every week | week mode | not graded; self-checks give feedback; teacher spot-checks 1–2 students orally per lab (3 min). |

Pass: ≥ 51 points, both checkpoint gates met, project defended. Grade bands: teacher's decision (suggest 51–65 E/D…, or faculty standard). **Decision for the teacher:** whether labs should carry a small attendance/participation weight.

### 3.2 How homework is checked

1. **Format.** Each DU is a folder `DUn/` with `zadani.ipynb` (text + analysis/plots), `dun.py` (student's functions; skeleton provided with signatures and `raise NotImplementedError`), `tests/test_dun.py` (visible tests), `AI_LOG.md` (DU4+). Logic lives in the `.py` module so pytest can import it; the notebook imports from it, runs experiments and contains the written answers (markdown). From DU4 on the notebook must contain a section **"Ověření"** listing the independent checks used.
2. **Visible tests** (public, in the course repo) run in the student's repo CI on every push (badge). They cover the basic contract (signatures, reference values, invariants) and are deliberately not exhaustive.
3. **Hidden tests** (teacher's private repo) are run by the teacher after the deadline with a script (`grade.py` in the private repo: clone each student repo at the last commit before the deadline, copy hidden tests in, run `pytest --timeout=60 -q`, execute `zadani.ipynb` with `jupyter nbconvert --execute`, write a CSV). This is deterministic autograding (allowed by VŠB rules; no LLM grading).
4. **Human part.** Written answers in the notebook ("why does the error drop 4× per doubling?"), the "Ověření" section and the AI log are read by the teacher (≈ 3 points of 8 per DU). The oral spot-check can lower the grade if the student cannot explain or modify their code.
5. **Oral defence of DUs.** Every student defends at least one DU during the semester (5 min in a lab; random sampling announced one week ahead). 
6. **Submission infrastructure — recommendation:** GitHub Classroom was retired (Aug 2026). Use a **template repository `vvp-DU-template`** (public, created from `student_template/` in the course repo). Each student creates a **private** repo `vvp-DU` from it and adds the teacher (`Beremi`) as collaborator; the teacher keeps `students.csv` (name, GitHub login, repo URL). Students copy each `DUn/` folder from the course repo into their repo when released. **Decision for the teacher:** this vs. Classroom50 vs. LMS upload; the design assumes private template-based repos.

### 3.3 AI usage log

- From DU4 on and for the project: `AI_LOG.md` in the DU/project folder, template in `docs/AI_LOG_sablona.md`. Table with columns (exactly as in the docs template): Datum · Nástroj / model · K čemu (spec, kód, vysvětlení, test, review, ladění, text) · Klíčový prompt (zkráceně) · Výsledek (převzato / upraveno / odmítnuto) · **Jak ověřeno**. Plus 3 lines "co jsem se naučil/a o práci s AI". "Nepoužil/a jsem AI" is a valid log.
- DU1–3 (tutor mode): last markdown cell of `zadani.ipynb` titled **"Použití AI"** with 1–3 sentences (what was asked, in tutor mode).
- The log satisfies VŠB rule Čl. 4.2 (disclosure). Undisclosed use is an integrity violation; disclosed, verified use in the allowed mode is legitimate.

### 3.4 Final project rubric (40 points)

"Numerický mini-balík": a small installable package + report notebook + tests + CI, built with an agentic workflow. Topics menu and full spec: `04_outlines/week_10.md` §Project and `projekt/zadani.md`.

| Criterion | Points | Evidence |
|---|---|---|
| Specification and tests | 10 | `README` spec (inputs/outputs/shapes/tolerances), test suite with ≥ 3 independent oracle types (analytic, convergence order, invariant/property, reference library); tests not written by the agent (or rewritten and justified) |
| Correctness evidence | 10 | `report.ipynb`: convergence plots with observed order, invariants, comparison with SciPy; honest discussion of limits |
| Performance evidence | 5 | profile before/after, one measured optimisation, scaling plot, verification that fast = correct |
| Code quality and reproducibility | 5 | `pyproject.toml` + `uv.lock`, src layout, ruff/mypy clean, green CI, AGENTS.md, AI_LOG.md, "Restart & Run All" works |
| Oral defence (10 min, 🚫) | 10 | explain a random function, make a live modification (e.g. add a method / change a boundary condition), predict the effect before running; the defence can override the total downwards |

### 3.5 Checkpoints

Paper (or locked lab PC), 20 minutes, 8–10 short items, AI-free. Item types: "predict the output / error", "predict the shape/dtype/whether memory is shared", "which line is wrong and why", one short calculation (e.g. "how many iterations until the error is below 1e-6 if it drops 4× per step"). A **public sample** with answers lives in `Week_05/kontrolni_test_1_ukazka.md` and `Week_07/kontrolni_test_2_ukazka.md` (implementers write these); the real item banks (3 variants each) go to `_solutions/kontrolni_testy/`.

---

## 4. AI tools, setup and policy

### 4.1 Recommended tools (all free for VŠB students; status Nov 2026, **re-verify Jan 2027**)

| Role | Primary | Fallback |
|---|---|---|
| IDE assistant (completions, chat, agent mode, code review) | **GitHub Copilot Student** (GitHub Education verification; unlimited completions; agent mode; Copilot CLI; small monthly AI-credit allowance) | Copilot Free (opt out of training in settings) while verification is pending |
| Chat tutor (explanations, Study/Learning mode) | **Microsoft 365 Copilot Chat** via `osCislo@vsb.cz` (enterprise data protection) — **teacher must confirm availability with VŠB CIT** | ChatGPT Free (Study Mode), Claude Free (Learning mode), Gemini (Google AI Plus student year — must be claimed by 31 Dec 2026) |
| Agent CLI (W10+, optional) | **GitHub Copilot CLI** (`copilot`, then `/login`; included in Student plan; needs Node 22 — provided by the devcontainer) | Codex CLI with ChatGPT Free login; Antigravity CLI |
| Privacy-first option | local model via Ollama (e.g. Qwen2.5-Coder-7B) on own laptop | – |

Not recommended: hosted DeepSeek (NÚKIB warning), Cursor/Windsurf (student offers ended, no advantage). Nothing in the course requires a paid tool; every AI-assisted task is solvable without AI (slower).

### 4.2 Setup steps (lab W1, with checklist in `docs/nastaveni_AI.md`)

1. GitHub account with **2FA**; apply for GitHub Education (ISIC with date or study confirmation from the VŠB portal); activation may take up to 72 h → students are told in December / week 0.
2. Enable Copilot in VS Code (Codespaces has the extensions preinstalled); verify with a chat question.
3. Privacy: ChatGPT/Claude → turn off "improve the model"; Gemini → Keep Activity off; Copilot Free → opt out of training. Never paste personal data, credentials or unpublished research data.
4. Toggle inline suggestions: status-bar Copilot icon → "Disable completions" (default **off** in the repo settings until W7).
5. Learn how to open Chat in "Ask" vs "Agent" mode and how to select a Study/Learning mode or paste `docs/tutor_prompt.md`.
6. Codespaces quota: 180 core-hours/month for students = 90 h on 2 cores; stop Codespaces when idle.

### 4.3 Course AI policy (outline; full Czech text in `docs/pravidla_AI.md`, based on `02_ai_landscape.md` §5.4)

1. Modes 🚫/🧑‍🏫/🤝/🤖 per task; a task without a badge takes the week's mode (§1.3). 2. Checkpoints and oral defences are AI-free. 3. Transparency: AI log (§3.3); disclosed use in the allowed mode is legitimate, undisclosed use is fraud (VŠB TUO_LEG_24_002 Čl. 4.2). 4. Responsibility: you must understand, explain and modify every line without AI; failure at defence lowers the grade regardless of functionality. 5. Verification: numerical results verified independently of AI; AI must never edit tests or loosen tolerances to pass. 6. Data protection (Čl. 4.4). 7. Equal access: everything doable with free tools; opting out of AI is allowed. 8. Teachers do not use AI to grade (Čl. 5.4); pytest autograding is deterministic, not AI. 9. The course rules are the operative rules per Čl. 2.3.

### 4.4 AGENTS.md / copilot-instructions (repo root; implementer: WP0)

Content (English, adapted from `02_ai_landscape.md` §5.5): who the students are; the four modes and what the agent may do in each ("in 🧑‍🏫 mode do not write solution code; explain, ask guiding questions"); environment with **exact versions from `uv.lock`** (Python 3.14, NumPy ≥ 2.5, SciPy ≥ 1.18, Matplotlib ≥ 3.11, pandas ≥ 3.1, SymPy ≥ 1.14, Numba ≥ 0.68); current-API rules (`np.trapezoid`, `np.isin`, `scipy.fft`, sparse *arrays* with `@`, `default_rng`, `matplotlib.colormaps[...]`, `solve_ivp`, `CubicSpline`); how to work (plan first, small diffs, modules not notebooks, run `pytest -q`, "Restart & Run All"); numerical rules (no float `==`, `solve` not `inv`, tolerances justified, state convergence order, stiffness); tests (never modify/skip/loosen; oracles independent of implementation); performance (profile first); honesty (look for errors when asked "is this correct", say "not sure", no invented APIs/packages); safety (no new packages without asking, no secrets); remind about `AI_LOG.md`; **repo map** (Week_XX layout, `src/vvp` helpers, `tmp/` for generated files). `.github/copilot-instructions.md` = "Follow /AGENTS.md." `CLAUDE.md` = `@AGENTS.md`. The student template ships a shorter `AGENTS.md` for their own repo (W10 teaches them to extend it).

---

## 5. Repository and infrastructure specification

### 5.1 Final layout

```
vvp/
├── README.md                      # course map, quick start, link to policy, week table
├── AGENTS.md  CLAUDE.md  .github/copilot-instructions.md
├── LICENSE
├── pyproject.toml  uv.lock        # the course environment (uv project) + src/vvp helpers
├── .python-version                # 3.14
├── .pre-commit-config.yaml        # ruff, ruff-format, nbstripout
├── .gitignore
├── .devcontainer/{devcontainer.json, Dockerfile, setup.sh}
├── .vscode/{settings.json, extensions.json}
├── .github/workflows/ci.yml
├── docs/
│   ├── pravidla_AI.md             # course AI policy (Czech)
│   ├── nastaveni_AI.md            # setup checklist (Copilot Student, 2FA, privacy toggles)
│   ├── tutor_prompt.md            # system prompt for 🧑‍🏫 mode
│   ├── ai_tahak.md                # prompting protocol & templates (spec, plan, review, adversarial review)
│   ├── overovaci_checklist.md     # verification checklist (numerics)
│   ├── review_checklist.md        # reviewing code you did not write
│   ├── checklist_grafu.md         # figure checklist
│   ├── AI_LOG_sablona.md
│   └── odevzdavani.md             # how DUs are submitted and graded
├── projekt/{zadani.md, temata.md, rubrika.md}
├── student_template/              # content of the vvp-DU-template repo (teacher pushes it as a template repo)
│   ├── README.md  AGENTS.md  AI_LOG.md  pyproject.toml  .gitignore  .python-version
│   ├── .devcontainer/{devcontainer.json, Dockerfile, setup.sh}   # same image; setup.sh also clones/updates the course repo into kurz/
│   ├── .github/workflows/tests.yml                               # runs visible tests on push
│   └── .vscode/settings.json
├── src/vvp/{__init__.py, verify.py, bench.py, figcheck.py}  tests/test_vvp.py
├── tools/strip_solutions.py       # generates public notebooks/skeletons from masters in _solutions/
├── Week_01/ … Week_13/            # see §5.2
└── _solutions/                    # GITIGNORED; teacher moves it to the private repo vvp-solutions
```

Old files: **delete every existing notebook, data file and `requirements-week11.txt`**; history stays in git and in the archived branches. The teacher creates `AR2025/2026` from `master` before merging `rework-LS2627`. Keep `LICENSE`. Keep and move: `Week_08/butterfly_noise.wav` → `Week_09/data/`, `Week_09/aku.csv` → `Week_11/data/`, `Week_13/pruchod_grafem.{c,h}` → `Week_13/c/`. Delete `imdb_top_10000.txt`, `Week_10/mujbalik/`, `Week_10/ukol_jednotkove_testy/` (its idea is reborn in `Week_10/statistiky/`).

### 5.2 Week folder pattern

```
Week_XX/
├── XXa_nazev.ipynb, XXb_nazev.ipynb, …    # lecture notebooks (letters a, b, c…)
├── XX_cviceni.ipynb                       # lab notebook (renamed from XX_ukoly)
├── data/                                  # inputs + generate_*.py (reproducible, seeded)
├── tmp/                                   # created at runtime for generated files; gitignored
├── DUn/                                   # only in weeks 03, 04, 06, 08, 09
│   ├── zadani.ipynb  dun.py  tests/test_dun.py  (AI_LOG.md from DU4)  data/
└── (week-specific .py helpers, C sources, sample checkpoint .md)
```

Naming: lowercase ASCII, underscores, no diacritics in file names. Czech titles inside the notebooks have diacritics.

### 5.3 Environment: `pyproject.toml` (uv project) — the one tool choice is **uv**

```toml
[project]
name = "vvp"
version = "2027.0"
requires-python = ">=3.14,<3.15"
dependencies = [
  "numpy>=2.5", "scipy>=1.18", "matplotlib>=3.11", "pandas>=3.1", "sympy>=1.14",
  "numba>=0.68", "cython>=3.3", "numexpr>=2.14", "h5py>=3.16", "networkx>=3.7",
  "mpi4py>=4.1", "cffi>=2.1", "threadpoolctl>=3.6",
  "ipykernel", "jupyter", "ipywidgets", "ipympl", "nbconvert", "nbclient",
  "pytest>=9", "pytest-timeout", "hypothesis>=6", "nbmake",
  "mypy>=1.17", "ruff>=0.14", "line_profiler>=5", "scalene>=2.4", "pre-commit", "nbstripout",
]
[build-system]
requires = ["hatchling"]; build-backend = "hatchling.build"
[tool.hatch.build.targets.wheel]
packages = ["src/vvp"]
[tool.ruff]
line-length = 100
target-version = "py314"
[tool.ruff.lint]
select = ["E", "F", "I", "B", "NPY", "UP", "W"]
ignore = ["E501"]           # long lines in notebooks are tolerated
[tool.ruff.lint.per-file-ignores]
"*.ipynb" = ["E402", "F401", "F811", "B018"]   # imports mid-notebook, expression statements
[tool.pytest.ini_options]
testpaths = ["tests", "Week_*"]
norecursedirs = [".venv", "_solutions", "tmp", "student_template"]
timeout = 120
```
`uv lock` produces `uv.lock`; `setup.sh` runs `uv sync --frozen` and registers the kernel. Exact lower bounds are set at implementation time from the lock (the versions above match the local test env: Python 3.14.7, NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2, pandas 3.1.0, SymPy 1.14.0, Numba 0.68.1, Cython 3.3.1). **Do not move to Python 3.15** (Numba wheels lag). No `seaborn`, no `sphinx`, no `snakeviz`, no `graphviz` Python package (networkx draws with matplotlib).

### 5.4 Devcontainer

- `Dockerfile`: `FROM python:3.14-slim-trixie` (pin the patch version at implementation time); apt: `build-essential gfortran git graphviz libopenmpi-dev openmpi-bin pkg-config curl ca-certificates`; `COPY --from=ghcr.io/astral-sh/uv:0.9 /uv /usr/local/bin/uv` (pin). **Drop** texlive (mathtext is enough; the `usetex` demo is removed) and ffmpeg (animations use `to_jshtml()`).
- `devcontainer.json`: `"build": {"dockerfile": "Dockerfile"}`, `hostRequirements.cpus: 2`, feature `ghcr.io/devcontainers/features/node:1` `{version: "22"}` (for Copilot CLI), `containerEnv`: `OMPI_ALLOW_RUN_AS_ROOT=1`, `OMPI_ALLOW_RUN_AS_ROOT_CONFIRM=1`, `OMPI_MCA_rmaps_base_oversubscribe=1`, `UV_LINK_MODE=copy`, `PYTHONDONTWRITEBYTECODE=1`; `onCreateCommand`/`updateContentCommand`: `bash .devcontainer/setup.sh`; extensions: `ms-python.python`, `ms-python.vscode-pylance`, `ms-toolsai.jupyter`, `charliermarsh.ruff`, `GitHub.copilot`, `GitHub.copilot-chat`, `mhutchie.git-graph`, `github.vscode-pull-request-github`; settings as in §5.5.
- `setup.sh`: `uv sync --frozen`; `uv run python -m ipykernel install --user --name vvp --display-name "Python (vvp .venv)"`; `npm install -g @github/copilot || true` (best effort); `mkdir -p` nothing else. Student template's `setup.sh` additionally: `git clone https://github.com/Beremi/vvp kurz || git -C kurz pull --ff-only` and `uv pip install -e kurz` (so `vvp.verify` etc. are importable), and prints a reminder to run `copilot` + `/login`.
- Codespaces run as root → the OMPI variables above are required (verify in a fresh Codespace; see week 13).

### 5.5 `.vscode/settings.json` (both repos)

```jsonc
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.terminal.activateEnvironment": true,
  "python.analysis.typeCheckingMode": "basic",
  "[python]": { "editor.defaultFormatter": "charliermarsh.ruff", "editor.formatOnSave": true },
  "notebook.formatOnSave.enabled": false,          // students format cells explicitly (taught W1)
  "notebook.lineNumbers": "on",
  "jupyter.askForKernelRestart": false,
  "editor.inlineSuggest.enabled": false,           // AI completions OFF until week 7 (students toggle)
  "chat.useAgentsMdFile": true,
  "github.copilot.chat.codeGeneration.useInstructionFiles": true,
  "git.autofetch": true,
  "files.exclude": { "**/__pycache__": true, "**/.pytest_cache": true }
}
```
No theme, font, autosave or aggressive formatting. `extensions.json` recommends the same list as the devcontainer.

### 5.6 `.gitignore`

Standard Python template (`__pycache__/`, `*.py[cod]`, `.venv/`, `.pytest_cache/`, `.ruff_cache/`, `.mypy_cache/`, `.hypothesis/`, `.ipynb_checkpoints/`, `build/`, `dist/`, `*.egg-info/`) plus course-specific: `tmp/`, `**/tmp/`, `_solutions/`, `*.so`, `*.pyd`, `*.prof`, `*.lprof`, `profile.html`, `*.h5`, `*.npz` (except under `data/` → `!**/data/*.npz`), `.env`. Student template adds `kurz/`. Do **not** ignore `.gitignore` itself (the old file did, three times).

### 5.7 CI (`.github/workflows/ci.yml`)

Jobs on push/PR to `master`:
1. `lint`: `uv sync --frozen`; `uv run ruff check .`; `uv run ruff format --check src tools Week_*`.
2. `unit`: `uv run pytest tests -q` (helpers) and `uv run pytest --collect-only -q Week_*/DU*/tests` (visible tests must at least collect).
3. `notebooks` (matrix `week: [01 … 13]`): apt `openmpi-bin libopenmpi-dev gfortran graphviz`; `uv run pytest --nbmake --nbmake-timeout=900 "Week_${week}/"` — executes every notebook top-to-bottom; intentional errors and student-only cells are handled by tags (§7.6). Runtime budget: ≤ 10 min per week job.
4. `pages` (optional, teacher decision): execute lecture notebooks with `jupyter nbconvert --execute --to html` into `site/` and deploy to GitHub Pages so students can read notebooks with outputs without running them.

The private `vvp-solutions` repo has its own CI that runs the master notebooks (with solutions) and the hidden tests against the solution modules.

### 5.8 README structure

1. Title "Vědecké výpočty v Pythonu (LS 2026/27)" + Codespaces badge (points to the **student template**, not this repo) + CI badge. 2. "Jak kurz funguje" (3 bullets: one Codespace on your `vvp-DU`, course materials in `kurz/`, labs with self-checks, DUs with tests). 3. "Rychlý start" (5 steps). 4. "Pravidla AI" (summary + link to `docs/pravidla_AI.md`). 5. "Hodnocení" (table §3.1). 6. Week table (W, theme, notebooks, DU). 7. "Nástroje" (uv, ruff, pytest, Copilot). 8. Poděkování (keep the two source projects). Keep the README under 200 lines; details go to `docs/`.

---

## 6. Shared helper package `src/vvp` (implemented by WP0; API fixed here so other packages can use it)

```python
# vvp/verify.py
def observed_order(h: Sequence[float], err: Sequence[float]) -> float:
    """Least-squares slope of log(err) vs log(h) (≈ convergence order p). Ignores err==0 entries."""
def convergence_table(h, err, *, label_h="h", label_err="chyba") -> str:
    """Formatted table: h, err, ratio err[i-1]/err[i], local order log(ratio)/log(h[i-1]/h[i])."""
def assert_order(h, err, expected: float, tol: float = 0.25) -> None:
    """AssertionError with Czech message if |observed_order - expected| > tol."""
def assert_close(a, b, *, rtol=1e-7, atol=0.0, msg="") -> None:
    """Thin wrapper over np.testing.assert_allclose with a Czech message prefix."""

# vvp/bench.py
def bench(func, *args, repeat: int = 7, number: int | None = None, warmup: int = 1, **kwargs) -> float:
    """Best-of-`repeat` wall time per call in seconds (perf_counter); auto-picks `number` so one measurement ≥ 20 ms."""
def scaling(make_args, func, sizes: Sequence[int], **bench_kw) -> tuple[np.ndarray, np.ndarray]:
    """Return (sizes, times) running bench(func, *make_args(n)) for each n."""
def fit_exponent(sizes, times) -> float:
    """Slope of log(times) vs log(sizes)."""

# vvp/figcheck.py
def check_figure(fig, *, n_axes=None, xlabel=True, ylabel=True, title=False, n_lines=None,
                 legend=False, xscale=None, yscale=None, aspect_equal=False) -> None:
    """AssertionError with a Czech message naming the first failing property; prints '✅ Graf splňuje kontrolu' otherwise."""
```
Notebooks import these as `from vvp.verify import observed_order` etc. (installed editable by `uv sync`). DU tests must **not** import `vvp` (student repos only have it if `kurz/` was installed) — DU tests are self-contained.

---

## 7. Global conventions for implementers (binding)

### 7.1 Notebook structure template (lecture notebooks)

```
[md] # XXa · <Český název>                       ← H1, exactly one per notebook
     > 🧑‍🏫 **Režim AI: AI jako tutor.** Jedna věta, co to znamená pro tento notebook.   ← badge line (emoji + bold)
     **Týden XX · přednáška · ~NN min**  (one line)
[md] ## Cíle
     Po projití tohoto notebooku umíš:
     - … (3–6 bullets, each starts with a verb: "vysvětlit", "předpovědět", "napsat", "ověřit")
     **Předpoklady:** odkazy na předchozí notebooky, formát (→ 02b §3).
[md] ## 1. <Sekce>      ← numbered H2; subsections ### 1.1
     … content cells (markdown + code alternating; a code cell never longer than ~25 lines)
[md] ## Shrnutí
     - 4–8 bullets, each one fact the student should remember
[md] ## Ověř se
     3–6 short questions in markdown (answers under <details>) **or** a code cell with asserts the student completes.
```
Lab notebooks: H1 `# XX · Cvičení: <téma>`, badge line, "Jak pracovat s cvičením" (3 lines: do ⭐ core tasks in the lab, ➕ extras at home; each task has a self-check; AI badge per task), then `## 1. <Téma>` sections with tasks `### 1.1 ⭐ <Název úkolu>` (🚫/🧑‍🏫/🤝 badge inline after the name), task text, one or more answer cells containing a stub, then a **self-check cell** (tag `needs-solution`, see §7.6). End with `## Co dál` (links to DU / next week).

DU notebooks: H1 `# DUn · <Název>`, badge, **"Instrukce k odevzdávání"** (standard text from `docs/odevzdavani.md`, short; absolute deadline is a placeholder `**Termín:** viz LMS`), "Motivace", numbered parts, "Ověření" (DU4+), "Bonus", "Použití AI" (DU1–3) — and the `dun.py` skeleton with NumPy-style docstrings and `raise NotImplementedError("TODO")`.

### 7.2 Language rules

- **Prose: Czech with full diacritics**, second person singular ("spusť", "všimni si"), informal but precise. Technical terms: use the glossary (§9); the first occurrence gives the English term in parentheses.
- **Code identifiers (variables, functions, classes, modules, file names): English**, PEP 8 (`snake_case`, `PascalCase`). Rationale: the ecosystem, type names and AI tools are English; mixed naming was a recurring smell in the old materials. Czech strings are fine in `print()` output and plot labels (labels with units: `"čas t [s]"`).
- **Comments and docstrings: Czech.** Docstrings use NumPy style with **English section headers** (`Parameters`, `Returns`, `Raises`, `Examples`) so tooling parses them.
- Tests: function names English (`test_heron_sqrt_converges`), assertion messages Czech.
- No emoji in code; emoji only in the markdown boxes of §7.3.

### 7.3 Markdown box patterns (exact)

Every box is a blockquote starting with an emoji and a bold label. Use only these:

| Box | Pattern | Use |
|---|---|---|
| Predict-then-run | `> 🔮 **Odhadni, pak spusť.** Než spustíš následující buňku, napiš si (na papír nebo do buňky níže), co vypíše nebo jaká chyba nastane.` → code cell → `<details><summary>💡 Vysvětlení</summary>\n\n…\n\n</details>` | 🚫 always; W2–W6 heavily |
| AI trap | `> 🪤 **AI past.** Tento kód napsal asistent na zadání „…“. Vypadá správně a běží. Najdi chybu, než se podíváš na vysvětlení.` → code cell (runs; silently wrong, or tagged `raises-exception`) → `<details><summary>🔍 Kde je chyba?</summary>…</details>` → optionally a cell with the test that catches it | ≥ 1 per week from W2 |
| Prompt exercise | `> 🤖 **Prompt cvičení.** Napiš asistentovi zadání podle šablony (Kontext · Úkol · Omezení · Ověření). Výsledek ověř: … Zapiš do AI logu.` | W7+ |
| Tutor hint | `> 🧑‍🏫 **Zeptej se tutora.** Např.: „Vysvětli mi, proč …“ (ne „napiš mi …“).` | W1–W6 |
| Warning | `> ⚠️ **Pozor.** …` | pitfalls |
| Numerics moment | `> 🧮 **Numerika.** …` | the numerics thread; ≥ 1 per notebook where relevant |
| Intentional error | `> 💥 **Tato buňka záměrně skončí chybou.** Přečti si traceback odspodu.` placed right before a cell tagged `raises-exception` | |
| Version note | `> 🕰️ **Verze.** V NumPy < 2.0 … ; AI modely to často neví.` | API changes |

`<details>` blocks need a blank line after `<summary>` for markdown to render inside.

### 7.4 Self-check cells (labs) and asserts

- Pattern: a code cell immediately after the answer cell(s):
  ```python
  # --- Kontrola ---
  assert callable(heron_sqrt), "Funkce heron_sqrt není definovaná."
  assert abs(heron_sqrt(2.0, 20) - 2**0.5) < 1e-12, "heron_sqrt(2, 20) není dost přesné: zkontroluj iteraci x = (a/x + x)/2."
  print("✅ V pořádku")
  ```
- Messages in Czech, say **what was expected** and give a hint, not the solution. Floats always via tolerance (`math.isclose`, `np.testing.assert_allclose`, `vvp.verify.assert_close`). Use `np.testing.assert_array_equal` for integer/bool arrays.
- Predict-then-run quizzes in labs use a prediction dict: the student fills `predictions = {"a": "view", "b": "copy", ...}` and the check cell compares with computed truth and prints which items were wrong (without revealing the right answer until a second `<details>`).
- Self-check cells get the tag `needs-solution` (§7.6).

### 7.5 Outputs, seeds, figures, runtime

- **Outputs are NOT stored in git** (nbstripout in pre-commit; CI fails if a notebook contains outputs). Reasons: predict-then-run needs hidden outputs, clean diffs. Readable rendered copies come from the optional Pages job (§5.7).
- Random numbers: **always** `rng = np.random.default_rng(42)` (module-level in the first code cell that needs it; seed 42 everywhere unless the text explains a different seed). Python `random`: `random.Random(42)`. Never the legacy `np.random.*` API except inside an explicit 🪤/🕰️ box.
- Figures: `fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")` (OO API; pyplot state API only in the one comparison cell in 07a). Always axis labels (with units where physical), title optional, legend when > 1 series, `viridis`/`cividis` for sequential, `RdBu_r` for diverging, no `jet`. Do not end a cell with a bare `fig`/`ax` expression (double display); no `plt.show()` needed. Saved files go to `tmp/` (create with `Path("tmp").mkdir(exist_ok=True)`), never to the week folder root. Close figures in loops (`plt.close(fig)`).
- Imports: standard aliases `np`, `plt`, `sp` = **scipy** only in week 8–9 and `sp` = **sympy** only in week 11 — to avoid the old clash, write `import scipy` submodules explicitly (`from scipy import integrate, optimize`) and `import sympy as sym` in W11. `pandas as pd`.
- Runtime budget per notebook on 2 cores: lecture ≤ 60 s, lab (with solutions) ≤ 90 s, DU tests ≤ 30 s, DU notebook ≤ 120 s; **exceptions**: 12e/12f ≤ 240 s, 13b/13c ≤ 180 s. Benchmark loops must use the `vvp.bench` helper and small sizes; heavy cells say so in a ⚠️ box.
- Files generated by cells (`%%writefile`, `savefig`, `np.save`) go to `Week_XX/tmp/` (gitignored) — create the directory in the first cell: `from pathlib import Path; TMP = Path("tmp"); TMP.mkdir(exist_ok=True)`. Notebooks assume the working directory is the week folder (VS Code default: notebook's folder).
- Shell commands: Linux/Codespaces assumed; say so once in W1; use `{sys.executable} -m …` instead of bare `python`/`pytest` in `!` cells.
- Cell size: ≤ 25 lines of code; one idea per cell. Markdown cells ≤ ~15 lines; split long explanations.

### 7.6 Run-everything rule and cell tags

Every public notebook must execute top-to-bottom in the course env without error (CI, §5.7). Mechanism = **cell tags** (notebook JSON `metadata.tags`):
- `raises-exception` — the cell is expected to raise (intentional errors). Always preceded by the 💥 box. nbclient/nbmake accept the error and continue.
- `skip-execution` — not run in CI (interactive-only cells: `%matplotlib widget`, `%%cython` builds that take > 60 s, `!mpirun` if `mpirun` is missing — prefer a runtime guard over this tag).
- `needs-solution` — course-specific: cells that only make sense once the student has filled in the task (self-checks, DU analysis cells). `tools/strip_solutions.py` converts this tag to `skip-execution` in the **public** copy and leaves it alone in the **master** copy, so masters are fully verified in the private CI and public notebooks still run.

Single-source workflow for labs and DUs: implementers write the **master** version (with solutions) under `_solutions/Week_XX/…` (same file names) and run `uv run python tools/strip_solutions.py _solutions/Week_XX --out Week_XX` which (a) deletes everything between the markers `# --- ŘEŠENÍ ---` and `# --- KONEC ŘEŠENÍ ---` in code cells and `.py` files, replacing it with `...  # TODO: doplň` (notebooks) or `raise NotImplementedError("TODO")` (modules), (b) removes markdown cells tagged `solution-note` (teacher notes), (c) retags `needs-solution` → `skip-execution`. **Implementers must run both the master (full) and the generated public notebook before delivering.** Teacher solution material therefore lives only in `_solutions/` (gitignored), to be committed to the private repo `vvp-solutions`.

### 7.7 Kernel/metadata

`"kernelspec": {"name": "python3", "display_name": "Python (vvp .venv)", "language": "python"}`, `"language_info": {"name": "python"}` — nothing else (no version strings, no `execution_count`, no outputs). nbformat 4.5 with cell `id`s.

### 7.8 Cross-references and difficulty marks

- Reference format: `(→ 05d §2.1)` for notebook+section, `(→ Týden 08)` for a week, `(→ DU3)` for homework. Only reference **earlier** material in lectures; a forward reference is phrased "uvidíme v 08b".
- Lab tasks: ⭐ = core (do in lab), ➕ = extra (home), 🏆 = challenge. Difficulty words in outlines: trivial/easy/medium/hard.
- **⭐ budget (binding, from the pedagogy audit):** ⭐ total ≤ 65 min by the rubric (prediction item 1 min; short function from a formula 5; function + table/plot/self-check 10; multi-part study 15; prompt exercise 15; 🪤 block 5–7 per snippet; first agent task 25). Lower limits: ≤ 50 min with a 20-min checkpoint, ≤ 55 min with consultations. Demote ⭐ → ➕ in this order: (a) near-copy of a lecture cell, (b) near-copy of a DU part of the same/next week, (c) second instance of the same skill in one lab, (d) pure API tour. Always keep one 🚫 fundamentals task as ⭐, from W7 the week's AI exercise, and in W10/W13 the 🤖 task (placed early). Demote whole tasks only; no ⭐ task may depend on a ➕ one. "Jak pracovat s cvičením" states the total: `⭐ úlohy udělej na cvičení (dohromady asi NN min)`.
- **Samostudium:** lecture sections meant for home reading carry the heading suffix *(samostudium)* and are listed in the header line (`**Týden XX · přednáška · ~NN min · samostudium: §…**`); they are not examined in checkpoints.

### 7.9 AI live-demo robustness rule

Every in-lecture AI demo must be designed so that **both outcomes teach**: if the assistant is right, the verification confirms it (point: we verify); if it is wrong, the verification exposes it (point: we verify). Each demo therefore has (1) the exact prompt, (2) the independent check (test, analytic value, `allclose`, profile), (3) a "captured" fallback output stored in the notebook in a 🪤 box, so the lecture works offline and across model generations. Never ask an assistant "is this correct?" in a demo; ask "find the error" or "list three ways this could be numerically wrong".

---

## 8. Dependency map (what each week introduces → where it is relied on)

| Week | Introduces (first use) | Relied on by |
|---|---|---|
| 01 | VS Code/Jupyter, git basics, Codespaces, `uv run`, running pytest from the terminal, AI modes & setup, tutor prompting | all |
| 02 | names/objects/references, mutable vs immutable, list/tuple/set/dict, slicing, `+=` semantics, int/float/IEEE 754, `math.isclose`, `inf/nan`, precedence, `//`/`%`, `if/for/while`, `def`, `*args/**kwargs`, docstring + type-hint syntax, tracebacks, debugger, `breakpoint()` | 03 (exceptions, comprehension), 04 (scope), 05 (dtype/float in NumPy), DU1 |
| 03 | iterators/generators, comprehensions, `sorted(key=)`, `itertools`/`functools.cache`, `match` destructuring, exceptions (`try/except/else/finally`, `raise from`, custom exception class as 1-liner), `assert`, `warnings`, finite differences as oracle, **pytest as a user**, f-strings/format specs, `pathlib`, `open(encoding=)`, `csv`/`json`, own modules + `__name__`, `%timeit`/`%%time` | DU1 (module + tests), 04 (classes), 06/07 (fd convergence plot), 10 (pytest authoring), 12 (timing) |
| 04 | LEGB, closures/function factories, late binding, mutable default + `None` fix, class/`__init__`, class vs instance attrs, properties, `classmethod`, dunders (`__repr__`, arithmetic, `__matmul__`, `__getitem__`, `__iter__`, `__len__`, `__call__`), `NotImplemented`, inheritance + `super()`, custom exceptions, `@dataclass` (`field`, `frozen`), `total_ordering` | DU2, 05 (ufunc/`__array__` notion), 10 (`Self` typing, dataclasses in packages), 11 (expression trees vs SymPy) |
| 05 | ndarray memory model (shape/strides/dtype/contiguity), `finfo/iinfo`, NEP 50 promotion, overflow, `isclose/allclose` semantics, creation functions, `meshgrid(indexing=)`, `default_rng`, indexing/slicing/masks/`np.where`/`np.ix_`, view vs copy, `shares_memory`, in-place vs rebind, `out=` | 06+, DU3, checkpoint 2, 07 (fields on grids), 09 (indices for sparse assembly), 12 (strides/cache) |
| 06 | broadcasting rules, pairwise patterns, ufunc concept (`reduce/accumulate/at/outer`), reductions `axis/keepdims`, `bincount`, `einsum`, `np.trapezoid`, `solve`/`lstsq`/`norm`/`cond`/`eigh`/`svd(Vh)`/`qr`/`cholesky`, residual check, Hilbert conditioning | DU3, DU5, 08 (Vandermonde conditioning), 09 (sparse vs dense), 11 (SymPy→NumPy), 12 (vectorisation) |
| 07 | Matplotlib OO API, layouts, log-log convergence plot with reference slopes, errorbar, quiver/streamplot, pcolormesh/imshow(origin, extent), contour, colormaps, 3D, FuncAnimation, `rc_context`, figure checklist, **spec-then-generate**, compare outputs, figure critique, inline completions on | 08+ (all plots), DU4, DU5, project report |
| 08 | SciPy map, `scipy.special` (`eval_legendre`, `roots_legendre`, Bessel), **verification toolkit** (`observed_order`, oracles), `quad`/`trapezoid`/`simpson` + orders, `solve_ivp` (tolerances, stiffness, events, dense output), own Euler/RK4 + order, interpolation vs fitting, `CubicSpline`, Runge/Chebyshev, `Polynomial.fit`, `curve_fit`/`least_squares`, `minimize(_scalar)`, `root(_scalar)`, `OptimizeResult`, bracketing | DU4, 09 (manufactured solutions), 10 (order tests), 11 (jac from SymPy), project |
| 09 | sparse formats + array API, `diags_array`, `kron` Laplacian, `spsolve`/`splu`/`cg`/`gmres`, `eigsh(sigma=)`, `csgraph`, `scipy.fft` (`rfft`, normalisation, aliasing, windows), `scipy.signal` filters, spectral derivative, 2D FFT | DU5, 12f (graph CSR), project |
| 10 | pytest authoring (approx, allclose, raises, parametrize, fixtures, conftest), numerical test types, hypothesis, coverage, mutation by hand, type hints in depth + mypy, NumPy docstrings, ruff, pre-commit, `uv` project workflow, `pyproject.toml`, src layout, editable install, build, GitHub Actions, **agent protocol**, AGENTS.md authoring, AI_LOG, failure-mode catalogue | project, 11–13 labs (🤝/🤖 tasks), DU5 "Ověření" |
| 11 | SymPy (symbols/assumptions, `Rational` trap, simplify family, `.equals`, diff/integrate/limit/series, solve family + verification by substitution, `dsolve`, `Matrix.jacobian/hessian`, `lambdify`+`cse`, printers), symbolic→numeric pipeline, sycophancy exercise, pandas 3 (read_csv options, loc/iloc, `.str`, missing data, groupby, time series, CoW), array file I/O (`loadtxt/savez/h5py`) | project (optional oracle), DU2 comparison |
| 12 | benchmarking methodology, `vvp.bench`, scaling exponent, cProfile/line_profiler/scalene, cost model (boxing, temporaries, bandwidth, cache, SIMD/fastmath), hierarchy of fixes, "library first" (`pdist`), `@njit`/`vectorize`/`stencil`, typed lists, Cython memoryviews + `-a`, `cythonize`, wrapping C via `cdef extern`, case studies | 13, project performance part |
| 13 | Amdahl, strong/weak scaling, memory- vs compute-bound, GIL/free-threaded/subinterpreters, `concurrent.futures`, `shared_memory`, `prange` + races, MPI collectives, Codespaces `mpirun`, ABI, ctypes/cffi/Cython boundary checklist, binding map (nanobind, f2py, PyO3) | project (optional), IT4I |

Rule for implementers: **never use a concept before its week** (e.g., no `@dataclass` in W3, no type hints beyond `x: float` annotations before W10's deep dive is fine — simple annotations are used from W2 as "documentation"; no NumPy before W5 except the one-cell teaser in 01c; no matplotlib before W7 except `02b`'s single float-spacing plot and `03_cviceni`'s optional plot — **decision: no matplotlib before W7 at all**; tables printed with f-strings instead; no pytest authoring before W10 — only running given tests).

---

## 9. Glossary (CZ term to use consistently · EN · note)

| Czech (use this) | English | Note |
|---|---|---|
| pole (`ndarray`) | array | "matice" only for 2-D with LA meaning, "vektor" for 1-D in LA context |
| tvar pole (`shape`) | shape | |
| datový typ (`dtype`) | dtype | |
| rozšiřování tvarů (broadcasting) | broadcasting | first use: "broadcasting (rozšiřování tvarů)", then "broadcasting" |
| pohled (view) / kopie (copy) | view / copy | |
| souvislý v paměti | contiguous | |
| krok v paměti (stride) | stride | |
| univerzální funkce (ufunc) | ufunc | |
| redukce podél osy | reduction along axis | `axis` stays `axis` |
| maska (booleovská) | boolean mask | |
| pokročilé indexování (fancy indexing) | fancy indexing | |
| číslo s plovoucí řádovou čárkou (float) | floating-point number | then "float" |
| strojové epsilon | machine epsilon | |
| zaokrouhlovací chyba | rounding error | |
| katastrofické krácení | catastrophic cancellation | |
| přetečení / podtečení | overflow / underflow | |
| tolerance (relativní `rtol`, absolutní `atol`) | tolerance | |
| číslo podmíněnosti | condition number | |
| reziduum | residual | |
| řád konvergence (pozorovaný) | (observed) convergence order | |
| vyrobené řešení | manufactured solution | |
| orákulum (nezávislá kontrola) | oracle | |
| invariant / zákon zachování | invariant / conservation law | |
| tuhá (stiff) ODR | stiff ODE | ODR = obyčejná diferenciální rovnice |
| řídká / hustá matice | sparse / dense matrix | |
| odkaz (reference), alias | reference, alias | |
| měnitelný / neměnný (mutable / immutable) | mutable / immutable | |
| hashovatelný | hashable | |
| prostor jmen, obor platnosti | namespace, scope | |
| uzávěr (closure) | closure | |
| výjimka, traceback (výpis chyby) | exception, traceback | |
| aserce (`assert`) | assertion | |
| test, testovací sada, fixture, parametrizace | test, test suite, fixture, parametrize | |
| mutační test | mutation test | |
| ladění, ladicí program (debugger), bod přerušení (breakpoint) | debugging, debugger, breakpoint | |
| virtuální prostředí, zámek závislostí (lock file) | virtual environment, lock file | |
| balík (package), modul | package, module | |
| profilování, benchmark | profiling, benchmark | |
| vektorizace | vectorisation | |
| JIT překlad | JIT compilation | |
| vlákno / proces | thread / process | |
| asistent (chatovací), agent | assistant, agent | "agent" = tool that edits files and runs commands |
| prompt, kontextový soubor (`AGENTS.md`) | prompt, context file | |
| režim AI (🚫/🧑‍🏫/🤝/🤖) | AI mode | |
| AI log (`AI_LOG.md`) | AI usage log | |
| servilnost modelu (sycophancy) | sycophancy | |
| zastaralé API | deprecated/outdated API | |
| kontrolní test | checkpoint | |
| domácí úkol (DU) | graded homework | |
| cvičení | lab | |
| ústní obhajoba | oral defence | |

---

## 10. Work-package split for parallel implementation

Each package is self-contained given this document + its week outlines. WP0 should start first (others depend on `src/vvp` signatures and `tools/strip_solutions.py`, but those APIs are fixed above, so packages can run in parallel and integrate at the end).

| WP | Scope | Creates | Deletes |
|---|---|---|---|
| **WP0 Infra** | README, `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, `pyproject.toml`, `uv.lock`, `.python-version`, `.pre-commit-config.yaml`, `.gitignore`, `.devcontainer/*`, `.vscode/*`, `.github/workflows/ci.yml`, `docs/*` (all 9 files), `projekt/*` (3 files, content from `04_outlines/week_10.md`), `student_template/*`, `src/vvp/*` + `tests/test_vvp.py`, `tools/strip_solutions.py` | `.devcontainer/requirements-week11.txt`, old `.vscode/settings.json`, old `.gitignore`, old README |
| **WP1 W1–2** | `Week_01/{01a,01b,01c,01_cviceni}`, `Week_02/{02a,02b,02c,02d,02_cviceni}`, `_solutions/Week_01`, `_solutions/Week_02` masters | all old `Week_01/*`, `Week_02/*` |
| **WP2 W3–4** | `Week_03/{03a,03b,03c,03_cviceni, priklad_testu/, DU1/}`, `Week_04/{04a,04b,04_cviceni, DU2/}`, masters + hidden tests in `_solutions/` | all old `Week_03/*`, `Week_04/*` (incl. `DU1.ipynb`, `DU2.ipynb`) |
| **WP3 W5–6** | `Week_05/{05a,05b,05c,05d,05_cviceni, kontrolni_test_1_ukazka.md}`, `Week_06/{06a,06b,06c,06_cviceni, DU3/}`, `_solutions/kontrolni_testy/test1_*.md` (3 variants), masters, hidden tests | all old `Week_05/*`, `Week_06/*` |
| **WP4 W7–8** | `Week_07/{07a,07b,07c,07_cviceni, kontrolni_test_2_ukazka.md}`, `Week_08/{08a,08b,08c,08d,08_cviceni, DU4/ (incl. data/generate_kyvadlo.py + csv)}`, `_solutions/kontrolni_testy/test2_*.md`, masters, hidden tests | all old `Week_07/*`, `Week_08/*` except `butterfly_noise.wav` (moved by WP5) |
| **WP5 W9 + W11** | `Week_09/{09a,09b,09_cviceni, data/butterfly_noise.wav, DU5/}`, `Week_11/{11a,11b,11c,11d,11_cviceni, data/aku.csv, data/generate_senzory.py, data/senzory.csv}`, masters, hidden tests | old `Week_09/*` (incl. `imdb_top_10000.txt`), moves the two data files |
| **WP6 W10 + project** | `Week_10/{10a,10b,10c,10d,10_cviceni, numkit/ (package), statistiky/ (task + mutants + check_mutants.py), messy/ (ruff task files)}`, `projekt/*` content review (WP0 creates files from the outline; WP6 owns the text), masters | all old `Week_10/*` |
| **WP7 W12–13** | `Week_12/{12a…12f,12_cviceni, workload.py}`, `Week_13/{13a,13b,13c,13d,13x_cython_openmp_volitelne,13x_c_api_volitelne,13_cviceni, c/pruchod_grafem.{c,h}, c/pruchod_grafem_cdef.h}`, masters | all old `Week_11/*`, `Week_12/*`, `Week_13/*` (keep the two C files, moved) |

Integration checklist (after all WPs): `uv sync`; `uv run ruff check .`; `uv run pytest tests`; `uv run pytest --nbmake Week_*/`; run `tools/strip_solutions.py` for every week and diff against the committed public files (must be identical); grep for forbidden APIs (`np.random.rand`, `np.random.seed`, `fftpack`, `csr_matrix`, `odeint`, `interp1d`, `np.trapz`, `polyfit`, `setup.py`, `Axes3D`, `cmap="jet"`, `get_cmap`, `todense`, `nopython=True`) outside 🪤/🕰️ boxes; grep for `np.float_`, `np.NaN`, `np.in1d`, `row_stack`, `np.string_` (must be absent).
