# Block 01 – Start: Git, AI a první Python

**WP:** WP1. **Files:** `Week_01/01_git_ai_python.ipynb` (main; master in `_solutions/Week_01/`), `Week_01/01_ukoly.ipynb` (tasks; master), keep `Week_01/priklad_testu/{temperature.py, test_temperature.py}` and `Week_01/tests_01/test_prvni.py`. **Homework:** none; setup tasks (accounts, `vvp-DU` repo) must be done by B03. **Credits:** ≈ 3 per student (teacher demos ≈ 6 on the teacher's account).

**Design constraint from the teacher:** the very first exercise is **git only** (works with no GitHub account and no AI), walked through in ≈ 20 min; then the block continues with an introduction to AI and Python with examples of what the AI can do.

## Learning goals

After the block the student can:
- use git for a solo workflow in a terminal: `init`, `status`, `add`, `commit`, `diff`, `log`, `restore`, `switch -c`, `merge` (fast-forward), resolve one conflict; say what the three areas (working tree / index / history) are;
- explain how the course works (blocks, task modes, assessment, where materials live, `kurz/` vs `cviceni/`) and set up Copilot Free with privacy toggles, the `tutor` agent, completions off;
- say what Copilot can do (explain, write, find bugs, generate tests) and why every result is verified (live demo: the ambiguous `variance`);
- run a notebook cell, a `.py` script and `pytest` from the terminal; Restart & Run All; format a cell;
- write first Python: `print`, variables, `import math`, `help`, a function with a docstring.

## Time plan

| min | segment |
|---|---|
| 0–5 | Úvod: who we are, what the block looks like (one slide = the notebook header), "open a terminal". |
| 5–25 | **§1 ✏️ Git za 20 minut** (guided, git only, no account needed). |
| 25–40 | §2 Jak kurz funguje (blocks, modes, grading, repo model) – markdown, fast. |
| 40–55 | §3 Co umí AI a proč ověřujeme: 💬 demo 1 (explain), 💬 demo 2 (write `variance` → verify). |
| 55–65 | Přestávka. |
| 65–80 | §4 Copilot Free: setup, privacy, `tutor` agent, quota habits; 💬 demo 3 (tutor agent refuses to solve). Students who already have accounts do the 5-minute check now. |
| 80–110 | §5 První Python (3 short ✏️ exercises) + §6 Tři způsoby, jak spustit kód (script, pytest). Shrnutí. |
| 110–170 | Samostatné úlohy (`01_ukoly.ipynb`): accounts checklist, git tasks, Python tasks, first tutor task. |
| 170–180 | Závěr: show one student's `git log`; what to finish at home (accounts, `vvp-DU` by B03); next block. |

## Main notebook `01_git_ai_python.ipynb` (≈ 95 min walkable; runtime < 10 s; ≈ 45 cells)

Header per curriculum §4.2 (title `# 01 · Start: Git, AI a první Python`). Cíle = goals above. "Navazuje na:" nothing.

First code cell: `import sys, subprocess; print(sys.version)` only (no NumPy yet).

### 1. ✏️ Git za 20 minut (guided from the start; ≈ 20 min)

Purpose: everyone types the same commands in a terminal; works on lab PCs, laptops and Codespaces. Reuse v1 `01b_git.ipynb` §1–3 (three areas diagram, the step-by-step demo) **condensed**; the `%%bash` cells become *what the teacher types*; students type into their own terminal.

Cells:
1. md: why version control (3 bullets) + the three-areas ASCII diagram (from 01b §1).
2. md: "Otevři terminál (VS Code: Terminal → New Terminal). Vše níže piš ty." Setup once: `git config --global user.name "…"`, `user.email`. Note: on lab PCs use a temp folder `~/git-cviceni`.
3. Step list, each step = one `%%bash` cell in the notebook (teacher's mirror, idempotent in `/tmp/git-demo`; first cell `rm -rf /tmp/git-demo && git init -q /tmp/git-demo`) + one sentence "ve VS Code: Source Control → …":
   `git init` → create `poznamky.md` → `git status` → `git add` → `git commit -m "první poznámky"` → edit → `git diff` (read one hunk: `-`/`+`) → `git log --oneline` → `git restore poznamky.md` (undo) → `git switch -c vzorec` → add a line → commit → `git switch main` → `git merge vzorec` (say "fast-forward: žádný merge commit") → conflict: edit the same line on `main` and on a new branch `varianta` → `git merge varianta` → show markers → resolve → `git add` → `git commit`.
4. md ⚠️ **Pozor.** `.gitignore` in one sentence (`.venv`, `tmp/`, `__pycache__`), notebooks in git in one sentence (outputs bloat diffs; the course commits none).
5. Check: `git log --oneline` shows ≥ 4 commits and one merge commit. Teacher asks 2 students to read their log aloud.

Not here (moved to task file / later): remote workflow (push/pull/clone) → §2 and task 1; "git as a safety net for agents" → B10.

### 2. Jak kurz funguje (≈ 12 min, markdown only)

Reuse 01a §1–§2, §6 condensed to 4 cells:
1. "Own the code" thesis (6 verbs) + two threads (numerika, AI gramotnost) – 1 cell.
2. Block table (copy of curriculum §1 in Czech, columns W · téma · DU) – 1 cell.
3. Hodnocení table (curriculum §6) + one sentence on oral checks – 1 cell.
4. Repo model (01a §6, post-audit text): `vvp-DU` from the template, `kurz/` auto-cloned and read-only, `cp -r kurz/Week_XX cviceni/`, DU folders copied; weekly rhythm (3 lines). Codespaces quota in one line (Free account: 120 core-h ≈ 60 h on 2 cores – stop idle Codespaces).

### 3. Co umí AI a proč ověřujeme (≈ 15 min)

1. md: the two-layer policy (curriculum §3.1) in 5 lines + the 4 task modes table (curriculum §3.2, short form). One ⚠️ **Pozor.** "Ve výkladu se AI ptej kdykoli; u úloh platí emoji."
2. md: what AI does well / badly for scientific code (two 4-item lists from 01a §3).
3. **💬 Ukázka: vysvětli kód** — Ask, Auto, selection = the Euclid GCD `while` snippet (in a code cell above). Prompt: „Vysvětli mi tento kód řádek po řádku. Co je invariant cyklu?“ Expected: a correct line-by-line explanation (cheap, ≈ 1 credit). Independent check: a cell running `gcd(48, 18)` and `math.gcd(48, 18)`. Fallback: captured explanation in `<details>`. Point: explanations are cheap and good; still, we check.
4. **💬 Ukázka: napiš funkci** (reuse 01a §4) — Ask, Auto. Prompt: „Napiš funkci `variance(values)`, která spočítá rozptyl seznamu čísel. Jen kód, bez vysvětlení.“ Expected: population or sample variance, sometimes the one-pass formula. Check cell: `variance([1, 2, 3, 4, 5])` vs `statistics.pvariance` (2.0) and `statistics.variance` (2.5) – whichever came back, the spec was ambiguous. 🪤 **AI past.** box with the captured one-pass version and `[1e16 + 1, 1e16 + 2, 1e16 + 3]` → variance 0 instead of 1 (verified in v1). 🧮 **Numerika.** first numerics moment: subtracting nearly equal large numbers. Lesson stated in one line: *zadej (ddof), ověř (reference), zapiš.*
5. md: "Jeden dobře položený dotaz": the spec template Kontext · Úkol · Omezení · Ověření in 4 lines (details in B07; `docs/ai_tahak.md`).

### 4. Copilot Free: nastavení, soukromí, rozpočet (≈ 15 min)

Reuse `docs/nastaveni_AI.md` (WP0 rewrite) – the notebook only summarises; the doc is the checklist.
1. md: what Free gives (Auto model, unpublished credits, 2,000 completions, reset 1st 00:00 UTC, no top-up; Student = more headroom; apply for GitHub Education today, activation takes days). 1 cell.
2. md: privacy toggles (training opt-out, evaluation models off) – 3 lines + link.
3. md: VS Code chat anatomy: Session Target (*Local* for notebooks), Agent (*Ask* / *Agent*), Model (*Auto*), Permissions (*Manual*); hover a response → model + credits; status dashboard. Completions: **off by default in both repos**, toggle only in 🤝/🤖 tasks.
4. md: the 8 quota habits (curriculum §3.4), one line each.
5. **💬 Ukázka: tutor neřeší** — Chat → agent `tutor`, Auto. Prompt: „Napiš mi funkci, která vrátí prvních n prvočísel.“ Expected: the tutor agent declines to write the solution and asks guiding questions / explains the idea (that is what its instructions say). Check: none (behavioural). Fallback: captured answer; if the model writes code anyway, that is the lesson: "režim hlídáš ty, ne nástroj" (and a note for the teacher to re-tune the agent file). ≈ 1 credit.
6. md: 5-minute check (`nastaveni_AI.md` §"Kontrola za 5 minut") – students with accounts do it now; the rest in task 1.

### 5. První Python (≈ 20 min)

Reuse 01c §1–4, condensed to 3 expositions + 3 guided exercises:
1. `print`, numbers, strings, a variable is a name for an object (one sentence; deep dive B02). `import math`; `math.sqrt`, `math.pi`; `help(math.sqrt)` (explain the output); `dir(math)[:8]` separately.
   - **✏️ Společně: obvod a obsah kruhu (3 min)** – stub `r = 2.5` → print circumference and area with `math.pi`; check: `math.isclose(area, math.pi * 6.25)`.
2. Statements, indentation (⚠️ **Záměrná chyba.** + `raises-exception` cell with an `IndentationError`), comments, implicit continuation inside parentheses.
3. `def` with parameters, `return`, one-line docstring; calling; case sensitivity; the deliberately ugly-spaced function → "Format cell" (shortcut table Linux/Windows/macOS from 01c).
   - **✏️ Společně: `circle_area(r)` (4 min)** – stub with docstring; check: `circle_area(1.0)` ≈ π, `circle_area(0) == 0`.
   - **✏️ Společně: `greet(name)` (3 min)** – returns `"Ahoj, <name>!"`; check with two names.
4. One-cell NumPy teaser (`np.sqrt(np.arange(5))`, "celá pole najednou – blok 5").

### 6. Tři způsoby, jak spustit kód (≈ 8 min)

Reuse 01c §5: a cell; a script (`%%writefile tmp/hello.py` → `!{sys.executable} tmp/hello.py`); tests (`!{sys.executable} -m pytest -q priklad_testu` on the shipped `temperature.py` – explain `..`, a failing run shown as captured text). "DU1 ships with tests; run them from the DU folder." Restart & Run All as the verification ritual (one line).

### Shrnutí
6 bullets: git three areas; `cp -r kurz/Week_XX cviceni/`; AI in exposition free, modes on tasks; specify → verify → log; Copilot Free facts (Auto, credits, completions off by default); three ways to run code.

## Task notebook `01_ukoly.ipynb` (core ≈ 45 min; master in `_solutions/`)

| # | Mode | Task | Statement | Diff. | min | Self-check | Solution notes |
|---|---|---|---|---|---|---|---|
| 1 | 🚫 | Účty a prostředí (checklist) | Markdown checkboxes: GitHub account + 2FA; GitHub Education applied; Copilot Free signed in (status dashboard shows plan); training opt-out + evaluation models off; completions off; `vvp-DU` created from the template, teacher added as collaborator, login entered in LMS; Codespace opened; 5-minute check done (note the model name and credits of one Ask turn). Then run the environment check cell (Python 3.14, imports numpy/scipy/matplotlib/pandas/sympy/numba, `git`, `uv`, `pytest` present). | – | 10 (+ home) | asserts in the env-check cell print `OK` | teacher note cell (`solution-note`): what to do when the Copilot icon shows "no plan" (wrong account; org seat) |
| 2 | 🚫 | Git: tři commity a větev | In `tmp/git-ukol`: init; `vypocet.py` with one function; 2 commits; branch `funkce2`, add a function, commit, merge into `main` (fast-forward). | easy | 10 | cell runs `git -C tmp/git-ukol log --oneline` and asserts ≥ 3 commits and `git branch --merged` contains `funkce2` | `%%bash` solution in master |
| 3 | 🚫 | Git: konflikt sám/sama | Same line of `poznamky.md` changed on two branches; merge; resolve; commit. | easy–medium | 8 | assert no `<<<<<<<` in file; `git log --merges` non-empty | |
| 4 | 🚫 | První funkce + test | `prvni.py` via `%%writefile tmp/prvni.py` with `greet` and `circle_area` (from the main notebook); run `tests_01/test_prvni.py` (sys.path insertion commented). | trivial | 7 | pytest prints `2 passed` (cell parses output) | keep v1 `tests_01/test_prvni.py` (fallback path `../../kurz/Week_01/tests_01/` stays) |
| 5 | 🧑‍🏫 | Tutor: vysvětli a převyprávěj | Given snippet (Euclid GCD with `while`, different from the demo: LCM via GCD) – ask the `tutor` agent to explain it; then write your own explanation in markdown **without looking at the chat**; note one question you asked. | easy | 10 | none (teacher reads); `Použití AI:` line | ≈ 1–2 credits |
| **Navíc** | | | | | | | |
| 6 | 🚫 | Vlastní repo | Copy `Week_01` to `cviceni/`, save this notebook there, `git add cviceni/Week_01`, commit, push; CI badge in `vvp-DU` README turns green/red. | easy | home | none | |
| 7 | 🧑‍🏫 | Ověř asistenta | Ask the tutor „Co se změnilo v NumPy 2 oproti NumPy 1?“; verify two claims by code (`np.__version__`, `hasattr(np, "float_")`); write what was right/wrong. | easy | home | asserts on `hasattr` | v1 lab 4.2; ≈ 1 credit |
| 8 | 🚫 | Git navíc | `git log -p`, `git show`, `git restore --staged`; write what each did. | easy | home | none | v1 lab 5 |

"Co dál": accounts by B03; B02 = jádro Pythonu; bring questions about the setup.

## Homework
None. Tell students: `vvp-DU` and Copilot must work by B03 (DU1 release).

## Doplněk
None for B01.

## v1 → v2 mapping and deletions
- 01a §1–3, §5–7 → §2–§4 (condensed, Copilot Free facts replace the multi-tool list); 01a §4 → §3 demo 2 (same numbers).
- 01b §1–3 → §1 (git-only opener); 01b §4–7 → one ⚠️ box + task 8 + B10.
- 01c → §5–§6 (same exercises; `help/dir` kept).
- 01_cviceni 1.1–1.2 → task 1; 2.1–2.6 → tasks 2–3; 2.7 → task 6; 3.1–3.3 → task 4; 4.1 → task 5; 4.2 → task 7; 5 → task 8.
- Delete: `01a_uvod_nastroje_a_AI.ipynb`, `01b_git.ipynb`, `01c_python_prvni_kroky.ipynb`, `01_cviceni.ipynb` (+ master).

## Copilot credit estimate
Teacher demos: 3 Ask turns ≈ 3–6 credits (teacher account). Students: task 5 ≈ 1–2, task 7 ≈ 1, 5-minute check ≈ 1 → ≈ 3 credits.

## Stav po implementaci (review v2, listopad 2026)

- Implemented as outlined; git exercise verified step by step (git ≥ 2.28 assumed, fallbacks in the teacher note).
- `01_ukoly` task 1 (🚫) contains one *Ask* query from the 5-minute check; the task text says it only tests the setup.
