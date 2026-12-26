# Curriculum v2.2 – Vědecké výpočty v Pythonu (VŠB-TUO, LS 2026/27)

> **Aktualizace výuky s agenty.** Pro práci s AI, volbu nástrojů a obhajoby platí [aktuální osnova kurzu](../../README.md), [pravidla AI](../../docs/pravidla_AI.md) a [metodika pro vyučující](../../docs/metodika.md). Starší návrhy pořadí a omezení práce s AI níže zachycují vývoj kurzu.

> **v2.2 (2026-11-08, `ZMENA_v2.2.md`, závazné):** jeden společný devcontainer `dolfinx/lab:v0.10.0`, Python 3.12, kurzové piny v `requirements.txt`; výuka, DU i projekt primárně v noteboocích. Studentský postup používá krátké kontroly v buňkách, bez pytest, balíčků a studentské CI. Matematika nejvýš z prvního ročníku; ODR, FFT a MKP prakticky a stručně. Zůstává 12 bloků + týden obhajob, DU 50 + projekt 50, bez checkpointů.

*Společný návrh pro implementaci v2.2. Při rozporu má `ZMENA_v2.2.md` přednost před tímto dokumentem i staršími osnovami. §0 a §0.1 jsou historie v1 → v2 → v2.1, nikoli současné zadání. Konvence §3–§5 níže platí pro v2.2; obsahové balíky jsou v závazné změně. Zdrojem matematické úrovně je `_rework/projekty/00_latka_1_rocnik.md`.*

---

## 0. What changed vs v1 and why

Teacher's verdict on v1: sloppy to teach with (many emoji, many small notebooks, lecture and lab out of step), AI forbidden in exposition without reason, too many thin weeks, and the AI environment must be GitHub Copilot Free for everyone.

| v1 | v2 | Why |
|---|---|---|
| 13 weeks × (2–6 lecture notebooks + 1 lab notebook) | **11 content blocks + 2 project weeks**; per block **one main notebook** (exposition ↔ guided exercises, walked through in order) + **one task notebook** (independent work) + at most one optional supplement | one 180-min block per week; one flow the teacher can follow; thin topics compressed, core expanded |
| 8 box types, 3 difficulty marks, badges on every notebook and task | **4 teaching boxes + 2 heading markers** in the main notebook; **4 AI-mode emoji** only on tasks; nothing else | visual noise down; one consistent look |
| AI modes applied to lectures (🚫 lectures in W2, W5, W6) | **AI is always allowed as an explainer in exposition and guided exercises**; live Copilot demos are a normal teaching tool; modes apply only to tasks, DUs, defences | teacher's request; evidence supports "AI as tutor does not harm skill" |
| Copilot Student assumed; several chat tools | **Copilot Free is the one environment** (Auto model, credit budget ≈ 15/week, ≤ 4 agent weeks); Student = more headroom; other tools only as fallback | equal, stable, free environment |
| Week 1 starts with accounts and AI setup | **Week 1 starts with a 20-min git-only exercise** (no AI, no GitHub account needed), then AI + Python intro with live demos | works even if students have no AI yet |
| SymPy+pandas week, parallel/MPI/native week, Cython | SymPy = 12-min "oracle" section in block 04 (+ sycophancy demo in block 08); pandas, Cython, MPI, native code, 3-D plots = **supplements** (verified v1 content, trimmed, not walked through, not examined) | compress thin topics; keep verified material available |
| Lab ⭐ budgets ≈ 50–70 min after audit demotions | task-file core ≈ 50 min (same rubric), extras at home | fits the ~60 min of independent work left in the block |
| Consultations "10 min per student" (infeasible) | project weeks with 3-min stand-ups + written status; defences in W13 (8 min each) and exam period | fits ~20 students per group |

### 0.1 What changed in v2.1 and why

| v2 | v2.1 | Why |
|---|---|---|
| 11 content blocks + 2 project weeks | **12 content blocks + week 13 for project defences** | teacher's request: two new topics (JAX, FEM) instead of in-class project time |
| two paper checkpoints (B05, B07, 2 × 10 b, gates ≥ 5) | **removed**; B05/B07 get the 15 min back (main notebook part B / tasks); the **oral DU defence** (≥ 1 per student, 5 min, 🚫) is the AI-free check of fundamentals | teacher's request (T1 resolved: DU 50 / project 50) |
| DU 5 × 8 = 40, project 40 | **DU 5 × 10 = 50, project 50**; pass ≥ 51 b + defended project | 50/50 split |
| B11 „Výkon a paralelismus“ (`11_vykon_a_paralelismus`) | **B11 „Výkon: měření, model nákladů, Numba a JAX“** (`11_vykon_numba_jax`); parallelism section → `11z_doplnek_paralelismus` | JAX (`jit`, `vmap`, `grad`, float32 default, immutable arrays) is the current numerics/ML tool; autodiff links DU2 and B03 finite differences |
| W12 project week | **B12 „Metoda konečných prvků prakticky: gmsh + FEniCSx“** (`12_mkp_gmsh_fenicsx`, `12_ukoly`, `12x_doplnek_firedrake`), runs in devcontainer config `fem` (`dolfinx/lab:v0.10.0` (připnuto; `stable` = 0.11), DOLFINx 0.10) | applied-math students meet FEM in later courses; links the FD Laplacian (B09/DU5) and verification (B08); excellent „outdated API“ lesson (legacy `dolfin` vs `dolfinx` 0.10) |
| project framework ≈ 25–30 h (performance part, mypy strict, ≥ 3 oracle types, mandatory AGENTS.md section and rejected AI output) | **light framework ≈ 10 h** (`_rework/projekty/pass3/joint/council.md` §7): 3 tests ≥ 2 oracle types, report with 3 outputs + 2 decisions (one prediction committed before computing), short AI log; dropped items are optional | the 20 first-year topics (`projekt/temata_navrh_1rocnik.md`) are calibrated to 8–10 h |
| M2 in the W12 block (stand-up) | **M1 Sunday W11, M2 Sunday W12** (written, `projekt/STATUS.md`); early submission Sunday W12 → defence W13 | no in-class project block any more |

### 0.2 Změny v2.2

- Jeden kontejner pro všechny bloky: Python 3.12 v `/dolfinx-env`, DOLFINx 0.10, gmsh a Jupyter z obrazu; piny kurzových knihoven z `requirements.txt`. MPI/PETSc/h5py/gmsh nepřeinstalovávat.
- DU: `DUn/duN.ipynb` s výpočtem, kontrolami, odpověďmi a Použití AI. Dodatečné kontroly vyučujícího jsou buňky `solution-note` v masteru. Staré moduly a sady kontrol DU se odstraní.
- Projekt: `projekt/projekt.ipynb`, případná data a volitelný pomocný `.py`; žádný balík ani studentská CI. Přibližně 10 hodin, rubrika v §6.
- B10: spolehlivý kód a práce s agentem; funkce/moduly, kontrolní buňky, git a čtení diffu. Žádné psaní pytest sad ani balíčků.
- ODR prakticky přes `solve_ivp`; FFT nejvýš jedna krátká praktická část; MKP jako postup gmsh → FEniCSx → graf → kontrola. Nad rámec prvního ročníku nejvýš krátká intuice, hlubší teorie do doplňku nebo pryč.
- Zachovává se ověřování nezávislé na AI, režimy tutor → s ověřením → agent, odhad před spuštěním, hlavní notebook + úlohy + doplňky a workflow master → veřejná kopie.

---

## 1. Block table

Each week is one 180-min block (lecture + exercise together). "Main" = `Week_XX/XX_<tema>.ipynb`, "Tasks" = `Week_XX/XX_ukoly.ipynb`, "Suppl." = optional `Week_XX/XXx_doplnek_<tema>.ipynb`.

| W | Block (theme) | Main notebook | Tasks | Suppl. | Homework | AI-task modes used | Copilot credits / student |
|---|---|---|---|---|---|---|---|
| 01 | **B01 Start: Git, AI a první Python** | `01_git_ai_python.ipynb` | `01_ukoly.ipynb` | – | setup tasks (accounts, repo) | 🚫, 🧑‍🏫 | ≈ 3 |
| 02 | **B02 Jádro Pythonu: objekty, čísla, funkce, chyby** | `02_jadro_pythonu.ipynb` | `02_ukoly.ipynb` | `02x_doplnek_cisla.ipynb` (Fraction/Decimal/complex, pdb) | – | 🚫, 🧑‍🏫 | ≈ 3 |
| 03 | **B03 Iterace, výjimky, ověřování, moduly** | `03_iterace_vyjimky_overovani.ipynb` | `03_ukoly.ipynb` | `03x_doplnek_soubory.ipynb` (pathlib, csv, json, f-string specs) | **DU1 released** (due Sun W5) | 🚫, 🧑‍🏫 | ≈ 3 |
| 04 | **B04 Funkce, uzávěry, třídy; SymPy jako orákulum** | `04_funkce_a_tridy.ipynb` | `04_ukoly.ipynb` | `04x_doplnek_tridy_sympy.ipynb` (dataclass details, inheritance, SymPy more) | **DU2 released** (due Sun W6) | 🚫, 🧑‍🏫 | ≈ 5 |
| 05 | **B05 NumPy I: pole v paměti, indexování, view/copy** | `05_numpy_pole.ipynb` | `05_ukoly.ipynb` | `05x_doplnek_dtype.ipynb` (structured dtype, datetime, `'S'`/`'U'`) | DU1 due | 🚫, 🧑‍🏫 | ≈ 3 |
| 06 | **B06 NumPy II: broadcasting, ufunc, lineární algebra** | `06_numpy_broadcasting_linalg.ipynb` | `06_ukoly.ipynb` | `06x_doplnek_linalg.ipynb` (einsum, batched ops, complex, scipy.linalg) | **DU3 released** (due Sun W8); DU2 due | 🚫, 🧑‍🏫 | ≈ 3 |
| 07 | **B07 Grafy a první párová práce s AI** | `07_grafy.ipynb` | `07_ukoly.ipynb` | `07x_doplnek_grafy.ipynb` (3-D, animation, polar, insets) | – | 🚫, 🤝 | ≈ 8 |
| 08 | **B08 SciPy I: ověřování, integrace, ODR, fitování** | `08_scipy_integrace_ode_fit.ipynb` | `08_ukoly.ipynb` | `08x_doplnek_optimalizace.ipynb` (minimize, root, interpolation details, special functions) | **DU4 released** (due Sun W10); DU3 due | 🚫, 🤝 | ≈ 8 |
| 09 | **B09 SciPy II: řídké matice a FFT** | `09_ridke_matice_fft.ipynb` | `09_ukoly.ipynb` | `09x_doplnek_pandas_a_soubory.ipynb` (pandas 3, array file I/O, csgraph, filters) | **DU5 released** (due Sun W12) | 🚫, 🤝 | ≈ 8 |
| 10 | **B10 Spolehlivý kód a práce s agentem** | `10_testy_balicky_agent.ipynb` | `10_ukoly.ipynb` | `10x_doplnek_typy_kvalita.ipynb` (typing and readability) | **Project released** (due before the defence); DU4 due | 🚫, 🤝, 🤖 | ≈ 20–35 (1 agent session) |
| 11 | **B11 Výkon: měření, model nákladů, Numba a JAX** | `11_vykon_numba_jax.ipynb` | `11_ukoly.ipynb` | `11x_doplnek_cython_nativni.ipynb`, `11y_doplnek_mpi.ipynb`, `11z_doplnek_paralelismus.ipynb` | project M1 due Sun W11 | 🚫, 🤝, 🤖 | ≈ 20–35 (1 agent session) |
| 12 | **B12 Metoda konečných prvků prakticky: gmsh + FEniCSx** | `12_mkp_gmsh_fenicsx.ipynb` | `12_ukoly.ipynb` | `12x_doplnek_firedrake.ipynb` (optional, guarded at runtime) | DU5 due; project M2 due Sun W12 | 🚫, 🤝 | ≈ 8 (+ project ≈ 20–35) |
| 13 | **Obhajoby projektů** (`Week_13/README.md`) | – | – | – | defences (rest in the exam period) | 🚫 at defence | project ≈ 20–35 (1 agent session) |

B12 nemá osnovu; zdrojem obsahu jsou mastery `_solutions/Week_12/` (`ZMENA_v2.1.md`).

Semester total ≈ 132–192 credits per student (one agent session ≈ 15–30 credits depending on length – `06_copilot_free.md` §4.2; calibrate in January; well inside Student's 200/month). Agent-mode work: B10, B11, project (W11–W13/exam).

**Block count (decided in v2.1):** 12 + 1 – twelve teaching blocks and week 13 for defences and consultations; the remaining defences take place in the exam period.

### 1.1 What was compressed, what was expanded (justification)

- **Expanded:** NumPy memory model and broadcasting (still two blocks, now with 20–30 min of guided exercises each – the audit found these the best-protected fundamentals); verification toolkit (B03 oracles → B08 verification → B10 notebook checks, each with a guided exercise); agentic practice (B10 has the first agent task *early* in the task file, B11 a second, the project a third; a planted-patch review in B10); Copilot-specific quota literacy (B01, B07, B10).
- **Compressed:** optimisation (B08 keeps `curve_fit` + one `root_scalar` cell; `minimize` family → `08x`); interpolation (B08 keeps `CubicSpline` + Runge in one guided exercise); SymPy (12 min in B04 as oracle; sycophancy demo in B08); pandas (→ `09x`); Cython/MPI/native (→ `11x`, `11y`); 3-D/animation (→ `07x`); typing/ruff deep dive (→ `10x`); parallel concepts (Amdahl, GIL in 2026, `prange` + race → supplement `11z` in v2.1; B11 §4 is JAX).
- **Added in v2.1:** JAX in B11 (`jax.numpy`, `jit`, `vmap`, `grad`, `jax_enable_x64`, `x.at[i].set`, when JAX vs Numba pays off); B12 FEM (gmsh Python API → DOLFINx 0.10: mesh → library solve → Matplotlib `tripcolor` → known-solution check; weak form only as short intuition; Firedrake in `12x`).
- **Dropped:** `np.einsum` lecture time, `datetime64`, code printers, `@guvectorize`, logging, `12f` graph case study (its lesson "algorithm before JIT" is one slide in B11), the raw C-API notebook (`13x_c_api`), Cython-OpenMP notebook. Nothing verified is deleted without a home: see §5.3.

---

## 2. 180-minute block: time plan template

| Minutes | Segment | What happens |
|---|---|---|
| 0–5 | Úvod | What today's block is about, DU reminders, who is spot-checked today (2 names). |
| 5–55 | Hlavní notebook, část A | 2–3 sections. Pattern per section: exposition 8–12 min (teacher runs cells, students follow in their copy) → ✏️ guided exercise 5–10 min (everyone types the same stub; teacher reveals the solution after). Live 💬 Copilot demo where the outline says so. |
| 55–65 | Přestávka | 10 min. |
| 65–110 | Hlavní notebook, část B | 2–3 sections, same pattern. Ends with "Shrnutí" (one cell). |
| 110–170 | Samostatné úlohy | Students work alone in `XX_ukoly.ipynb` (core ≈ 50 min by the audit rubric; the rest at home). Teacher circulates; oral spot-checks (2 × 3 min) and scheduled DU defences (≤ 3 × 5 min) happen now. |
| 170–180 | Závěr | Self-check review of 1–2 tasks on the projector; next DU/milestone; "co příště". |

Variants: **B05, B07** follow the standard plan (v2.1: the checkpoint slot is gone; B05 allocates ≈ 92 min to its sections + 3 min reserve, B07 ≈ 90 min + 5 min reserve; the reserve goes to the longest ✏️ / 💬 discussion, or the tasks start earlier – teacher notes at the top of both masters). **B01**: part A starts with the 20-min git-only exercise (see outline). **B12** runs in the same course container as every other block. **Week 13**: defences (`Week_13/README.md`).

Timing rules for implementers (binding): the main notebook must be walkable in **95 min** including guided exercises – measured by the v1 audit heuristic (`0.5·words/130 + 0.8·code cells + 2·boxes + guided minutes`, where only 🔮 and 🪤 count as boxes; each 💬 demo adds ≈ 2–3 min of live overhead the formula does not see); each ✏️ exercise states its minutes; a code cell ≤ 25 lines; a markdown cell ≤ 15 lines; runtime of the main notebook ≤ 90 s on 2 cores (B11 ≤ 240 s; B12 measured in the common container); task file core ≤ 50 min by the rubric (prediction item 1 min; short function 5; function + table/plot/self-check 10; multi-part study 15; prompt exercise 15; trap block 5–7 per snippet; first agent task 25).

---

## 3. AI policy v2

Full Czech text goes to `docs/pravidla_AI.md` (WP0 rewrites v1's file; keep its VŠB references: TUO_LEG_24_002 version B, Čl. 2.3 scope, 4.1 responsibility, 4.2 disclosure, 4.4 data, 5.2 no AI during tests, 5.4 teachers do not grade with AI – see `_rework/02_ai_landscape.md` §3.4).

### 3.1 Two layers

1. **Výklad a společná cvičení (main notebook): AI je vždy dovolená jako vysvětlovač.** Students may ask Copilot (or any assistant) to explain a cell, an error, a concept, at any time; the teacher uses live Copilot demos as a normal teaching tool. No badge, no restriction. Only hint: "ptej se na vysvětlení, výsledky si ověř" and the quota habit "jeden dobře položený dotaz".
2. **Úlohy, DU, obhajoby: každá položka má režim.** Shown as one emoji in the task heading / DU header.

### 3.2 The four task modes (unchanged set, tightened wording)

| Emoji | Režim | Student may | Copilot settings |
|---|---|---|---|
| 🚫 | **bez AI** | nothing AI. Predict-then-run items, oral checks, defences, the one fundamentals task per block. | completions off, chat closed |
| 🧑‍🏫 | **AI jako tutor** | ask for explanations of concepts, errors, tracebacks and of *given* code; ask for hints and what to read. **No code generation for the task.** | completions off; Chat → custom agent **`tutor`** (read-only, "explain, don't solve"; `.github/agents/tutor.agent.md`) or any browser chat with `docs/tutor_prompt.md` |
| 🤝 | **AI s ověřením** | AI may write code. Student must (a) specify (Kontext · Úkol · Omezení · Ověření), (b) verify independently of AI, (c) note it (one line "Použití AI: …" in the task's markdown cell; the notebook section Použití AI in DU4/DU5/project), (d) be able to explain every line. | completions may be on; Chat → Ask (or inline chat `Ctrl+I`); Agent only if the task says so |
| 🤖 | **agentní práce** | Agent (Copilot Agent, Session Target *Local* for notebooks, or Copilot CLI) edits files and executes notebook cells. Protocol: `AGENTS.md` → plan → one small step → notebook checks → read `git diff` → commit → notebook AI log. **Agent never changes supplied checks or tolerances.** | Agent mode on; Permissions *Manual*; new chat per task |

Decision: keep 4 modes (the teacher likes the division). Reduction to 3 was rejected because 🤖 carries a budget warning and a protocol that 🤝 does not.

Rules: a task without an emoji is 🧑‍🏫 (implementers must not rely on this – every task gets one). Prediction items are always 🚫. DU1–DU3 🧑‍🏫, DU4–DU5 🤝, project 🤖, oral checks and defences 🚫.

### 3.3 Inline completions

Repo default `"editor.inlineSuggest.enabled": false` (both repos). Students toggle on (status-bar Copilot icon) only inside 🤝/🤖 tasks and switch off afterwards. Reasons stated in B01: (1) 🚫/🧑‍🏫 tasks forbid generated code, (2) Free has 2,000 completions/month shared with all other courses. Teacher demos may use completions.

### 3.4 Copilot Free budget rules (from `_rework/06_copilot_free.md`)

- Facts told to students in B01: Auto model only (hover a response to see the model and the credits); unpublished monthly credit allowance, reset on the 1st at 00:00 UTC; no top-up on Free; completions 2,000/month; training on data **opt out** (github.com → Copilot settings → "Allow GitHub to use my data for AI model training" → Disabled; AI controls → Evaluation models → Disabled); Student plan (GitHub Education) = unlimited completions, 200 credits, no training – "more headroom, never required".
- **Budget: ≤ 15 credits per week on course work** in a normal block, i.e. ≤ 6 Ask/inline-chat turns. In an agent week (B10, B11, project work W11–W13): 1 short scoped agent session (≤ 15 model calls, Plan first) + ≤ 2 Ask turns; the canonical student-facing wording is „jedna agentní relace ≈ 15–30 kreditů podle délky; drž ji krátkou“ (agent weeks therefore ≈ 20–35 credits). Every AI task states its estimated cost; the sum of a normal block stays ≤ 15. *(Implemented wording in all docs and task headers: „**Rozpočet Copilotu na tento blok:** …“ in the task-notebook header of B07–B11.)*
- **Quota habits** (taught in B01, repeated in B07 and B10; go into `docs/ai_tahak.md` §"Rozpočet"): Ask before Agent, Plan before Agent; one well-specified prompt with a stopping condition; small context (attach one file or a selection, never `#codebase`; clear notebook outputs; close tabs); new chat per task; verify locally, not with more prompts; inline chat for local edits; hover to see cost; check the status dashboard weekly; keep `AGENTS.md` short (it is sent with every request – **v2 trims the course `AGENTS.md` to ≤ 3 KB**).
- **Fallbacks when out of credits**: wait for the 1st; apply for Copilot Student; browser chat (Microsoft 365 Copilot Chat with the VŠB account if CIT confirms, ChatGPT/Claude/Gemini free) for 🧑‍🏫/🤝 explanation and generation with copy-paste; BYOK/Ollama in the Local harness; pair with a classmate (one drives, one verifies); do it without AI (every AI task is solvable without AI).
- Teacher: calibrate the Free allowance in January (`06_copilot_free.md` §4.4); the teacher may use Copilot Pro (free for verified teachers) for demos, but **every demo and task is tested on Free** (`testing_plan.md`).

### 3.5 AI log

- In-class tasks: markdown line `Použití AI: <nástroj/model> · <k čemu> · <převzato/upraveno/odmítnuto> · <jak ověřeno>` or `Použití AI: ne`. Longer agent tasks may use a table in the notebook.
- DU1–DU3: final section Použití AI, briefly what the tutor explained. DU4–DU5 and project: ongoing table in the same notebook (`docs/AI_LOG_sablona.md`), plus a short reflection. No separate `AI_LOG.md` deliverable.
- Record the displayed model when available. „Nepoužil/a jsem AI“ is valid. Disclosed and verified use in the allowed mode is legitimate; undisclosed use violates integrity rules.

### 3.6 Oral checks

- Spot-checks: 2 students × 3 min per block during independent-task time ("explain this line; change it so that …").
- DU defences: each student defends ≥ 1 DU (5 min) during B05–B12 task time; schedule 3 per block, announced a week ahead. **v2.1: the DU defence is the AI-free check of fundamentals** (replaces the checkpoints; stated in `docs/pravidla_AI.md` §5).
- Project defence (W13 / exam period): 8 min, 🚫 (`outlines/project_weeks.md`).

---

## 4. Emoji and formatting conventions (binding, exact)

### 4.1 The complete emoji set

| Where | Allowed symbols | Nothing else |
|---|---|---|
| Main notebook boxes | 🔮 🪤 🧮 ⚠️ | no 💡, 🕰️, 💥, 🧑‍🏫, 🤖, ⭐, ✅ |
| Main notebook headings | ✏️ (guided exercise), 💬 (live Copilot demo) | |
| Task notebook headings | 🚫 🧑‍🏫 🤝 🤖 (one per task) | no ⭐ ➕ 🏆 (sections replace them) |
| DU header | one of 🚫 🧑‍🏫 🤝 🤖 | |
| Code and `print` output | none | `print("OK")`, not `print("✅ …")` |

### 4.2 Main notebook structure

```
[md] # XX · <Český název bloku>
     **Blok XX · 180 min · hlavní notebook.** Projdeme ho společně po pořadí; ✏️ cvičení děláš s námi,
     💬 ukázky předvádí vyučující. AI (Copilot Chat) tu smíš kdykoli použít jako vysvětlovače.
     Samostatné úlohy jsou v `XX_ukoly.ipynb`, domácí úkol v `DUn/`.
[md] ## Cíle
     Po tomto bloku umíš: (3–6 bullets starting with a verb)
     **Navazuje na:** (→ 03 §4) …      ← only earlier blocks
[code] first cell: imports + `from pathlib import Path; TMP = Path("tmp"); TMP.mkdir(exist_ok=True)` when files are written
[md] ## 1. <Sekce>            ← numbered H2; subsections ### 1.1 only when needed
     … exposition cells (markdown ↔ code alternating)
[md] ### ✏️ Společně: <název> (≈ N min)
     Zadání (2–4 lines). What the check will test.
[code] stub cell: `...  # TODO: doplň` (master has the solution between `# --- ŘEŠENÍ ---` / `# --- KONEC ŘEŠENÍ ---`)
[code] # --- Kontrola ---  (tag `needs-solution`)
[md] ### 💬 Ukázka: <název>      ← only where the outline specifies; see §4.4
…
[md] ## Shrnutí
     4–8 bullets, one fact each.
```

No "Ověř se" section (the task file is the check). No "Týden XX · přednáška · ~NN min" line, no badge line. Section count per notebook: 5–7. One supplement reference at the end of Shrnutí: `Doplněk (nepovinné): 05x_doplnek_dtype.ipynb – strukturované dtype, datum a čas.`

### 4.3 Boxes (exact patterns)

Every box is a blockquote `> <emoji> **<Label>.** text` – one paragraph, ≤ 4 lines. Four kinds only:

| Box | Pattern | Rules |
|---|---|---|
| Predict-then-run | `> 🔮 **Odhadni, pak spusť.** <one specific question, e.g. "Co vypíše `b.append(3); print(a)`?">` → code cell → `<details><summary>Vysvětlení</summary>\n\n…\n\n</details>` | the long boilerplate ("napiš si na papír…") appears **once**, in B01 §4 and B02 §1; later boxes are one question. ≤ 6 per main notebook; the rest go to the task file as prediction items. |
| AI trap | `> 🪤 **AI past.** Tento kód napsal asistent na zadání „…“. Běží, vypadá správně. Najdi chybu.` → code cell → `<details><summary>Kde je chyba</summary>…</details>` → (optional) a short check that catches it | ≥ 1 per block from B02; from B10 at least one trap is a diff or an AI-log row, not a snippet |
| Numerics | `> 🧮 **Numerika.** …` | the numerics thread; ≥ 1 per block |
| Warning | `> ⚠️ **Pozor.** …` for pitfalls; `> ⚠️ **Verze.** V NumPy < 2.0 … ; modely to často nevědí.` for API changes; `> ⚠️ **Záměrná chyba.** Buňka skončí výjimkou – čti traceback odspodu.` immediately before a cell tagged `raises-exception` | |

`<details>` needs a blank line after `<summary>`; no emoji in `<summary>`.

### 4.4 Live Copilot demo (💬) – exact format

```
### 💬 Ukázka: <název>
**Nastavení:** Chat → *Ask* (nebo *Agent*, Session Target *Local*) · model *Auto* · kontext: `#file:…` / výběr buňky.
**Prompt:** „<exact Czech prompt>“
**Co čekáme:** <1–2 lines; both outcomes must teach>
[code] # --- Nezávislá kontrola ---   ← verifies whatever the assistant produced (analytic value, reference library, notebook check)
<details><summary>Záloha: zachycená odpověď (leden 2027)</summary>

```python
# captured assistant output with its typical flaw(s)
```

</details>
**Když to nejde** (kvóta, model odpovídá jinak): použij zálohu; pointa je kontrola, ne odpověď.
```

Rules: the teacher runs it on the teacher's account (students watch, do not replicate unless a task says so); ≤ 3 demos per block; prompts short and specific (lightweight Auto models); never "je to správně?"; each demo lists its credit estimate in the outline, not in the notebook. The "both outcomes teach" rule (v1 §7.9) stays: if the assistant is right, the check confirms; if wrong, the check exposes.

### 4.5 Guided exercise (✏️) rules

- ≈ 5–10 min each, 3–5 per main notebook, placed right after the exposition they practise.
- Stub = function/cell skeleton with `...  # TODO: doplň`; master has the solution between markers; public copy generated by `tools/strip_solutions.py`.
- Check cell `# --- Kontrola ---` with Czech assert messages that say what was expected (tolerances for floats), ends with `print("OK")`; tag `needs-solution`.
- The teacher reveals the solution after the time box (projector; master notebook).
- AI as explainer allowed; no mode emoji.

### 4.6 Task notebook structure

```
[md] # XX · Úlohy: <téma>
     > **Režim AI u každé úlohy:** 🚫 bez AI · 🧑‍🏫 jen vysvětlení (agent `tutor`) · 🤝 AI smí psát kód, ty zadáváš, ověřuješ a zapíšeš „Použití AI“ · 🤖 agent podle protokolu (plán → krok → kontrola → diff → commit → AI log v notebooku). Pravidla: `docs/pravidla_AI.md`.
     Jádro (úlohy 1–N, ≈ 50 min) uděláš na cvičení v kopii `cviceni/Week_XX/`; **Navíc** doma; **Výzva** je dobrovolná.
     Doplňování kódu zapni jen u 🤝/🤖 a pak ho zase vypni.
[md] ## 1. 🚫 <Název>
     Zadání … (what, inputs, expected outputs, what the check tests)
[code] stub
[code] # --- Kontrola ---  (tag needs-solution)
[md] ## 2. 🧑‍🏫 <Název> … 
…
[md] ## Navíc (doma)
[md] ### N+1. 🤝 <Název> …
[md] ## Výzva
[md] ### N+k. 🚫 <Název> …      ← numbered and emoji first, like all tasks
[md] ## Co dál
     DU / next block, one or two lines.
```

Task-notebook header layout: title · legend blockquote · „Jádro …“ paragraph · completions sentence · optional block notes (B07–B11: „**Rozpočet Copilotu na tento blok:** …“). Boxes in task notebooks and DUs are written **without** emoji (`> **Pozor.** …`, `> **AI past.** …`). Task cross-references: „úloha N v `NN_ukoly`“; supplement references „(→ 04x §1)“.

Prediction items use the v1 prediction-dict pattern (student fills `predictions = {...}`, the check cell compares with computed truth and reports which items differ, answers in a second `<details>`). 🤝/🤖 tasks end with the markdown line `Použití AI: …` to be filled.

### 4.7 DU format (v2.2)

`DUn/duN.ipynb` is the single deliverable, with `data/` if needed. No `zadani.ipynb` alongside it, no student module, separate AI log or pytest suite. The master has the same path in `_solutions/Week_XX/`.

Header: `# DUn · <Název>` and `**<emoji> Režim: …** · 10 b + 2 b bonus · odevzdání v neděli N. týdne · odhad práce A–B h`. DU1–DU3 🧑‍🏫, DU4–DU5 🤝. Follow with what the mode permits, Instrukce k odevzdávání (`docs/odevzdavani.md`), Motivace, numbered parts with code stubs and short checks, Ověření (DU4+), Bonus, Příprava na obhajobu, Použití AI.

Rubric: správnost výsledků (kontroly + skrytá kontrola vyučujícího) 5 · ověření a komentáře 4 · přehlednost notebooku a Použití AI 1; bonus +2. Public checks: `# --- Kontrola ---`, 1–3 asserts with Czech messages, meaningful float tolerances; call them **kontroly**. Additional teacher checks preserve the mathematical content of old hidden checks in code cells tagged `solution-note`, removed from the public copy. The master executes those cells; later public cells must not depend on them.

### 4.8 Czech language rules (from v1 §7.2, binding)

Prose Czech with full diacritics, second person singular, informal but precise; gender forms `/a` (`použil/a`, `sám/sama`); en dash `–`; decimal comma in prose and LaTeX (`0{,}5`), decimal point in code, inline code and quoted Python values; Czech quotes „…“; "úloha" for tasks, "úkol" for DU parts and agent jobs; week references `v bloku 7` / `(→ 07 §3)`; first occurrence of a technical term gives the English in parentheses. Code identifiers English (`snake_case`), comments and docstrings Czech (NumPy style with English section headers), assertion messages Czech. No emoji in code.

### 4.9 Glossary (use consistently)

pole (`ndarray`) · tvar (`shape`) · datový typ (`dtype`) · broadcasting (rozšiřování tvarů) · pohled (view) / kopie (copy) · souvislý v paměti (contiguous) · krok v paměti (stride) · ufunc · redukce podél osy · maska · pokročilé indexování (fancy indexing) · float (číslo s plovoucí řádovou čárkou) · strojové epsilon · zaokrouhlovací chyba · katastrofické krácení · přetečení/podtečení · tolerance (`rtol`, `atol`) · číslo podmíněnosti · reziduum · řád konvergence (pozorovaný) · vyrobené řešení (manufactured solution) · orákulum (nezávislá kontrola) · invariant / zákon zachování · tuhá (stiff) ODR · řídká/hustá matice · odkaz (reference), alias · měnitelný/neměnný (mutable/immutable) · hashovatelný · prostor jmen, obor platnosti · uzávěr (closure) · výjimka, traceback · aserce · kontrolní buňka · ladění, debugger, bod přerušení · virtuální prostředí · modul · profilování, benchmark · vektorizace · JIT překlad · vlákno/proces · asistent (chat), agent (edituje soubory a spouští příkazy) · prompt, kontextový soubor (`AGENTS.md`) · režim AI · AI log · servilnost (sycophancy) · zastaralé API · kredit (Copilot) · DU · obhajoba · automatické derivování (autodiff) · JIT překlad (`jax.jit`) · metoda konečných prvků (MKP) · síť (mesh) · slabá formulace · bázová funkce · okrajová podmínka (Dirichletova, Neumannova).

---

## 5. Repository layout v2

### 5.1 Week folder

```
Week_XX/
├── XX_<tema>.ipynb               # main notebook (public; master in _solutions/ has guided-exercise solutions)
├── XX_ukoly.ipynb                # task notebook (public; master in _solutions/)
├── XXx_doplnek_<tema>.ipynb      # optional supplement (no master; must run; not examined)
├── data/                         # inputs + generate_*.py (seeded)
├── tmp/                          # runtime output, gitignored
├── DUn/                          # only in Week_03 (DU1), Week_04 (DU2), Week_06 (DU3), Week_08 (DU4), Week_09 (DU5)
└── <supporting files>            # optional helper .py, native-code supplement sources
```

`Week_12/` is a full block in the same container as the other weeks. `Week_13/` contains only defence instructions. Root: docs, project instructions and `projekt.ipynb` template, `src/vvp/`, teacher-only `tests/`, `tools/`, `student_template/`, private `_solutions/`.

### 5.2 Masters and public copies (single source, unchanged tool)

- Both `XX_<tema>.ipynb` and `XX_ukoly.ipynb` are written as **masters** in `_solutions/Week_XX/` (same names) and generated with `python tools/strip_solutions.py _solutions/Week_XX --out Week_XX`. Markers `# --- ŘEŠENÍ ---` / `# --- KONEC ŘEŠENÍ ---` in code cells; tags `needs-solution` (check cells) → `skip-execution` in public; `solution-note` cells (markdown or code) (teacher notes, e.g. "what to say at this point", demo fallback remarks) are removed from the public copy. **Main notebooks and DU have masters too** – `tools/README.md` must say so.
- Supplements have no master (no stubs) and live only in `Week_XX/`. Header: `# NNx · Doplněk: <téma>` + „**Nepovinné, nezkouší se.** Rozšiřuje blok N (→ NN §m) o …; úlohy … ho používají/mohou použít.“; boxes with the §4.1 box emoji; ends with `## Shrnutí`.
- Both master and public copies must run top to bottom (`tools/run_notebooks.py _solutions/Week_XX Week_XX --check-clean`); `strip_solutions.py --check` must pass.

### 5.3 Migrace v2.1 → v2.2

| Původní stav | v2.2 |
|---|---|
| `.devcontainer/fem/`, šablona totéž | odstranit; jediný společný obraz pro celý kurz |
| setup a příkazy přes uv, `uv.lock` | `requirements.txt`, příprava přes pip do Pythonu obrazu; studentský postup bez uv |
| DU: zadání + modul + pytest + externí AI log | jeden master `duN.ipynb`, veřejná kopie; dodatečné kontroly `solution-note` |
| B01/B03 ukázky a sady pytest | odstranit, zachovat krátké kontroly v notebooku |
| B10 balíčky, pytest, mutation testing | funkce/moduly, kontrolní buňky a agentní postup; staré podpůrné balíčky odstranit nebo zúžit |
| B11 pytest sady | kontrolní buňky, JAX zůstává |
| projekt jako balík s CI a reportem | `projekt/projekt.ipynb` + volitelný pomocný `.py` a data |
| témata projektu „Testy“ | „Kontroly v notebooku“, zachovat věcná orákula 20 témat |

### 5.4 Infra, dokumentace a šablona (P0)

- Jeden `FROM dolfinx/lab:v0.10.0` v obou repozitářích. Python 3.12 v `/dolfinx-env`, DOLFINx přes zděděný `PYTHONPATH`, gmsh v `/usr/local/lib`; Jupyter v obrazu `lab`. Ověřeno proti upstream zdrojům v0.10.0, odkazy v `.devcontainer/README.md`. Nezaměňovat s místním sestavením obrazu.
- `requirements.txt` připíná kurzové balíky ověřené v replice Pythonu 3.12. Neobsahuje mpi4py/petsc4py/h5py/gmsh; ty poskytuje obraz. `pip install -r requirements.txt -e .` instaluje piny a pomocný `vvp`. `pyproject.toml`: Python `>=3.12`, ruff cíl `py312`.
- Node 22 přes Dev Containers feature, volitelná instalace Copilot CLI; rozšíření VS Code jako dosud. Kernel python3 / **Python (vvp)**. Zachovat inline completions default off.
- `AGENTS.md` ≤ 3 KB, šablona ≤ 2 KB: režimy, aktuální API, numerika, poctivost a kontrola notebooku; žádný studentský pytest. `CLAUDE.md` a `.github/copilot-instructions.md` jen odkazují na AGENTS.
- `docs/*`, README a projekt popisují notebookové DU a projekt, AI log v notebooku a nové rubriky. Tutor má shodné tělo v dokumentu i obou agentech, jen čte.
- Šablona klonuje/aktualizuje `kurz/`, instaluje jeho požadavky a `vvp` do stejného Pythonu; studenti kopírují bloky a DU ven. Bez vlastního balíčku, locku a CI. Obsahuje kostru `projekt/projekt.ipynb`.
- CI kurzu: jedna rodina jobů pro všech 12 bloků v `dolfinx/lab:v0.10.0`, stejná instalace a jádro; i volitelné Pages zahrnují B12. `tests/` zůstávají jen pro `src/vvp` a `tools`, běží na Pythonu 3.12.
- Master/public workflow zůstává. **Návaznost mimo P0:** konstanty metadat v `tools/strip_solutions.py`, `tools/run_notebooks.py` a testech dosud obsahují `Python (vvp .venv)`; jejich vlastník musí změnu na `Python (vvp)` provést společně. Kořenové `.python-version` a `.vscode/settings.json` také vyžadují sjednocení s Pythonem kontejneru, nejsou v seznamu souborů P0 v závazné změně.

---

## 6. Assessment v2.2

| Složka | Body | Kdy | Režim AI |
|---|---|---|---|
| DU1–DU5 | 5 × 10 = **50** (+2 bonus u každého, strop 50) | DU1 B03→T5, DU2 B04→T6, DU3 B06→T8, DU4 B08→T10, DU5 B09→T12 | DU1–3 🧑‍🏫, DU4–5 🤝 |
| Projekt + obhajoba | **50** | zadání B10; M1 neděle T11; M2 neděle T12; obhajoba T13 nebo ve zkouškovém | 🤖 (obhajoba 🚫) |

**Podmínky absolvování:** aspoň 51 bodů celkem a obhájený projekt.

- DU (10 b each): správnost výsledků (kontroly + skrytá kontrola vyučujícího) 5 · ověření a komentáře 4 · přehlednost notebooku a Použití AI 1; bonus +2. Each student defends ≥ 1 DU (5 min, 🚫), the AI-free fundamentals check. Teacher grading without AI.
- Project (50 b, ≈ 10 h, `projekt/rubrika.md`): zadání a model 10 · ověření výsledků 15 · odpověď zadavateli a vizualizace 10 · přehlednost a reprodukovatelnost notebooku 5 · ústní obhajoba (🚫) 10. Deliverable `projekt/projekt.ipynb` with optional helper/data; notebook AI log.

**Teacher decisions (flag):** (T1) resolved in v2.1 – no checkpoints, DU 50 / project 50; (T2) DU5 and project M2 are both due Sunday W12 (spread if needed, e.g. DU5 → Sun W11, which then collides with M1); (T3) defences in W13 for everyone ready vs all in the exam period; (T4) participation weight for in-class tasks (design: none); **(T5, new)** a minimum per part (e.g. ≥ 20 b from DU, ≥ 25 b from the project) – not set; the pass rule is only ≥ 51 b + defended project.

## 7. Dependency map v2.2

| Block | Introduces | Relied on by |
|---|---|---|
| B01 | terminal + git (init/add/commit/diff/log/branch/merge/restore), VS Code/Jupyter, notebook execution and short checks, Copilot Free setup + modes + quota habits, tutor agent, first Python (`print`, variables, `import math`, `def`) | all |
| B02 | names/objects/aliasing, mutable/immutable, containers, slicing, `+=`, int/float/IEEE 754, `isclose`, cancellation, `if/for/while`, functions (defaults, `*args`), tracebacks, debugger | B03 (exceptions, comprehension), B04 (scope), B05 (dtype/float), DU1 |
| B03 | iterators/generators, comprehensions, `enumerate`/`zip(strict=True)`, `sorted(key=)`, exceptions (`try/except/else/finally`, `raise from`, custom), `assert`, oracles (reference, identity, special values, **finite differences**), notebook self-checks, own modules, `%timeit` | DU1 (notebook), B04, B07 (convergence plot), B08 (toolkit), B10 (reliable functions) |
| B04 | LEGB, closures, late binding, mutable default, classes (`__init__`, `__repr__`, property, arithmetic/container dunders, `NotImplemented`, inheritance, `@dataclass`), **SymPy as oracle** (`symbols`, `diff`, `integrate`, `lambdify`, `.equals`) | DU2, B05 (ufunc notion), B08 (symbolic derivative as oracle), B10 (functions and modules) |
| B05 | ndarray memory model (buffer/shape/strides/dtype), `finfo/iinfo`, NEP 50, overflow, `isclose/allclose` semantics, creation, `meshgrid(indexing=)`, `default_rng`, indexing/masks/`where`, view vs copy, in-place vs rebind | B06+, DU3, B07 (grids), B09 (sparse assembly indices) |
| B06 | broadcasting rules, outer/pairwise patterns, ufunc (`out=`, `reduce`, `at`), reductions `axis/keepdims`, `bincount`, `np.trapezoid`, `solve`/`lstsq`/`norm`/`cond`/`eigh`/`svd(Vh)`, residual check, Hilbert conditioning | DU3, DU5, B08 (Vandermonde), B09, B11 (vectorisation) |
| B07 | Matplotlib OO API, log-log convergence plot with reference slopes, errorbar, pcolormesh/imshow(origin, extent), contour, colormaps, figure checklist, **spec → generate → review → compare** with Copilot, `check_figure` | B08+ plots, DU4, DU5, project notebook |
| B08 | independent known-solution checks, tolerances, observed order; `quad`, own short quadrature, practical `solve_ivp` (state vector, tolerance, event), short Euler/RK4, one observation of stiffness without theory; `CubicSpline`, fitting and one bracketed root; sycophancy lesson | DU4, B09, project |
| B09 | sparse array formats, matrix from neighbours, `@`, `spsolve`, residual and known-solution checks; at most one short practical FFT section (dominant frequency), no spectral derivative or Fourier theory | DU5, project |
| B10 | reliable functions, import from a `.py` module, notebook checks as contract, common environment + brief pip/venv idea, git workflow, agent protocol, `AGENTS.md`, planted-patch diff review, notebook AI log | project, B11 agent task |
| B11 | benchmarking (`vvp.bench`), scaling exponent, `cProfile`/`line_profiler`, cost model (boxing, temporaries, bandwidth, cache), hierarchy of fixes, `@njit`, `fastmath` tolerance, **JAX** (`jax.numpy`, `jit`, `vmap`, `grad`, float32 default / `jax_enable_x64`, immutable arrays `x.at[i].set`); parallelism (Amdahl, GIL, `prange` + race) in `11z` | optional performance extension of the project |
| B12 | gmsh mesh → DOLFINx 0.10 library solve → `tripcolor` → known-solution check; weak form only short intuition, outdated-API trap; Firedrake optional in `12x` | relies on B08 verification and B09 matrices; no PDE theory prerequisite |

Rule: never use a concept before its block (no NumPy before B05 except the one-cell teaser in B01 and the version check in `01_ukoly` task 7 (Navíc); no Matplotlib before B07 – DU3's plotting cells are due after B07; `@dataclass` not before B04). `match` is taught only in the supplement `04x` §1 (used by B04 Navíc/Výzva tasks 7 and 10), not in a core notebook.

---

## 8. Work packages v2.2

Závazný rozsah je v `ZMENA_v2.2.md`; balíky jsou oddělené a navazují na necommitnutý stav v2.1.

| Balík | Rozsah |
|---|---|
| P0 | infra, dokumentace, projekt, studentská šablona, Week_13 README a tento dokument; přesný seznam v závazné změně |
| P1 | Week_01–Week_04 a mastery, DU1–DU2 v noteboocích |
| P2 | Week_05–Week_07 a mastery, DU3 v notebooku |
| P3 | Week_08–Week_09 a mastery, DU4–DU5 v noteboocích, zjednodušení ODR/FFT |
| P4 | Week_10–Week_11 a mastery, spolehlivý kód a agent, kontrolní buňky místo pytest sad |
| P5 | Week_12 a mastery, zjednodušený postup MKP ve společném kontejneru |

Každý obsahový balík zachová id buněk, řešení upraví v masterech, vygeneruje veřejné kopie,
ověří obě verze i doplňky a odstraní své běhové `tmp/` složky. Kód běží v dodané replice Pythonu 3.12.
