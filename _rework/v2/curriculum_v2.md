# Curriculum v2 – Vědecké výpočty v Pythonu (VŠB-TUO, LS 2026/27)

*Master design for version 2. Written for parallel implementer agents who have not seen v1's design discussion. Everything common to all blocks is here; block-specific detail is in `outlines/block_XX.md`. Where this file and a block outline disagree, the outline wins for content and this file wins for conventions. v1 (`_rework/03_curriculum.md`, `_rework/04_outlines/`, commit `c3583ab`) remains the content source: its notebooks are technically verified (numbers, APIs, DU tests) and are reused by explicit mapping.*

---

## 0. What changed vs v1 and why

Teacher's verdict on v1: sloppy to teach with (many emoji, many small notebooks, lecture and lab out of step), AI forbidden in exposition without reason, too many thin weeks, and the AI environment must be GitHub Copilot Free for everyone.

| v1 | v2 | Why |
|---|---|---|
| 13 weeks × (2–6 lecture notebooks + 1 lab notebook) | **11 content blocks + 2 project weeks**; per block **one main notebook** (exposition ↔ guided exercises, walked through in order) + **one task notebook** (independent work) + at most one optional supplement | one 180-min block per week; one flow the teacher can follow; thin topics compressed, core expanded |
| 8 box types, 3 difficulty marks, badges on every notebook and task | **4 teaching boxes + 2 heading markers** in the main notebook; **4 AI-mode emoji** only on tasks; nothing else | visual noise down; one consistent look |
| AI modes applied to lectures (🚫 lectures in W2, W5, W6) | **AI is always allowed as an explainer in exposition and guided exercises**; live Copilot demos are a normal teaching tool; modes apply only to tasks, DUs, checkpoints, defences | teacher's request; evidence supports "AI as tutor does not harm skill" |
| Copilot Student assumed; several chat tools | **Copilot Free is the one environment** (Auto model, credit budget ≈ 15/week, ≤ 4 agent weeks); Student = more headroom; other tools only as fallback | equal, stable, free environment |
| Week 1 starts with accounts and AI setup | **Week 1 starts with a 20-min git-only exercise** (no AI, no GitHub account needed), then AI + Python intro with live demos | works even if students have no AI yet |
| SymPy+pandas week, parallel/MPI/native week, Cython | SymPy = 12-min "oracle" section in block 04 (+ sycophancy demo in block 08); pandas, Cython, MPI, native code, 3-D plots = **supplements** (verified v1 content, trimmed, not walked through, not examined) | compress thin topics; keep verified material available |
| Lab ⭐ budgets ≈ 50–70 min after audit demotions | task-file core ≈ 50 min (same rubric), extras at home | fits the ~60 min of independent work left in the block |
| Consultations "10 min per student" (infeasible) | project weeks with 3-min stand-ups + written status; defences in W13 (8 min each) and exam period | fits ~20 students per group |

Kept from v1 (verified, strong): numerics thread with independent verification; AI-literacy thread tutor → pair → agent; predict-then-run; "find the bug the AI introduced"; DU1–DU5 with visible + hidden tests; project + oral defence; `src/vvp` helpers; `tools/strip_solutions.py` and `tools/run_notebooks.py`; uv environment; CI; student template; docs suite (updated).

---

## 1. Block table

Each week is one 180-min block (lecture + exercise together). "Main" = `Week_XX/XX_<tema>.ipynb`, "Tasks" = `Week_XX/XX_ukoly.ipynb`, "Suppl." = optional `Week_XX/XXx_doplnek_<tema>.ipynb`.

| W | Block (theme) | Main notebook | Tasks | Suppl. | Homework | AI-task modes used | Copilot credits / student |
|---|---|---|---|---|---|---|---|
| 01 | **B01 Start: Git, AI a první Python** | `01_git_ai_python.ipynb` | `01_ukoly.ipynb` | – | setup tasks (accounts, repo) | 🚫, 🧑‍🏫 | ≈ 3 |
| 02 | **B02 Jádro Pythonu: objekty, čísla, funkce, chyby** | `02_jadro_pythonu.ipynb` | `02_ukoly.ipynb` | `02x_doplnek_cisla.ipynb` (Fraction/Decimal/complex, pdb) | – | 🚫, 🧑‍🏫 | ≈ 3 |
| 03 | **B03 Iterace, výjimky, ověřování, moduly** | `03_iterace_vyjimky_overovani.ipynb` | `03_ukoly.ipynb` | `03x_doplnek_soubory.ipynb` (pathlib, csv, json, f-string specs) | **DU1 released** (due Sun W5) | 🚫, 🧑‍🏫 | ≈ 3 |
| 04 | **B04 Funkce, uzávěry, třídy; SymPy jako orákulum** | `04_funkce_a_tridy.ipynb` | `04_ukoly.ipynb` | `04x_doplnek_tridy_sympy.ipynb` (dataclass details, inheritance, SymPy more) | **DU2 released** (due Sun W6) | 🚫, 🧑‍🏫 | ≈ 5 |
| 05 | **B05 NumPy I: pole v paměti, indexování, view/copy** (+ **CP1** 15 min) | `05_numpy_pole.ipynb` | `05_ukoly.ipynb` | `05x_doplnek_dtype.ipynb` (structured dtype, datetime, `'S'`/`'U'`) | DU1 due | 🚫, 🧑‍🏫 | ≈ 3 |
| 06 | **B06 NumPy II: broadcasting, ufunc, lineární algebra** | `06_numpy_broadcasting_linalg.ipynb` | `06_ukoly.ipynb` | `06x_doplnek_linalg.ipynb` (einsum, batched ops, complex, scipy.linalg) | **DU3 released** (due Sun W8); DU2 due | 🚫, 🧑‍🏫 | ≈ 3 |
| 07 | **B07 Grafy a první párová práce s AI** (+ **CP2** 15 min) | `07_grafy.ipynb` | `07_ukoly.ipynb` | `07x_doplnek_grafy.ipynb` (3-D, animation, polar, insets) | – | 🚫, 🤝 | ≈ 8 |
| 08 | **B08 SciPy I: ověřování, integrace, ODR, fitování** | `08_scipy_integrace_ode_fit.ipynb` | `08_ukoly.ipynb` | `08x_doplnek_optimalizace.ipynb` (minimize, root, interpolation details, special functions) | **DU4 released** (due Sun W10); DU3 due | 🚫, 🤝 | ≈ 8 |
| 09 | **B09 SciPy II: řídké matice a FFT** | `09_ridke_matice_fft.ipynb` | `09_ukoly.ipynb` | `09x_doplnek_pandas_a_soubory.ipynb` (pandas 3, array file I/O, csgraph, filters) | **DU5 released** (due Sun W12) | 🚫, 🤝 | ≈ 8 |
| 10 | **B10 Inženýrství kódu: testy, balíčky, práce s agentem** | `10_testy_balicky_agent.ipynb` | `10_ukoly.ipynb` | `10x_doplnek_typy_kvalita.ipynb` (typing deep dive, ruff habits, hypothesis) | **Project released** (due exam period); DU4 due | 🚫, 🤝, 🤖 | ≈ 20–35 (1 agent session) |
| 11 | **B11 Výkon a paralelismus: měření, model nákladů, Numba** | `11_vykon_a_paralelismus.ipynb` | `11_ukoly.ipynb` | `11x_doplnek_cython_nativni.ipynb`, `11y_doplnek_mpi.ipynb` | project M1 due Sun W11 | 🚫, 🤝, 🤖 | ≈ 20–35 (1 agent session) |
| 12 | **Projektový týden 1: práce + konzultace** (`outlines/project_weeks.md`) | – | – | – | DU5 due; project M2 | 🤖 (project) | ≈ 20–35 |
| 13 | **Projektový týden 2: obhajoby + konzultace** | – | – | – | project due in exam period | 🚫 at defence | ≈ 20–35 |

Semester total ≈ 125–185 credits per student (one agent session ≈ 15–30 credits depending on length – `06_copilot_free.md` §4.2; calibrate in January; well inside Student's 200/month). Agent-mode exercises: B10, B11, project (W12, W13/exam) = 4 agent weeks.

**Teacher decisions on the block count** (flag): the design is 11 + 2. If 3 project weeks are wanted (10 + 3), merge by moving the FFT part of B09 into `09x` and splitting B09's sparse part between B06 (formats, `spsolve`) and B08 (iterative solvers, `eigsh` with DU5) – not recommended, DU5 then has no natural home.

### 1.1 What was compressed, what was expanded (justification)

- **Expanded:** NumPy memory model and broadcasting (still two blocks, now with 20–30 min of guided exercises each – the audit found these the best-protected fundamentals); verification toolkit (B03 oracles → B08 toolkit → B10 tests, each with a guided exercise); agentic practice (B10 has the first agent task *early* in the task file, B11 a second, project weeks a third; a planted-patch review in B10); Copilot-specific quota literacy (B01, B07, B10).
- **Compressed:** optimisation (B08 keeps `curve_fit` + one `root_scalar` cell; `minimize` family → `08x`); interpolation (B08 keeps `CubicSpline` + Runge in one guided exercise); SymPy (12 min in B04 as oracle; sycophancy demo in B08); pandas (→ `09x`); Cython/MPI/native (→ `11x`, `11y`); 3-D/animation (→ `07x`); typing/ruff deep dive (→ `10x`); parallel concepts (20 min in B11: Amdahl, GIL in 2026, `prange` + race).
- **Dropped:** `np.einsum` lecture time, `datetime64`, code printers, `@guvectorize`, logging, `12f` graph case study (its lesson "algorithm before JIT" is one slide in B11), the raw C-API notebook (`13x_c_api`), Cython-OpenMP notebook. Nothing verified is deleted without a home: see §6.3.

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

Variants: **checkpoint blocks (B05, B07)**: 5–20 = checkpoint on paper (15 min, 🚫), main notebook part A runs 20–60, break 60–70, part B 70–110 (main notebook is designed 15 min shorter). **B01**: part A starts with the 20-min git-only exercise (see outline). **Project weeks**: `outlines/project_weeks.md`.

Timing rules for implementers (binding): the main notebook must be walkable in **95 min** (80 in checkpoint blocks) including guided exercises – measured by the v1 audit heuristic (`0.5·words/130 + 0.8·code cells + 2·boxes + guided minutes`, where only 🔮 and 🪤 count as boxes; each 💬 demo adds ≈ 2–3 min of live overhead the formula does not see); each ✏️ exercise states its minutes; a code cell ≤ 25 lines; a markdown cell ≤ 15 lines; runtime of the main notebook ≤ 90 s on 2 cores (B11 ≤ 240 s); task file core ≤ 50 min by the rubric (prediction item 1 min; short function 5; function + table/plot/self-check 10; multi-part study 15; prompt exercise 15; trap block 5–7 per snippet; first agent task 25).

---

## 3. AI policy v2

Full Czech text goes to `docs/pravidla_AI.md` (WP0 rewrites v1's file; keep its VŠB references: TUO_LEG_24_002 version B, Čl. 2.3 scope, 4.1 responsibility, 4.2 disclosure, 4.4 data, 5.2 no AI during tests, 5.4 teachers do not grade with AI – see `_rework/02_ai_landscape.md` §3.4).

### 3.1 Two layers

1. **Výklad a společná cvičení (main notebook): AI je vždy dovolená jako vysvětlovač.** Students may ask Copilot (or any assistant) to explain a cell, an error, a concept, at any time; the teacher uses live Copilot demos as a normal teaching tool. No badge, no restriction. Only hint: "ptej se na vysvětlení, výsledky si ověř" and the quota habit "jeden dobře položený dotaz".
2. **Úlohy, DU, kontrolní testy, obhajoby: každá položka má režim.** Shown as one emoji in the task heading / DU header.

### 3.2 The four task modes (unchanged set, tightened wording)

| Emoji | Režim | Student may | Copilot settings |
|---|---|---|---|
| 🚫 | **bez AI** | nothing AI. Predict-then-run items, checkpoints, defences, the one fundamentals task per block. | completions off, chat closed |
| 🧑‍🏫 | **AI jako tutor** | ask for explanations of concepts, errors, tracebacks and of *given* code; ask for hints and what to read. **No code generation for the task.** | completions off; Chat → custom agent **`tutor`** (read-only, "explain, don't solve"; `.github/agents/tutor.agent.md`) or any browser chat with `docs/tutor_prompt.md` |
| 🤝 | **AI s ověřením** | AI may write code. Student must (a) specify (Kontext · Úkol · Omezení · Ověření), (b) verify independently of AI, (c) note it (one line "Použití AI: …" in the task's markdown cell; `AI_LOG.md` in DU4/DU5/project), (d) be able to explain every line. | completions may be on; Chat → Ask (or inline chat `Ctrl+I`); Agent only if the task says so |
| 🤖 | **agentní práce** | Agent (Copilot Agent, Session Target *Local* for notebooks, or Copilot CLI) edits files and runs tests. Protocol: `AGENTS.md` in place → ask for a plan → one small step → `pytest -q` → read `git diff` → commit. **Agent never edits tests or tolerances.** `AI_LOG.md` mandatory. | Agent mode on; Permissions *Manual*; new chat per task |

Decision: keep 4 modes (the teacher likes the division). Reduction to 3 was rejected because 🤖 carries a budget warning and a protocol that 🤝 does not.

Rules: a task without an emoji is 🧑‍🏫 (implementers must not rely on this – every task gets one). Prediction items are always 🚫. DU1–DU3 🧑‍🏫, DU4–DU5 🤝, project 🤖, checkpoints and defences 🚫.

### 3.3 Inline completions

Repo default `"editor.inlineSuggest.enabled": false` (both repos). Students toggle on (status-bar Copilot icon) only inside 🤝/🤖 tasks and switch off afterwards. Reasons stated in B01: (1) 🚫/🧑‍🏫 tasks forbid generated code, (2) Free has 2,000 completions/month shared with all other courses. Teacher demos may use completions.

### 3.4 Copilot Free budget rules (from `_rework/06_copilot_free.md`)

- Facts told to students in B01: Auto model only (hover a response to see the model and the credits); unpublished monthly credit allowance, reset on the 1st at 00:00 UTC; no top-up on Free; completions 2,000/month; training on data **opt out** (github.com → Copilot settings → "Allow GitHub to use my data for AI model training" → Disabled; AI controls → Evaluation models → Disabled); Student plan (GitHub Education) = unlimited completions, 200 credits, no training – "more headroom, never required".
- **Budget: ≤ 15 credits per week on course work** in a normal block, i.e. ≤ 6 Ask/inline-chat turns. In an agent block (B10, B11, W12, W13): 1 short scoped agent session (≤ 15 model calls, Plan first) + ≤ 2 Ask turns; the canonical student-facing wording is „jedna agentní relace ≈ 15–30 kreditů podle délky; drž ji krátkou“ (agent weeks therefore ≈ 20–35 credits). Every AI task states its estimated cost; the sum of a normal block stays ≤ 15. *(Implemented wording in all docs and task headers: „**Rozpočet Copilotu na tento blok:** …“ in the task-notebook header of B07–B11.)*
- **Quota habits** (taught in B01, repeated in B07 and B10; go into `docs/ai_tahak.md` §"Rozpočet"): Ask before Agent, Plan before Agent; one well-specified prompt with a stopping condition; small context (attach one file or a selection, never `#codebase`; clear notebook outputs; close tabs); new chat per task; verify locally, not with more prompts; inline chat for local edits; hover to see cost; check the status dashboard weekly; keep `AGENTS.md` short (it is sent with every request – **v2 trims the course `AGENTS.md` to ≤ 3 KB**).
- **Fallbacks when out of credits**: wait for the 1st; apply for Copilot Student; browser chat (Microsoft 365 Copilot Chat with the VŠB account if CIT confirms, ChatGPT/Claude/Gemini free) for 🧑‍🏫/🤝 explanation and generation with copy-paste; BYOK/Ollama in the Local harness; pair with a classmate (one drives, one verifies); do it without AI (every AI task is solvable without AI).
- Teacher: calibrate the Free allowance in January (`06_copilot_free.md` §4.4); the teacher may use Copilot Pro (free for verified teachers) for demos, but **every demo and task is tested on Free** (`testing_plan.md`).

### 3.5 AI log

- In-class 🤝/🤖 tasks: one markdown line in the task cell: `Použití AI: <nástroj/model> · <k čemu> · <převzato/upraveno/odmítnuto> · <jak ověřeno>` or `Použití AI: ne`. In-class 🤖 tasks additionally keep `AI_LOG.md` in the task folder (stub line „Použití AI: … (podrobně v `AI_LOG.md`)“). 🧑‍🏫 tasks also carry the line `Použití AI: …` (what the tutor was asked).
- DU1–DU3: last cell "Použití AI" (1–3 sentences). DU4, DU5, project: `AI_LOG.md` (template `docs/AI_LOG_sablona.md`, columns `Datum | Nástroj / model | K čemu | Klíčový prompt (zkráceně) | Výsledek | Jak ověřeno`), plus 3 lines "co jsem se naučil/a". Record the model shown on hover (Auto routing is nondeterministic).
- "Nepoužil/a jsem AI" is a valid log. Disclosed, verified use in the allowed mode is legitimate; undisclosed use is an integrity violation (Čl. 4.2).

### 3.6 Oral checks

- Spot-checks: 2 students × 3 min per block during independent-task time ("explain this line; change it so that …").
- DU defences: each student defends ≥ 1 DU (5 min) during B05–B11 task time; schedule 3 per block, announced a week ahead.
- Project defence (W13 / exam period): 8 min, 🚫 (`outlines/project_weeks.md`).

---

## 4. Emoji and formatting conventions (binding, exact)

### 4.1 The complete emoji set

| Where | Allowed symbols | Nothing else |
|---|---|---|
| Main notebook boxes | 🔮 🪤 🧮 ⚠️ | no 💡, 🕰️, 💥, 🧑‍🏫, 🤖, ⭐, ✅ |
| Main notebook headings | ✏️ (guided exercise), 💬 (live Copilot demo) | |
| Task notebook headings | 🚫 🧑‍🏫 🤝 🤖 (one per task) | no ⭐ ➕ 🏆 (sections replace them) |
| DU header, checkpoint sample header | one of 🚫 🧑‍🏫 🤝 🤖 | |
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
| AI trap | `> 🪤 **AI past.** Tento kód napsal asistent na zadání „…“. Běží, vypadá správně. Najdi chybu.` → code cell → `<details><summary>Kde je chyba</summary>…</details>` → (optional) the test that catches it | ≥ 1 per block from B02; from B10 at least one trap is a diff or an AI-log row, not a snippet |
| Numerics | `> 🧮 **Numerika.** …` | the numerics thread; ≥ 1 per block |
| Warning | `> ⚠️ **Pozor.** …` for pitfalls; `> ⚠️ **Verze.** V NumPy < 2.0 … ; modely to často nevědí.` for API changes; `> ⚠️ **Záměrná chyba.** Buňka skončí výjimkou – čti traceback odspodu.` immediately before a cell tagged `raises-exception` | |

`<details>` needs a blank line after `<summary>`; no emoji in `<summary>`.

### 4.4 Live Copilot demo (💬) – exact format

```
### 💬 Ukázka: <název>
**Nastavení:** Chat → *Ask* (nebo *Agent*, Session Target *Local*) · model *Auto* · kontext: `#file:…` / výběr buňky.
**Prompt:** „<exact Czech prompt>“
**Co čekáme:** <1–2 lines; both outcomes must teach>
[code] # --- Nezávislá kontrola ---   ← verifies whatever the assistant produced (analytic value, reference library, test)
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
     > **Režim AI u každé úlohy:** 🚫 bez AI · 🧑‍🏫 jen vysvětlení (agent `tutor`) · 🤝 AI smí psát kód, ty zadáváš, ověřuješ a zapíšeš „Použití AI“ · 🤖 agent podle protokolu (plán → krok → testy → diff → commit, `AI_LOG.md`). Pravidla: `docs/pravidla_AI.md`.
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

Implemented header layout (all 11 task notebooks): title · legend blockquote · „Jádro …“ paragraph · completions sentence · optional block notes (B07–B11: „**Rozpočet Copilotu na tento blok:** …“). Boxes in task notebooks and DUs are written **without** emoji (`> **Pozor.** …`, `> **AI past.** …`). Task cross-references: „úloha N v `NN_ukoly`“; supplement references „(→ 04x §1)“.

Prediction items use the v1 prediction-dict pattern (student fills `predictions = {...}`, the check cell compares with computed truth and reports which items differ, answers in a second `<details>`). 🤝/🤖 tasks end with the markdown line `Použití AI: …` to be filled.

### 4.7 DU and checkpoint formats

Unchanged from v1 (verified): `DUn/{zadani.ipynb, dun.py, tests/test_dun.py, conftest.py, AI_LOG.md (DU4+), data/}`; header `# DUn · <Název>` + one line `**<emoji> Režim: …** · 8 b + 2 b bonus · odevzdání v neděli N. týdne · odhad práce A–B h`; followed by one paragraph saying what the mode allows; sections Instrukce k odevzdávání (standard text from `docs/odevzdavani.md`; mode written in words there, defence „5 minut v bloku, bez AI“), Motivace, numbered parts, Ověření (DU4+), Bonus, Příprava na obhajobu, Použití AI / AI log. Checkpoint samples `Week_05/kontrolni_test_1_ukazka.md`, `Week_07/kontrolni_test_2_ukazka.md` (header line gets 🚫; 8 items, 15 min); banks in `_solutions/kontrolni_testy/` unchanged.

### 4.8 Czech language rules (from v1 §7.2, binding)

Prose Czech with full diacritics, second person singular, informal but precise; gender forms `/a` (`použil/a`, `sám/sama`); en dash `–`; decimal comma in prose and LaTeX (`0{,}5`), decimal point in code, inline code and quoted Python values; Czech quotes „…“; "úloha" for tasks, "úkol" for DU parts and agent jobs; week references `v bloku 7` / `(→ 07 §3)`; first occurrence of a technical term gives the English in parentheses. Code identifiers English (`snake_case`), comments and docstrings Czech (NumPy style with English section headers), assertion messages Czech. No emoji in code.

### 4.9 Glossary (use consistently)

pole (`ndarray`) · tvar (`shape`) · datový typ (`dtype`) · broadcasting (rozšiřování tvarů) · pohled (view) / kopie (copy) · souvislý v paměti (contiguous) · krok v paměti (stride) · ufunc · redukce podél osy · maska · pokročilé indexování (fancy indexing) · float (číslo s plovoucí řádovou čárkou) · strojové epsilon · zaokrouhlovací chyba · katastrofické krácení · přetečení/podtečení · tolerance (`rtol`, `atol`) · číslo podmíněnosti · reziduum · řád konvergence (pozorovaný) · vyrobené řešení (manufactured solution) · orákulum (nezávislá kontrola) · invariant / zákon zachování · tuhá (stiff) ODR · řídká/hustá matice · odkaz (reference), alias · měnitelný/neměnný (mutable/immutable) · hashovatelný · prostor jmen, obor platnosti · uzávěr (closure) · výjimka, traceback · aserce · test, testovací sada, fixture, parametrizace · mutační test · ladění, debugger, bod přerušení · virtuální prostředí, zámek závislostí (lock file) · balík, modul · profilování, benchmark · vektorizace · JIT překlad · vlákno/proces · asistent (chat), agent (edituje soubory a spouští příkazy) · prompt, kontextový soubor (`AGENTS.md`) · režim AI · AI log · servilnost (sycophancy) · zastaralé API · kredit (Copilot) · kontrolní test · DU · obhajoba.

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
└── <supporting dirs>             # priklad_testu/, tests_XX/, numkit/, statistiky/, messy/, numkit_patch/, c/
```

Week_12 and Week_13 contain only `README.md` (what happens in the project weeks, link to `projekt/`). Root: unchanged (`README.md`, `AGENTS.md`, `CLAUDE.md`, `.github/`, `docs/`, `projekt/`, `src/vvp/`, `tests/`, `tools/`, `student_template/`, `_solutions/` gitignored).

### 5.2 Masters and public copies (single source, unchanged tool)

- Both `XX_<tema>.ipynb` and `XX_ukoly.ipynb` are written as **masters** in `_solutions/Week_XX/` (same names) and generated with `uv run python tools/strip_solutions.py _solutions/Week_XX --out Week_XX`. Markers `# --- ŘEŠENÍ ---` / `# --- KONEC ŘEŠENÍ ---` in code cells; tags `needs-solution` (check cells) → `skip-execution` in public; `solution-note` markdown cells (teacher notes, e.g. "what to say at this point", demo fallback remarks) are removed from the public copy. **New in v2: the main notebook has a master too** (v1 lecture notebooks had none) – `tools/README.md` must say so.
- Supplements have no master (no stubs) and live only in `Week_XX/`. Header (implemented, all 11): `# NNx · Doplněk: <téma>` + „**Nepovinné, nezkouší se.** Rozšiřuje blok N (→ NN §m) o …; úlohy … ho používají/mohou použít.“; boxes with the §4.1 box emoji; ends with `## Shrnutí`.
- Both master and public copies must run top to bottom (`tools/run_notebooks.py _solutions/Week_XX Week_XX --check-clean`); `strip_solutions.py --check` must pass.

### 5.3 What happens to v1 files (WP owning the deletion in brackets)

| v1 | v2 |
|---|---|
| `Week_XX/XXa…XXf_*.ipynb` (all lecture notebooks) | **deleted** after their content is merged into the main notebook / supplement per the block outline [the block's WP] |
| `Week_XX/XX_cviceni.ipynb` + `_solutions/Week_XX/XX_cviceni.ipynb` | **deleted**; tasks move to `XX_ukoly.ipynb` masters per outline [block WP] |
| `Week_12/*`, `Week_13/*` notebooks | **deleted**; 12a–12c, 13a–13b → B11 main; 12d, 13d → `11x`; 13c → `11y`; 12e → B11 §3 (condensed); 12f, 13x_* → dropped [WP5, WP7] |
| `Week_12/workload.py`, `Week_13/c/`, `Week_13/tests_13/` | → `Week_11/workload.py`, `Week_11/c/`, `Week_11/tests_11/` [WP5] |
| `Week_11/data/{aku.csv, README.md, senzory.csv, generate_senzory.py}` | → `Week_09/data/` (used by `09x`) [WP7] |
| `Week_11/11*` notebooks | 11a–11c → B04 §6 (SymPy oracle, condensed) + `04x`; 11c §6 sycophancy → B08 💬; 11d → `09x` [WP2, WP4, WP7] |
| `Week_05/kontrolni_test_1_ukazka.md`, `Week_07/kontrolni_test_2_ukazka.md`, `_solutions/kontrolni_testy/` | keep; header gets `🚫`, "20 min" → "15 min" [WP3, WP4] |
| DU1–DU5 folders and masters | keep; adapt headers/texts per outlines (mode line, due weeks, references to blocks instead of lecture notebooks) [block WPs] |
| `Week_10/{numkit, statistiky, messy, numkit_patch}` | keep [WP6] |
| `Week_03/priklad_testu`, `tests_03`, `Week_01/priklad_testu`, `tests_01` | keep [WP1, WP2] |
| `docs/*` | rewrite `pravidla_AI.md`, `nastaveni_AI.md`; update `ai_tahak.md` (budget section, Copilot UI names), `odevzdavani.md` (blocks, DU5 due W12), `tutor_prompt.md` (= body of the tutor custom agent); keep `overovaci_checklist.md`, `review_checklist.md`, `checklist_grafu.md`, `AI_LOG_sablona.md` [WP0] |
| `README.md`, `AGENTS.md`, `student_template/*` | rewrite per §5.4 [WP0] |

### 5.4 Infra / docs / template changes (WP0)

- **`AGENTS.md` (course repo) ≤ 3 KB**: who the students are; the two-layer AI policy (one paragraph); task modes (one table row each); environment versions from `uv.lock`; current-API rules (one line each); numerical rules; tests never modified; honesty; repo map (5 lines). Rationale: sent with every Copilot request. `.github/copilot-instructions.md` = "Follow /AGENTS.md." `CLAUDE.md` = `@AGENTS.md`.
- **`.github/agents/tutor.agent.md`** (new, both repos): custom agent "tutor", read-only tools, instructions = `docs/tutor_prompt.md` (explain, ask guiding questions, never write solution code, answer in Czech, point to the relevant block). Verified in the testing round; fallback = paste `docs/tutor_prompt.md` into Ask.
- **`.vscode/settings.json`**: keep v1; `editor.inlineSuggest.enabled: false` stays (default off, toggled per task); add `"chat.agent.enabled": true`; drop obsolete settings only if the testing round shows they are ignored.
- **`docs/nastaveni_AI.md`**: rewrite from `06_copilot_free.md` §6.1 (setup, 8 steps), §6.2 (5-minute check), §4.3 (budget and habits), §4.5 (fallbacks), §3.3 (Free vs Student table). Tool names as of VS Code ≥ 1.120 (Session Target, Ask/Agent/Plan, Auto).
- **`docs/pravidla_AI.md`**: §3 of this file in Czech; weeks table → blocks table; remove "doplňování vypnuté do týdne 7" phrasing (now per task).
- **`docs/ai_tahak.md`**: add §0 "Rozpočet a návyky" (8 habits), update UI names; keep the spec template, protocol, prompts, failure catalogue.
- **`README.md`**: block table (§1), "Jak blok probíhá" (§2 template in 4 lines), Copilot Free line ("Every AI exercise fits in Copilot Free; Student gives more headroom"), assessment table, docs list; ≤ 150 lines.
- **`student_template/`**: README (blocks, `cp -r kurz/Week_XX cviceni/`, Copilot Free setup link, completions off by default), `AGENTS.md` ≤ 2 KB, `.github/agents/tutor.agent.md`, `.vscode/settings.json`, workflow unchanged, `AI_LOG.md` template at root removed (in-class log is a line in the task cell; DU4+ have their own).
- **CI**: matrix weeks `01–11` (`Week_12/13` have no notebooks; the job already skips missing folders – keep 13 entries or trim, either is fine); everything else unchanged. Runtime budget per week ≤ 10 min.
- **`tools/README.md`**: main notebooks now have masters; workflow unchanged. `tools/strip_solutions.py`, `tools/run_notebooks.py`, `src/vvp/*`, `tests/*`: **unchanged**.
- **`projekt/*`**: unchanged in substance; harmonogram → `outlines/project_weeks.md` (M1 Sun W11, M2 in W12 block, defence W13/exam), consultation format, defence 8 min.
- **`pyproject.toml`, `uv.lock`, devcontainer**: unchanged (mpi4py, cython stay for the supplements).

---

## 6. Assessment v2

| Component | Points | When | Mode | Notes |
|---|---|---|---|---|
| Kontrolní test 1 (Python object model, floats, exceptions) | 10 | start of B05, 15 min, paper | 🚫 | gate ≥ 5 (retake B06) |
| Kontrolní test 2 (NumPy memory model, broadcasting, conditioning) | 10 | start of B07, 15 min, paper | 🚫 | gate ≥ 5 (retake B08) |
| DU1–DU5 | 5 × 8 = 40 (+2 bonus each, cap 40) | DU1 B03→W5, DU2 B04→W6, DU3 B06→W8, DU4 B08→W10, DU5 B09→**W12** | DU1–3 🧑‍🏫, DU4–5 🤝 | visible tests in CI, hidden tests after the deadline (deterministic, no LLM grading), written parts read by the teacher; each student defends ≥ 1 DU |
| Projekt + obhajoba | 40 | released B10; M1 Sun W11 (topic, `AGENTS.md`, API spec, skeleton + CI green); M2 W12 block (first oracle tests, first convergence plot); submission exam period; defence W13 or exam period | 🤖 (defence 🚫) | rubric `projekt/rubrika.md` unchanged (10 spec+tests, 10 correctness, 5 performance, 5 quality, 10 defence) |

Pass: ≥ 51 points, both gates, project defended. **Teacher decisions (flag):** (T1) keep the two checkpoints or replace by oral checks (then DU 50 / project 50); (T2) DU5 due W12 (project week) vs W11 (collides with M1); (T3) defences in W13 for everyone ready vs all in the exam period; (T4) participation weight for in-class tasks (design: none).

---

## 7. Dependency map v2

| Block | Introduces | Relied on by |
|---|---|---|
| B01 | terminal + git (init/add/commit/diff/log/branch/merge/restore), VS Code/Jupyter, `uv run`, running pytest, Copilot Free setup + modes + quota habits, tutor agent, first Python (`print`, variables, `import math`, `def`) | all |
| B02 | names/objects/aliasing, mutable/immutable, containers, slicing, `+=`, int/float/IEEE 754, `isclose`, cancellation, `if/for/while`, functions (defaults, `*args`), tracebacks, debugger | B03 (exceptions, comprehension), B04 (scope), B05 (dtype/float), DU1 |
| B03 | iterators/generators, comprehensions, `enumerate`/`zip(strict=True)`, `sorted(key=)`, exceptions (`try/except/else/finally`, `raise from`, custom), `assert`, oracles (reference, identity, special values, **finite differences**), pytest as a user, own modules, `%timeit` | DU1 (module + tests), B04, B07 (convergence plot), B08 (toolkit), B10 (authoring tests) |
| B04 | LEGB, closures, late binding, mutable default, classes (`__init__`, `__repr__`, property, arithmetic/container dunders, `NotImplemented`, inheritance, `@dataclass`), **SymPy as oracle** (`symbols`, `diff`, `integrate`, `lambdify`, `.equals`) | DU2, B05 (ufunc notion), B08 (symbolic derivative as oracle), B10 (dataclasses in packages) |
| B05 | ndarray memory model (buffer/shape/strides/dtype), `finfo/iinfo`, NEP 50, overflow, `isclose/allclose` semantics, creation, `meshgrid(indexing=)`, `default_rng`, indexing/masks/`where`, view vs copy, in-place vs rebind | B06+, DU3, CP2, B07 (grids), B09 (sparse assembly indices) |
| B06 | broadcasting rules, outer/pairwise patterns, ufunc (`out=`, `reduce`, `at`), reductions `axis/keepdims`, `bincount`, `np.trapezoid`, `solve`/`lstsq`/`norm`/`cond`/`eigh`/`svd(Vh)`, residual check, Hilbert conditioning | DU3, DU5, B08 (Vandermonde), B09, B11 (vectorisation) |
| B07 | Matplotlib OO API, log-log convergence plot with reference slopes, errorbar, pcolormesh/imshow(origin, extent), contour, colormaps, figure checklist, **spec → generate → review → compare** with Copilot, `check_figure` | B08+ plots, DU4, DU5, project report |
| B08 | verification toolkit (`observed_order`, `assert_order`, oracles, tolerances, Richardson), `quad`/`trapezoid`/`simpson` orders, `solve_ivp` (tolerances, events, stiffness), own Euler/RK4 + order, interpolation vs fitting (`CubicSpline`, Runge), `curve_fit` + uncertainties + error propagation, `root_scalar` with bracket, sycophancy lesson | DU4, B09 (manufactured solutions), B10 (order tests), project |
| B09 | sparse array API, `diags_array`, `kron` Laplacian, `spsolve`/`splu`/`cg`, `eigsh(sigma=)`, explicit-diffusion stability, `scipy.fft` (`rfft/rfftfreq`, aliasing, spectral derivative) | DU5, project (A, E) |
| B10 | pytest authoring (approx, allclose, raises, parametrize, fixtures), numerical test types, mutation by hand, `uv` project workflow, `pyproject.toml`, src layout, CI, **agent protocol**, `AGENTS.md`, planted-patch review, AI log | project, B11 agent task |
| B11 | benchmarking (`vvp.bench`), scaling exponent, `cProfile`/`line_profiler`, cost model (boxing, temporaries, bandwidth, cache), hierarchy of fixes, `@njit`, `fastmath` tolerance, Amdahl, GIL in 2026, `prange` + race test | project performance part |

Rule: never use a concept before its block (no NumPy before B05 except the one-cell teaser in B01 and the version check in `01_ukoly` task 7 (Navíc); no Matplotlib before B07 – DU3's plotting cells are due after B07; no pytest authoring before B10 – only running given tests; `@dataclass` not before B04). `match` is taught only in the supplement `04x` §1 (used by B04 Navíc/Výzva tasks 7 and 10), not in a core notebook.

---

## 8. Work packages for parallel implementation

Each WP is self-contained given this file + its outlines. WP0 first (others import its docs only by name). All WPs: write masters in `_solutions/Week_XX/`, generate public copies, run both, run `ruff check`, delete the listed v1 files, update `README.md` block row only if WP0 has not already.

| WP | Scope | Creates | Reuses (v1) | Deletes |
|---|---|---|---|---|
| **WP0 Infra+docs** | §5.4 | `README.md`, `AGENTS.md` (≤ 3 KB), `.github/agents/tutor.agent.md`, `.vscode/settings.json`, `docs/{pravidla_AI, nastaveni_AI, ai_tahak, odevzdavani, tutor_prompt}.md` (rewrites), `tools/README.md` (one paragraph), `student_template/{README.md, AGENTS.md, .github/agents/tutor.agent.md, .vscode/settings.json}`, `projekt/zadani.md` §5–6 (harmonogram, defence), `Week_12/README.md`, `Week_13/README.md`, CI matrix | v1 docs, `06_copilot_free.md` | `student_template/AI_LOG.md` |
| **WP1 B01–B02** | `outlines/block_01.md`, `block_02.md` | `Week_01/{01_git_ai_python, 01_ukoly}`, `Week_02/{02_jadro_pythonu, 02_ukoly, 02x_doplnek_cisla}` + masters | 01a/01b/01c/01_cviceni, 02a–02d/02_cviceni, `priklad_testu/`, `tests_01/` | all v1 notebooks in Week_01, Week_02 |
| **WP2 B03–B04** | `block_03.md`, `block_04.md` | `Week_03/{03_iterace_vyjimky_overovani, 03_ukoly, 03x_doplnek_soubory}`, `Week_04/{04_funkce_a_tridy, 04_ukoly, 04x_doplnek_tridy_sympy}` + masters; DU1, DU2 header/text adaptations | 03a–03c/03_cviceni, 04a–04b/04_cviceni, 11a–11c (SymPy), DU1, DU2 | v1 notebooks in Week_03, Week_04 |
| **WP3 B05–B06** | `block_05.md`, `block_06.md` | `Week_05/{05_numpy_pole, 05_ukoly, 05x_doplnek_dtype}`, `Week_06/{06_numpy_broadcasting_linalg, 06_ukoly, 06x_doplnek_linalg}` + masters; CP1 sample header; DU3 adaptations | 05a–05d/05_cviceni, 06a–06c/06_cviceni, DU3, CP1 | v1 notebooks in Week_05, Week_06 |
| **WP4 B07–B08** | `block_07.md`, `block_08.md` | `Week_07/{07_grafy, 07_ukoly, 07x_doplnek_grafy}`, `Week_08/{08_scipy_integrace_ode_fit, 08_ukoly, 08x_doplnek_optimalizace}` + masters; CP2 sample header; DU4 adaptations | 07a–07c/07_cviceni, 08a–08d/08_cviceni, 11c §6, DU4, CP2, `data/kmity.csv` | v1 notebooks in Week_07, Week_08 |
| **WP5 B09 + B11** | `block_09.md`, `block_11.md` | `Week_09/{09_ridke_matice_fft, 09_ukoly}`, `Week_11/{11_vykon_a_paralelismus, 11_ukoly, workload.py, c/, tests_11/}` + masters; DU5 adaptations (due W12) | 09a–09b/09_cviceni, 12a–12c, 12e, 13a–13b, 12_cviceni, 13_cviceni, DU5, `butterfly_noise.wav` | v1 notebooks in Week_09; **all** of Week_12 and Week_13 except files moved |
| **WP6 B10 + project** | `block_10.md`, `project_weeks.md` | `Week_10/{10_testy_balicky_agent, 10_ukoly}` + masters; `projekt/*` text review | 10a–10d/10_cviceni, numkit, statistiky, messy, numkit_patch | v1 notebooks in Week_10 |
| **WP7 Supplements** | §1 "Suppl." column + outlines' "Doplněk" sections | `02x…11y` supplements listed in §1 (except those WP1–WP5 create inline – see each outline's "Doplněk" section: WP7 creates **07x, 08x, 09x, 10x, 11x, 11y**; WP1 creates 02x, WP2 03x/04x, WP3 05x/06x) | 07b §7–9, 08c/08d, 11d + `Week_11/data`, 10b, 12d, 13c, 13d | – |

Integration checklist (after all WPs): `uv sync`; `uv run ruff check .`; `uv run pytest tests`; `uv run python tools/run_notebooks.py Week_* _solutions/Week_* --check-clean -j 4`; `strip_solutions.py --check` for every week; emoji audit (grep markdown for any emoji outside the §4.1 set); forbidden-API grep (`np.random.rand|np.random.seed|fftpack|csr_matrix|odeint|interp1d|np.trapz|polyfit|setup.py|Axes3D|cmap="jet"|get_cmap|todense|nopython=True`) outside 🪤/⚠️ boxes; no `Týden`/`přednáška`/`cvičení`-week-line leftovers; README block table matches folders; `testing_plan.md` executed.
