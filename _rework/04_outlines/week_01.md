# Week 01 — Start: nástroje, Git, AI a první Python

**Work package:** WP1. **AI mode:** 🧑‍🏫 (setup week; the lab includes the first tutor-mode exercise).
**Prerequisites:** none. **Lecture:** 01a (35 min) + 01b (35 min) + 01c (20 min). **Lab:** `01_cviceni.ipynb`.

## Learning goals
- Explain how the course works (two phases, four AI modes, assessment, where materials live) and set up the whole toolchain: GitHub + 2FA + Education, Copilot Student (or Free fallback), Codespace on own `vvp-DU` repo, kernel selection, privacy toggles.
- Use git for a solo workflow by hand: init/clone, stage, commit, branch, merge, resolve a conflict, read `git diff` and `git log`; understand how notebooks behave in git.
- Run a notebook cell, a `.py` script and `pytest` from the terminal; restart & run all.
- Write and run first Python: `print`, variables, `import math`, `help`, a function; format a cell.
- Use an assistant in tutor mode correctly (explain, don't solve) and recognise why verification matters (live demo).

## Reuse / fix notes (from the reviews)
- Reuse `01a_git.ipynb` GUI↔CLI pairing and the three-areas explanation; add `.gitignore`, `git log/diff/restore`, notebooks-in-git, fork/clone sync, auth (HTTPS token vs SSH, one paragraph).
- Merge old `01b_proc_python` + `01c_VSCode_Jupyter` + README quickstart into **01a**; update history (3.10–3.14, free-threaded build, JIT), drop Jython/IronPython, mention PyPy/GraalPy/Pyodide in one line; **no manual venv instructions** (uv handles it; environments are taught in W10).
- From `01d_hello_world`: keep the deliberately ugly-spaced function (formatter demo) and `help`/`dir` (separately, explain the output); fix the platform-specific format shortcut (Linux/Codespaces `Ctrl+Shift+I`, Windows `Shift+Alt+F`, macOS `Shift+Option+F`); drop the backslash-inside-string example; show implicit continuation inside parentheses.
- Lab: keep git tasks 1.1–1.6 (say explicitly that 1.5 is a fast-forward merge so no merge commit appears); task 2 now creates a **private** `vvp-DU` from the template.

---

## `01a_uvod_nastroje_a_AI.ipynb` — „Úvod: kurz, nástroje a AI“ (markdown-heavy, 3–4 code cells, ~25 cells, runtime < 5 s)

1. **O čem kurz je** — the "own the code" thesis in 6 bullets (specify, read, verify, make fast, reproduce, steer tools); two threads (numerika, AI gramotnost); the 13-week table (copy from curriculum §2, Czech); what applied-math students will use this for (simulations, data from experiments, theses, IT4Innovations).
2. **Jak se hodnotí** — table from curriculum §3.1; checkpoints are gates; DU folders with tests; project + oral defence; labs with self-checks and oral spot-checks.
3. **AI v tomto kurzu** — the four modes with badges (curriculum §1.3) and the one-paragraph rationale (evidence: practising with AI as a substitute lowers unassisted skill; as a tutor it does not). The policy summary (8 points) with link to `docs/pravidla_AI.md`. What AI does well / badly for scientific code (two short lists: boilerplate, plots, API lookup, explanations vs. silent numerical errors, outdated APIs, sycophancy, tests that test nothing, performance cargo-cult).
4. **Živá ukázka: proč ověřujeme** (teacher demo; captured outputs in the notebook). Prompt to Copilot Chat: `Napiš funkci rozptyl(cisla), která spočítá rozptyl seznamu čísel.` Expected: the assistant returns either population or sample variance (and sometimes the one-pass `E[x²]−E[x]²` formula). Check cell: `rozptyl([1, 2, 3, 4, 5])` vs `statistics.pvariance` (2.0) and `statistics.variance` (2.5). Either outcome teaches: the spec was ambiguous → the student must specify (`ddof`) and verify. 🪤 box with a captured one-pass version and the data `[1e8+1, 1e8+2, 1e8+3]` (cancellation → wrong/negative variance in float32-ish style; in float64 use `[1e16+1, 1e16+2, 1e16+3]` to make it visibly wrong — implementer: verify numerically which example gives a visibly wrong result in float64; `1e16` values lose the fractional part entirely, so the demo shows variance 0 instead of 1). The 🧮 box: this is the first "numerics moment".
5. **Nástroje a účty (checklist)** — GitHub + 2FA, GitHub Education (what to upload, 72 h), Copilot Student vs Free fallback, chat tutor choice (M365 Copilot Chat if confirmed / ChatGPT Study / Claude Learning / Gemini AI Plus), privacy toggles, Codespaces quota, link to `docs/nastaveni_AI.md`. One 🕰️ box: "tool names and quotas change; the current list is in `docs/nastaveni_AI.md`".
6. **Jak pracujeme: Codespace na `vvp-DU`, kurz v `kurz/`** — the workflow picture: one Codespace on the student's private repo (from the template), the course repo auto-cloned into `kurz/` and updated by `setup.sh` on every start (`git -C kurz pull --ff-only`); each DU folder is copied `cp -r kurz/Week_03/DU1 DU1`; never edit inside `kurz/` (changes would be lost on pull) — copy lab notebooks to `cviceni/` if you want to keep them.
7. **VS Code a Jupyter** — panels, Explorer/Source Control/Testing/Terminal, choosing the kernel `Python (vvp .venv)`, cell types, Esc/Enter modes, shortcuts (`Shift+Enter`, `A`/`B`, `DD`, `M`/`Y`), Restart & Run All (the verification ritual), Variables view, "Format cell" with the platform table, where outputs go (not committed — explain why: predict-then-run and clean diffs), the Copilot status-bar toggle for completions (off until W7).
8. **Proč Python (a kdy ne)** — 1 markdown cell: libraries + measurement over guessing; when not (hard real-time, GPU kernels are written elsewhere, huge monoliths); 3.10–3.14 highlights (match, better errors, free-threaded build as an option, JIT experimental) — no history list.
9. **Shrnutí / Ověř se** (questions: "Který režim platí pro DU2?", "Kam se zapisuje použití AI?", "Co uděláš před odevzdáním?").

Code cells: environment check (`import sys, numpy, scipy, matplotlib; print(versions)` with assert on `sys.version_info[:2] == (3, 14)`), the variance demo, `!git --version`, `!uv --version`.

## `01b_git.ipynb` — „Git: paměť a záchranná síť“ (~22 cells; `%%bash` cells in `/tmp/git-demo`; runtime < 10 s)

1. Why version control; the three areas (working tree / index / history) with an ASCII diagram; repo vs remote; GitHub.
2. Setup: `git config --global user.name/email`, VS Code sign-in; auth note (HTTPS token via VS Code vs SSH key; Codespaces handles it).
3. Scripted demo in `/tmp/git-demo` (each `%%bash` cell is idempotent: first cell `rm -rf /tmp/git-demo && git init -q /tmp/git-demo`): create file → `git status` → `git add` → `git commit -m` → change → `git diff` (read a hunk: `-`/`+` lines, context) → `git log --oneline` → `git restore` to undo an uncommitted change → `git switch -c feature` → commit → `git switch main` → `git merge feature` (fast-forward; say so) → create a conflict deliberately (edit the same line on two branches) → show the conflict markers → resolve by editing → `git add` → `git commit`. Each step: CLI in the cell, and a sentence "ve VS Code: Source Control → …".
4. `.gitignore` (what and why; the course file; `.venv`, `tmp/`, `__pycache__`).
5. Notebooks in git: JSON, outputs bloat diffs, our rule (no outputs committed; `nbstripout` pre-commit in the course repo; in your repo keep outputs for DUs only where instructed), VS Code's notebook diff view.
6. Remote workflow: `clone`, `push`, `pull`, `fetch`; keeping `kurz/` updated; what to do when `git pull` complains (you edited inside `kurz/`): `git -C kurz stash` or copy out and `git -C kurz restore .`.
7. **Git jako záchranná síť pro AI** (forward-looking, 1 cell): commit before letting an agent edit; `git diff` to review; `git restore -p`/`git checkout -- file` to drop parts; small commits with messages that state intent. Mention of `git bisect`, `stash`, `revert` in one line each; advanced commands list dropped.
8. Shrnutí / Ověř se.

## `01c_python_prvni_kroky.ipynb` — „První kroky v Pythonu“ (~18 cells, runtime < 2 s)

1. `print`, string literals, numbers; a variable is a name for an object (one sentence; deep dive W2).
2. `import math`; `math.sqrt`, `math.pi`; `help(math.sqrt)` (explain the output), `dir(math)[:10]` in a **separate** cell; the `?` suffix in IPython.
3. Statements, indentation (show the IndentationError with a 💥 box and `raises-exception` tag), implicit line continuation inside parentheses, comments, docstrings (one-line).
4. `def` with parameters and `return`; calling; the ugly-formatted function → "Format cell" demo (keep); case sensitivity.
5. Running code three ways: a cell, a script (`%%writefile tmp/hello.py` → `!{sys.executable} tmp/hello.py`), and tests (`!{sys.executable} -m pytest -q kurz/Week_01/priklad_testu` — a 2-test file `Week_01/priklad_testu/test_hello.py` provided; shows `..` and a failing variant explained in markdown, no need to run the failing one).
6. One-cell teaser (the only NumPy before W5): `import numpy as np; np.sqrt(np.arange(5))` with a sentence "umí počítat s celými poli najednou — Týden 5".
7. Shrnutí / Ověř se.

---

## `01_cviceni.ipynb` — „Cvičení 1: nastavení, Git, první Python“

Header per conventions; "Jak pracovat s cvičením" block.

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Kontrola prostředí | Run the check cell: Python 3.14, kernel name, imports of numpy/scipy/matplotlib/pandas/sympy/numba, `git`, `uv`, `pytest` present. | trivial | 🚫 | asserts on versions; prints ✅ |
| 1.2 ⭐ Účty a AI | Checklist in markdown with checkboxes (`- [ ]`): 2FA on, Education applied, Copilot active (or Free fallback with training opt-out), chat tutor chosen and training opt-out set, completions toggled off, Codespace on `vvp-DU` created. | — | — | none (teacher spot-check) |
| 2.1–2.3 ⭐ Git lokálně | In `tmp/git-cviceni`: init, create `poznamky.md` + `vypocet.py`, stage, commit (two commits). | trivial | 🚫 | cell runs `git -C tmp/git-cviceni log --oneline` and asserts ≥ 2 commits |
| 2.4–2.5 ⭐ Větev a merge | Branch `funkce1`, add a function to `vypocet.py`, commit, merge into `main` (fast-forward; note). | easy | 🚫 | assert branch merged (`git branch --merged` contains `funkce1`) |
| 2.6 ⭐ Konflikt | Create and resolve a conflict on the same line of `poznamky.md` (two branches); resolve, commit. | easy–medium | 🚫 | assert no conflict markers in file and `git log` shows a merge commit |
| 2.7 ⭐ Vlastní repo | Create private `vvp-DU` from the template, add teacher as collaborator, open Codespace, confirm CI badge; copy this lab into `cviceni/01_cviceni.ipynb`, commit, push. | easy | 🚫 | none (manual) |
| 3.1–3.3 ⭐ První Python | (a) function `greet(name) -> str` returning `"Ahoj, <name>!"`; (b) function `circle_area(r)` using `math.pi`; (c) run the provided pytest file `tests_01/test_prvni.py` against a module `tmp/prvni.py` written via `%%writefile` containing both functions. | trivial | 🚫 | asserts on return values; the pytest run prints `2 passed` |
| 4.1 ⭐ AI jako tutor | Given snippet (Euclid GCD with `while`) — ask the tutor to **explain** it line by line (prompt given), then write your own explanation in a markdown cell **without** looking at the chat; list one question you asked. | easy | 🧑‍🏫 | none; teacher reads |
| 4.2 ➕ Ověř asistenta | Ask the assistant "Jaká je nejnovější verze NumPy a co se změnilo v NumPy 2?" and verify two claims by running code (`np.__version__`, `hasattr(np, "float_")`). Write what was right/wrong. | easy | 🧑‍🏫 | none |
| 5 ➕ Git navíc | Use `git log -p`, `git show`, `git restore --staged`; write what each did. | easy | 🚫 | none |

**Teacher solution notes (`_solutions/Week_01/01_cviceni.ipynb` master):** git tasks solved as `%%bash` cells; the "manual" tasks have a teacher note cell (tag `solution-note`) with the expected state. Provide `Week_01/priklad_testu/test_hello.py` and `Week_01/tests_01/test_prvni.py` (tests import from `tmp/prvni.py` via `sys.path` insertion of `tmp/` — keep it simple and comment it).

**Data files:** none. **Homework:** none (DU1 in W3). Tell students: DU repo must exist by W3.
