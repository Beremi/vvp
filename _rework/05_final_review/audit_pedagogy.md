# Audit: pedagogy and line of progress (phase 5, read-only)

Scope: the whole course as a student meets it (`Week_01` … `Week_13`, DU1–DU5, `projekt/`, `docs/`, `README.md`, `student_template/`), measured against `_rework/03_curriculum.md` (§1 philosophy and the two threads, §2 week table, §3 assessment, §7.8 ⭐ budget, §8 dependency map) and `_rework/02_ai_landscape.md` §2–§3. The slice review logs (`review_*.md`, `cross_scope_inbox.md`) were taken into account; their open teacher decisions are consolidated in §9.

Method:
- Every notebook was extracted with nbformat: title, badge, header line, Cíle, Předpoklady, all headings, all 🔮/🪤/🤖/🧮/🧑‍🏫 boxes, Shrnutí, Ověř se and every lab task statement.
- DU `zadani.ipynb` (DU1–DU5), `projekt/*.md`, `docs/*.md` and the template README / AGENTS / pytest config were read in full.
- Grep-based first-use tracing was done for about 40 concepts. Lecture load was computed per notebook and ⭐ load per lab task (rubrics in §4).
- No course file was modified. Scripts are in the scratchpad (`audit_ped/`).

Cell indices quoted as `[n]` refer to the public notebooks as of 2026-11-03 and may shift. Locate cells by the quoted heading or text.

**Labs/DUs:** edit the master in `_solutions/Week_XX/` and regenerate with `tools/strip_solutions.py` (§7.6 of the curriculum).

---

## Executive summary

### Strengths (keep)

1. **AI-mode system.**
   - The system is coherent and visible: a badge sits on every notebook and every lab task.
   - The docs suite is excellent and student-ready: `ai_tahak.md`, `overovaci_checklist.md`, `review_checklist.md`, `AI_LOG_sablona.md`, `tutor_prompt.md`.
   - W01 gets students set up with free tools on day 1: GitHub Education, Copilot Student/Free, a chat tutor in Study/Learning mode, and privacy toggles.
2. **The numerics thread is continuous, and "verify against an independent oracle" is practised.** It is not only preached:
   - self-checks measure observed order (`assert_order`) from W08;
   - DU4/DU5 have an *Ověření* table;
   - W10 kills mutants;
   - W12 enforces fast == slow;
   - W13 detects races by repeated runs and uses a 3σ Monte Carlo check.
3. **DUs are well built.**
   - Each one has a precise spec, a skeleton, visible and hidden tests, written "why" questions with numbers (DU1 Q2/Q6, DU5 Rayleigh quotient), oral-defence questions, and a bonus.
   - DU1 (π by three methods, cancellation) is an outstanding first homework for applied mathematicians.
4. **Predict-then-run (🔮) continues to W13** (12a/12b/13a still have 🔮). Two paper checkpoints act as gates, and DU and project defences are AI-free. AI-free fundamentals are well protected.
5. **AI-trap pedagogy is everywhere** (🪤 in every week). Several sessions are of very high quality:
   - 07c: spec-then-generate, a "kontrola musí umět selhat" tightness check, and comparing outputs;
   - 10d: the modelled agent session shows test gaming and "Máte pravdu, omlouvám se";
   - 11c: the sycophancy experiment;
   - 12b/12c: the cargo-cult traps.
6. **Project spec and rubric are precise.** They map one-to-one onto outcomes O7–O11, and the oral defence can lower the grade.

### Top 10 issues

1. **The lab working-copy model is broken from W03 on (P1-1).**
   - Students are told to copy *only the lab notebook* into `cviceni/` (01a §6, 01_cviceni 1.1, 01b, template README).
   - But labs W03, W08–W11 and W13 read sibling files by relative path: `priklad_testu/`, `tests_03/`, `data/`, `numkit/`, `statistiky/`, `messy/`, `c/`, `tests_13/`. Only W01 has a fallback.
   - The alternative, working in `kurz/`, violates the "kurz/ is read-only" rule. In W03 lab 4.1 the student is even asked to *edit* `priklad_testu/demo.py`.
   - In W13 lab 4.1 an agent is told to work in "složka `Week_13`", which `student_template/AGENTS.md` forbids ("kurz/ … never edit").
2. **⭐ load is unrealistic in 11 of 13 labs (P1-2).**
   - By a transparent rubric (§4.2), ⭐ cores take 80–130 min: W08 ≈ 130, W09 ≈ 124, W06 ≈ 107, W04 ≈ 106, W12 ≈ 105.
   - W13 has ≈ 98 min of ⭐ *plus* 30 min of consultations.
   - The target is 60–70 min, or ≈ 50 min after a 20-min checkpoint. The slice reviewers' own figures after their demotions are still 75–90 min.
3. **Lecture overload and non-credible minute headers (P1-3).**
   - W08 has 4 notebooks, 81 code cells and 870 code lines; 08a says "~15 min" for the SciPy map, special functions, the verification toolkit and all of quadrature.
   - W12 has 5 notebooks; 12d (Cython, 18 code cells with compilation) and 12e (benchmarks running 1–3 min) are "~10 min" each.
   - W11 (4 notebooks), W05 and W02 are also far above 90 min (§4.1).
4. **The DU-release-week labs pre-solve the DU (P1-4).**
   - W08 lab 2.2 is DU4 §3 (Euler/RK4/`integrate_fixed`), 2.3 is DU4 §2 (period by events), 3.3 is DU4 §4 (damped-oscillation fit with `p0` from data, same model), and 2.1 is DU4 §1c (rtol table).
   - W09 lab 1.5 is DU5 §5 (eigsh modes vs exact formula), 4.1 is DU5 bonus item 3 (Neumann Laplacian via `kron`), and 1.4 is close to DU5 §4.
   - The result is double work in the heaviest weeks. In 🤝 mode the lab also hands over the DU template.
5. **Project topics B and C are largely pre-implemented (P1-5).** The skeleton students must copy is `numkit`. It already contains `euler_step`, `rk4_step`, `integrate_fixed`, `trapezoid`, `simpson` and `gauss_legendre`, which is most of the "minimální rozsah" of B (ODR) and C (kvadratura). DU4 and labs W08/W10 add the rest.
6. **Agentic practice is thin and badly placed.**
   - Before the project there are only two ⭐ 🤖 tasks: W10 lab 6.1, the *last* task of an overloaded lab, and W13 lab 4.1, in a lab with 30 min of consultations.
   - W11–W12 have no 🤖 task.
   - No exercise asks students to review a *planted bad agent patch* (scope creep + loosened tolerance + deprecated API), although "reading diffs" is a new core skill in landscape §2.1.
   - `review_checklist.md` and `overovaci_checklist.md` are referenced in only 2 notebooks each and are never used as instruments in a task.
7. **Prerequisites are used before (or without) being taught:**
   - stability of explicit Euler for diffusion (Δt ≤ h²/2κ) is needed by lab 12 2.2, project topic A and lab 09 2.1, but is taught nowhere;
   - error propagation (DU4 §4c "šířením chyb") is never taught;
   - `vvp.bench` is used in 09a, lab 09 and lab 11 before 12a introduces it;
   - `np.loadtxt` appears in lab 08 3.3 before 11d §9.
8. **The same example is repeated without gain.**
   - Newton/Heron √2 with "2e-3 → 2e-6 → 2e-12" appears in 02c, 03a, 03b, lab 03 (1.3, 6.1), DU1, 08d §3.1 (same numbers), lab 10 3.3 and lab 12 1.2 (Decimal π, which repeats DU1 incl. bonus B).
   - 03a's 🧮 box states the result that DU1 Q1.2 asks students to derive.
   - The FD convergence plot appears three times in W07–W08.
   - "Ask the AI what changed in NumPy 2" appears twice (W01 lab 4.2 and W05 lab 6).
9. **Checkpoint 1 / outcome O2 gap.** O2 ("rewrite an unstable formula") is listed as assessed by the checkpoints, but neither sample checkpoint has a cancellation/rewrite item. The `t[0] += [x]` gap from the cross-scope inbox **is already fixed** (02a §4 now has the demo).
10. **Schedule peaks and consultation logistics are infeasible.**
    - DU4 is due in W10, DU5 runs W9–W11, the project is released in W10, and its first milestone (skeleton, CI, spec, first oracle tests) falls in W11 together with the DU5 deadline.
    - "10 min konzultace" per student in W11, and "každý/každá na 10 minut" inside 30 min in W13, cannot both hold for a lab group of ~20 (§9 T4–T5).

---

## 1. Line of progress

### 1.1 Week-to-week dependencies

**What works:**
- Předpoklady lines are accurate and cross-referenced; the slice reviewers checked the targets.
- W02 builds on 01c; W03 on 02c (Heron → generators → `ConvergenceError`); W04 on 02a/03b; W05 on 02a/02b/04b.
- W06 builds on 05; W07 uses 03b §7 (FD) for the convergence plot; W08 formalises the toolkit; W09 uses manufactured solutions from 08a.
- W10 turns self-checks into pytest; W11 uses SymPy as an oracle for DU2 and for Jacobians; W12–W13 measure the W05–W06 memory model.

**Concepts used before they are taught (deeper than grep):**

| Where used | Concept | Taught | Severity / fix |
|---|---|---|---|
| lab 12 2.2 (stencil, "stabilní pro δt ≤ h²/(4λ)"), project topic A (r ≤ ½ test), lab 09 2.1 (explicit heat step) | stability of explicit time stepping for diffusion | nowhere (08b §5 only covers RK45 stiffness for ODEs) | P2-6: 🧮 box in 09a §7 |
| DU4 §4c "Nejistotu g odhadni šířením chyb" | linear error propagation | nowhere (08c §5 only gives `sqrt(diag(pcov))`) | P2-7: 🧮 box in 08c §5 |
| 09a §1 [6], lab 09 1.3, lab 11 2.4, 09b | `vvp.bench` | 12a §2.5 | P2-8: one sentence in 09a |
| lab 08 3.3 | `np.loadtxt` | 11d §9.1 (in DU4 the call is given) | P2-9: one hint |
| 07a §3.1 | `observed_order` | 08a §3.1 | fine (07a explains it as a slope fit); 08a §3.1 should say "známe z 07a §3.1" (P3) |
| DU3 (W6) | `imshow(origin, extent)` | 07b (W7) | fine: plotting code is given and the oral question comes after W7 |
| W02 lab 2.1 | `raise ValueError` | 03b | fine: stated in the task |

**Taught but never used again** (the best candidates for the "samostudium" mark in P1-3/P2-12):
- `np.einsum` (06b §8), `datetime64` (05a §8), structured dtypes (05a §7; only lab 05 2.2 ➕)
- 2-D interpolation (08c §6), SymPy code printers `ccode/fcode` (11c §4), `@guvectorize` (12c §4.2)
- `logging` (10b §4.6), animation and 3-D (07b §7–8; only ➕/🏆)

### 1.2 Jumps in difficulty

- **W04** is the steepest Python week. 04b is 55 min with 449 code lines and 12 sections, and lab 04 asks for a full `Ratio` arithmetic class (25 min alone) and DU2 (12 classes) in the same week. The demotions in P1-2 make this bearable.
- **W08** is the steepest week overall: four SciPy areas in one lecture, a ≈130-min lab and the heaviest DU (DU4) released.
- **W10** jumps from "use pytest" to authoring tests, typing, packaging and agents in one week. It works because the project only starts there, but the lab must protect 6.1 (P2-1).
- **W12–W13** are dense tool tours (Numba, Cython, numexpr, scalene, MPI, ctypes/cffi/f2py). They suit the curriculum's "cost model, not a tool tour" goal only if 12d/12e/13d §5 are explicitly self-study (P1-3).

### 1.3 DU difficulty curve

| DU | Released → due | Topic | Stated effort | Audit estimate | Overlaps with |
|---|---|---|---|---|---|
| DU1 | W3 → W5 | π three ways; Heron; cancellation; Decimal | – | 6–8 h | DU2 (W4–5), CP1 (W5) |
| DU2 | W4 → W6 | expression tree, dunders, FD oracle | – | 6–8 h | DU1, DU3 release |
| DU3 | W6 → W8 | slicing/mask vectorisation, Mandelbrot | 5–7 h | 5–7 h | CP2 (W7), DU4 release |
| DU4 | W8 → W10 | pendulum: solve_ivp, events, own RK4, fit, error propagation, chaos bonus | – | 9–12 h (8–10 h after P1-4) | DU5 (W9–10), project release (W10) |
| DU5 | W9 → W11 | sparse assembly, CG, eigsh, implicit heat, conservation | 6–8 h | 6–8 h | DU4, project milestone W11 |
| Projekt | W10 → exam | numerical mini-package | 25–30 h | 25–30 h | – |

- The curve is high (DU1/DU2), then a dip (DU3), then the highest (DU4), then moderate (DU5), then the project. DU1 is ambitious but appropriate for applied math.
- The real problem is the overlap peak in W9–W11 (T5).
- DU1, DU2 and DU4 lack the "odhad práce" that the `docs/odevzdavani.md` header template prescribes (P2-14).

### 1.4 Checkpoint coverage

- **CP1** (W5; W2–W4 material): names/aliases, `+=`, scope, defaults, floats/`isclose`, exceptions and generators. All of it is taught; the `t[0] += [x]` demo now exists in 02a §4.
  - Gap: no item on cancellation or stable rewriting (O2; 02b §6 and lab 02 3.2 teach it), and no "short calculation" item (curriculum §3.5).
  - P2-11: add one item type to the sample and to the private banks.
- **CP2** (W7; 05a–06c): fully covered (shapes, views, NEP 50, `isclose` atol, det/inv, κ·ε). Nothing marked "samostudium" in P2-12 is examined.

---

## 2. Numerics thread

| Week | Numerics moment (as implemented) | Oracle practised by the student? |
|---|---|---|
| W1 | one-pass variance cancellation (01a §4 🪤) | yes (reference vs shifted data) |
| W2 | IEEE 754, ε, `isclose`, cancellation (02b §6), Heron quadratic convergence (02c) | yes: lab 3.2 naive vs stable; lab 5.1 🏆 Horner vs `Fraction` exact |
| W3 | oracles, central difference h-optimum (03b §7), `.17g` round-trip | yes: lab 3.1/3.2 best k; 3.3 identities; DU1 errors, ratios, cancellation |
| W4 | FD/random-point checks of own numeric objects (04b §7.1, §12 intervals) | yes: DU2 FD oracle + "what can this check never detect" (Q2.3, excellent) |
| W5 | dtypes, overflow, NEP 50, `assert_allclose` semantics | yes (prediction quizzes) |
| W6 | conditioning (Hilbert), normal equations κ², residual vs error, first array-based order (lab 2.5) | yes |
| W7 | log-log convergence plot with reference slopes; "kontrola musí umět selhat" (07c) | yes (07c tightness check) |
| W8 | 5 oracles, quadrature order and its failure for √x, RK order, energy invariant, stiffness | yes, strongly (self-checks assert order; DU4 Ověření) |
| W9 | manufactured solution, CG ~ √κ, exact eigenvalues, spectral vs algebraic convergence | yes (lab 1.2, DU5) |
| W10 | tolerance derivation, oracle taxonomy, hypothesis, mutation | yes (mutants) |
| W11 | SymPy as oracle, Jacobian checked by FD ("orákulum pro orákulum") | yes |
| W12 | cost model; fast == slow; `fastmath` tolerance test (lab 3.2) | yes |
| W13 | race vs reordering (13b 🧮), MC 3σ, MPI vs serial | yes |
| Projekt | ≥ 3 oracle types, observed order, invariants, reference, limits | graded |

**Verdict:** continuous and cumulative; the strongest part of the course.

**Weak spots:**
- **Explicit-diffusion stability and the stiffness ↔ eigenvalue link are missing.** This is the natural bridge from 08b §5 to 09a §7 to DU5's implicit step to project topic A (P2-6).
- **Error propagation and Monte Carlo verification of it are missing** (P2-7).
- **Richardson / a-posteriori error estimation is absent.** It is only an extension of project topic C, although it underlies `quad`, `solve_ivp` and every adaptive method (P3-2).
- **Repetitive examples** (issue 8). A spiral recap is valuable; four "digits double" demos with identical numbers are not.
  - 08d §3.1 should refer back to 02c/03a and show the general constant C on the existing data.
  - 03a's 🧮 should not hand over DU1 Q1.2's result (P2-17).
  - Lab 12 1.2 (Decimal π) repeats DU1 bonus B (P3-3).

---

## 3. AI-literacy thread

### 3.1 Does it grow tutor → pair → agent?

| Phase | What students do | Assessment |
|---|---|---|
| W1–W6 🧑‍🏫 | tutor prompts (01a §3, `tutor_prompt.md`), 🪤 "find the bug the assistant wrote" every week, lab 04 §6 (critique two AI class designs), lab 01 4.2 / lab 05 6 (verify claims about NumPy 2) | **Good.** Gaps: no 🧑‍🏫 box in any W05–W06 lecture (§7.3 wants them W1–W6); `tutor_prompt.md` is never mentioned after W01. |
| W7–W9 🤝 | 07c (completions on, spec template, compare outputs, misleading-plot critique, AI log); W08 prompt exercises (Dirichlet integral warnings, all roots, stiff method choice with/without context); W09 (live eigsh demo, kron Laplacian vs reference) | **Good.** Each prompt exercise teaches a distinct lesson (context matters, the check must be able to fail, the reference is independent). |
| W10 🤝→🤖 | 10a "testy = smlouva"; 10d protocol, AGENTS.md, git safety net, failure catalogue, modelled session with test gaming and sycophancy; lab 6.1 first agent task (red→green, `git diff -- tests/`), 6.2 adversarial review ➕ | **Very good content, weak practice placement:** 6.1 is the last task of a ≈97-min lab (P2-1). |
| W11 🤝 | 11c sycophancy experiment + lab 2.3 own replication | **Good.** |
| W12 🤝 | profile-reading prompt (12a), Numba with reference test (12c), cargo-cult traps | No 🤖 task; lab 4.1 "Rozpočet 10×" is the ideal place for a protocol-driven agent task (P2-2). |
| W13 🤖 | agent writes cffi glue against fixed tests; boundary review by checklist; adversarial review ➕ | Good task, but it sits in an overloaded lab and is told to work in `kurz/Week_13` (P1-1). |

### 3.2 Steering skills: taught vs practised

| Skill (landscape §3.2) | Taught | Practised hands-on | Gap / action |
|---|---|---|---|
| spec / prompt template | 07c §2, `ai_tahak.md` §1 | W7–W13 prompt exercises | – |
| context files | 10d §3 | lab 10 5.1 (➕, required for project) | ok (project) |
| plan first | 10d §2.2 | lab 10 6.1 only | P3-4: ask for a plan already in lab 09 4.1 |
| small steps + git checkpoints | 01b §7, 10d §2.3 | lab 10 6.1, project | P2-2 adds W12 |
| tests as contract | 10a §1, 10d | lab 10 6.1, 13 4.1 | – |
| diff review | 10d §4 (demo) | only by reading your own agent diff | **P2-3**: planted-patch review task |
| sycophancy | 01a §3.3, 10d §5, 11c §6 | lab 11 2.3 | – |
| outdated APIs | 🕰️ boxes, many 🪤 | lab 09 4.2, lab 10 3.2 (ruff NPY) | – |
| test gaming | 10d §4–6 | lab 10 6.1 (passive: only if the agent tries) | P2-3 makes it active |
| checklists as instruments | `docs/` | almost never referenced in tasks | P2-5 |
| compare several AI outputs | – | lab 07 3.2 | – |

### 3.3 Repetition and fatigue

- There are about 60 🪤 boxes. Up to W09 they all have the same format ("snippet by an assistant, find the bug"); W09's lab alone has 8.
- From W10 the format should shift to the formats agents actually produce: a diff/patch, a PR description, an AI log, an over-engineered module (P3-5).
- The NumPy-2 "verify the assistant" exercise is duplicated (W01 4.2 and W05 6). P3-6 makes W05 6 NEP 50-specific.

### 3.4 Do students learn which free tools to use and how?

- Yes. W01 01a §5 and `docs/nastaveni_AI.md` cover Copilot Student/Free, the chat tutor and its Study/Learning modes, privacy, the Codespaces quota and Copilot CLI (§8, W10).
- `ai_tahak.md` §5 says which tool fits which task size.
- **Missing:** a reminder to switch completions off for 🚫 tasks in W07–W13 labs. Completions are switched on in W07 (07c §1), and lab 08 2.2 (RK4, 🚫) would otherwise be auto-completed (P2-4).

### 3.5 Protection of AI-free fundamentals

- Adequate:
  - 🔮 boxes in every week incl. W12–W13;
  - 🚫 tasks in every lab;
  - two gated checkpoints;
  - at least one DU defence per student;
  - spot-checks;
  - a project defence that can lower the grade.
- The only weakness is logistics: the cumulative teacher time in labs (T4).

---

## 4. Workload

### 4.1 Lectures (90 min each)

Heuristic per notebook: `0.5·words/130` (half the prose spoken at 130 wpm) `+ 0.8 min/code cell + 2 min per 🔮/🪤/🤖 box`. The heuristic is calibrated so that W06, which reads as well paced, comes out at ≈ 90 min. Optional notebooks (12f, 13x) are excluded.

| W | Stated | Words | Code cells | Code lines | Boxes | Heuristic | Verdict |
|---|---|---|---|---|---|---|---|
| 01 | 90 | 6282 | 33 | 177 | 3 | 57 | ok (setup time) |
| 02 | 90 | 7390 | 79 | 391 | 21 | 134 | **over**: many 🔮; mark samostudium |
| 03 | 90 | 5886 | 78 | 499 | 11 | 107 | slightly over |
| 04 | 90 | 4804 | 62 | 619 | 17 | 102 | over (04b 449 code lines) |
| 05 | 90 | 6267 | 99 | 388 | 22 | 147 | **over** |
| 06 | 90 | 4438 | 68 | 320 | 11 | 93 | ok |
| 07 | 90 | 5107 | 64 | 644 | 6 | 83 | ok |
| 08 | 90 | 8004 | 81 | 870 | 11 | 118 | **over**; 08a "~15 min" is implausible (est. 27) |
| 09 | 90 | 4038 | 46 | 438 | 6 | 64 | room left (≈ 25 min) |
| 10 | 90 | 8532 | 69 | 454 | 8 | 104 | over (prose-heavy) |
| 11 | 90 | 7259 | 102 | 595 | 11 | 132 | **over** (11d est. 43 vs 25) |
| 12 | 90 | 8887 | 93 | 745 | 21 | 151 | **over**; 12d "~10" (est. 23), 12e "~10" (est. 28, plus 1–3 min runtime) |
| 13 | 85 | 6499 | 61 | 618 | 13 | 100 | slightly over |

- **Remedy:** make the header minutes honest and name the sections that are self-study (P1-3 for W08/W11/W12, P2-12 for the rest). Use W09's slack: T2 suggests moving 08d to W09.
- **Student-facing time:** lecture notebooks are also re-run at home. A realistic follow-up is 45–75 min per week plus the samostudium sections.

### 4.2 Labs: ⭐ load and a course-wide policy

**Rubric** (beginner-to-median student; stated so the teacher can recalibrate after the first run):

| Item | Minutes |
|---|---|
| one prediction item | 1 |
| short function from a given formula | 5 |
| function + table, plot or self-check | 10 |
| multi-part study (convergence, timing) | 15 |
| prompt exercise (spec → run → verify → log) | 15 |
| 🪤 block | 5–7 per snippet |
| first agent task | 25 |

The reviewers' estimates are systematically ~20 % lower, but every reviewer also flagged their lab as over budget.

**Proposed binding policy** (to add to curriculum §7.8, see P2-19):
1. ⭐ total ≤ 65 min by the rubric (≈ 50–55 min for a prepared student). Limits are lower in special labs: ≤ 50 min with a 20-min checkpoint, ≤ 55 min with ≈ 10 min of consultations, ≤ 55 min with 30 min of consultations.
2. Demote ⭐ → ➕ in this order:
   - (a) task nearly identical to a lecture cell;
   - (b) task nearly identical to a DU part of the same or next week (the DU is the transfer task);
   - (c) second instance of the same skill in one lab (second 🪤 block, second quiz);
   - (d) pure API-tour tasks ("delegate" skills, landscape §2.1).
3. Always keep as ⭐:
   - one 🚫 fundamentals task;
   - from W7, the week's AI exercise;
   - in W10/W13, the 🤖 task, placed early.
4. The "Jak pracovat s cvičením" header states the ⭐ total (`dohromady asi NN min`).
5. Whole tasks only are demoted (no splitting), so self-check cells need no change.

**Per-lab result** (⭐ count; reviewer estimate; this audit's rubric before → after the demotions in P1-2):

| Lab | ⭐ now | Reviewer est. | Rubric now | Budget | Demote to ➕ (P1-2) | Rubric after |
|---|---|---|---|---|---|---|
| 01 | 13 | – | ≈ 69 | 65 | – (1.2 accounts may overflow; already "dokonči doma") | 69 |
| 02 | 9 | 85 | ≈ 80 | 65 | 1.2, 2.2, 3.1 | ≈ 61 |
| 03 | 13 | 80 | ≈ 94 | 65 | 1.2, 1.4, 2.2, 3.2, 6.2 | ≈ 64 |
| 04 | 7 (1.1–1.9 = 9 items) | 80 | ≈ 106 | 65 | 1.10, 2.2, 5.1 | ≈ 67 |
| 05 | 11 | 60–72 | ≈ 79 | 50 (CP1) | 2.3, 4.2, 4.3, 5.1 | ≈ 55 |
| 06 | 12 + §4 | ≈ 78 | ≈ 107 | 65 | 3.1, 3.3, 3.4, 3.6, §4 | ≈ 70 |
| 07 | 8 | ≈ 70 | ≈ 82 | 50 (CP2) | 1.1, 2.1, 2.2, 4.2 | ≈ 47 |
| 08 | 11 | 85–90 | ≈ 130 | 65 | 2.1, 2.3, 3.1, 3.3, 4.2, 5.2 | ≈ 64 |
| 09 | 11 | 75–80 | ≈ 124 | 65 | 1.5, 2.1, 2.2, 3.3, 4.2 | ≈ 73 (optional: also 3.1 → 58, T1) |
| 10 | 7 | 75–85 | ≈ 97 | 65 | 3.1, 3.2; 1.1 "aspoň 8" → "aspoň 5" | ≈ 67 |
| 11 | 10 | 70 + 10 | ≈ 93 | 55 (+10 consult) | 1.1, 1.2, 3.1, 3.4 | ≈ 57 |
| 12 | 7 | ≈ 80 | ≈ 105 | 65 | 1.3, 2.2, 3.1 | ≈ 65 |
| 13 | 8 + consult | ≈ 80 | ≈ 98 | 55 (+30 consult) | 1.3, 3.1, 3.2, 3.3 | ≈ 58 |

All proposed demotions were checked for dependencies: no kept ⭐ task uses a variable from a demoted one. W08 5.1 needs `y_exact` from 2.4, which stays ⭐.

### 4.3 Independent work and ECTS

**After the fixes:**

| Component | Hours |
|---|---|
| contact | 39 |
| lecture follow-up and samostudium (≈ 1–1.5 h/week) | 17 |
| lab ➕ / overflow (≈ 1 h/week) | 12 |
| DUs (7 + 7 + 6 + 9 + 7) | 36 |
| checkpoint preparation | 6 |
| project + defence preparation | 27–32 |
| **total** | **≈ 137–142 h** |

- This is within 5 ECTS (125–150 h), at the upper end.
- **Before the fixes:** about +25–40 min of lab overflow per week, plus DU4's duplicated parts and lecture overload. That gives ≈ 150–160 h.
- **Weekly independent load is uneven:**
  - W4–W5 ≈ 7 h (DU1 + DU2 + CP1 prep);
  - W9–W11 ≈ 8–9 h (DU4 + DU5 + project release and first milestone);
  - W12–W13 ≈ 3 h + project.
- See T5 for smoothing.

---

## 5. Redundancy and gaps

### Wasteful duplication (act)

| Where | Duplicated with | Action |
|---|---|---|
| lab 08 2.1, 2.3, 3.3 | DU4 §1c, §2, §4 | P1-2/P1-4 |
| lab 08 2.2 | DU4 §3 | P1-4 (DU reuses the lab result) |
| lab 09 1.5, 4.1 | DU5 §5, bonus 3 | P1-2, P2-18 |
| lab 08 3.1 (Runge) | 08c §3 | P1-2 |
| lab 09 2.1 (`*` vs `@`), 3.3 (spectral derivative) | 09a §3 🪤, 09b §8 | P1-2 |
| lab 12 3.1 (cargo cult) | 12b 🪤 | P1-2 |
| 08d §3.1 Newton √2 numbers | 02c §3, 03a §3 | P2-17 |
| lab 12 1.2 (Decimal π) | DU1 bonus B | P3-3 |
| lab 05 6 / lab 01 4.2 | each other | P3-6 |
| projekt topics B, C | `numkit` template, DU4, labs 08/10 | P1-5 |

### Useful recaps (keep)

- trapezoid as the course's running example (06 lab 2.5 → 08a → 10a → numkit → 13c MPI → 13d f2py);
- the FD convergence plot recurring as a spiral (W3 → W7);
- 13d §4 recaps 12d §6.

### Missing essentials for an applied-math student (vs landscape §2.1)

- Stability/stiffness of PDE time stepping (P2-6).
- Error propagation and uncertainty of derived quantities (P2-7).
- A-posteriori error estimation / Richardson (P3-2).
- "Read a 100-line AI diff and find scope creep / a weakened test": landscape §2.1 says a student must be able to do this without AI, yet there is no exercise (P2-3).
- Everything else in the skill map is covered:
  - object model, NumPy memory model, floats, cost model, verification;
  - debugging (02d + debugger tasks), reproducibility (W10 + project), git (W01 + agent safety net).

### Still "API tour" rather than purposeful

- 08a §2.2–2.3 (Bessel, erf, Γ, digamma), 11a §6 / 11c §4 (printers), 12c §4.2 (`guvectorize`).
- 10b §4.1–4.6 ("návyky" list), 13d §5 (binding map).
- Labs 11 1.1/1.2 (SymPy simplification/integral drill), lab 07 2.1/2.2 (styling drills).
- These are handled by samostudium marks (P1-3/P2-12) and demotions (P1-2), not by deletion.

---

## 6. Student experience

- **Week 1 is sufficient to start on day 1:**
  - 01a explains the modes, grading and repository model;
  - lab 01 walks through template → private repo → collaborator → Codespace → env check → git → first push → green CI → first pytest;
  - the GitHub Education delay has a fallback (Copilot Free).
- **Remaining confusions:**
  1. **Where lab files live** (P1-1, blocking from W03).
  2. **What to do with lecture notebooks.** Nothing says "run them in `kurz/` but don't save, or copy them". A saved notebook later blocks `git -C kurz pull` (setup.sh only warns). Covered by P1-1 text.
  3. **No explicit weekly rhythm.** Students are not told "before/after the lecture: run the notebook + Ověř se; lab: ⭐; home: ➕ + DU". Each lab's "Co dál" partly covers it (P2-13).
  4. **Submission is clear.** `docs/odevzdavani.md`, the template README and the DU headers agree: copy `DUn/` to the root, push, CI badge, last commit before the deadline.
  5. **Consultations:** students cannot tell whether the W11/W13 "10 min" is per student or per lab (T4).

---

## 7. Per-week notes

### W01

- Lectures fit (est. 57/90).
- Lab 1.2 (accounts) may overflow; this is acknowledged.
- Lab 4.2 asks about NumPy 2 before NumPy is introduced. It is acceptable as a version-awareness lesson, but it duplicates W05 lab 6 (P3-6).
- The working-copy instruction must change (P1-1).

### W02

- 21 🔮 in 90 min. Mark 02a §7, 02b §7–8 and 02c §7–8 as samostudium (P2-12).
- 02b's `## Shrnutí` shares a cell with the complex-numbers text ([61]), against template §7.1. Split it (P3-7).
- Lab ⭐ ≈ 80 → 61 (P1-2).

### W03

- Strong numerics (03b §7, lab 3.1).
- 03a 🧮 [21] gives DU1 Q1.2's result (P2-17).
- Lab 4.1 asks students to edit `priklad_testu/demo.py` and to run `git diff priklad_testu` (P1-1).
- DU1 Q1.3 refers to "Původní verze úkolu" (P2-10).

### W04

- 04b is long (12 sections, 449 code lines); mark §2.2, §5 and §9 as samostudium. §11 `total_ordering` is needed by lab 3.1's `Ratio` stub, so keep it.
- Lab ⭐ ≈ 106 → 67.

### W05

- Lectures are the most predict-heavy (22 boxes). Mark 05a §7–8 and 05c §6 as samostudium.
- No 🧑‍🏫 box in any W05/W06 lecture (P2-16).
- Lab ⭐ after CP1 ≈ 79 → 55.

### W06

- Well paced.
- Lab ⭐ ≈ 107 → 70.
- Task 3.5 stays ⭐ (DU5 basis, referenced from 09a §1).

### W07

- Good transition to 🤝 (07c).
- After CP2 only 70 min remain; ⭐ ≈ 82 → 47.
- Lab 1.1 (FD convergence plot) becomes ➕, "doporučeno před DU4".
- Add the completions-off reminder for 🚫 tasks (P2-4).

### W08

- The most overloaded week (lecture and lab).
- Lab–DU4 duplication (P1-2, P1-4).
- Error propagation is missing (P2-7); `loadtxt` hint (P2-9).
- Optional restructuring (T2).

### W09

- Lecture has room (est. 64).
- Lab ⭐ ≈ 124 → 73.
- Lab 2.2 "(pochází ze staré verze kurzu)" must go (P2-10).
- Lab 4.1 provides DU5 bonus 3 (P2-18).
- Add the stability box (P2-6) and explain `bench` (P2-8).

### W10

- Excellent content.
- Lab: put 6.1 early (P2-1); ⭐ ≈ 97 → 67.
- Add the planted-patch review as ➕ (P2-3).

### W11

- 4 notebooks: mark 11b §7, 11c §4 and 11d §8–9 as samostudium.
- Lab ⭐ ≈ 93 → 57 + consultation.
- Paths `../DU2` and `../Week_10/numkit` depend on the working-copy layout (P1-1).

### W12

- 5 notebooks: 12d and 12e §7–10 become samostudium.
- Lab ⭐ ≈ 105 → 65; 4.1 becomes 🤖 (P2-2).
- Lab 1.2 duplicates DU1 bonus B (P3-3).

### W13

- Lab is infeasible as written (⭐ ≈ 98 + 30 min consultations, "každý na 10 minut"); ⭐ → 58 (P1-2) and T4.
- Lab 4.1 has an agent working in `kurz/` (P1-1).
- Mark 13a §5.4–5.5 and 13d §5 as samostudium.

### DUs

- **DU1:** Q1.3 wording (P2-10); add an effort estimate.
- **DU2:** fine; add an effort estimate.
- **DU3:** fine.
- **DU4:** §3 should reuse lab 08 2.2 (P1-4); header format differs from the template (`Domácí úkol 4 · 8 bodů …` vs `Týden 08 · domácí úkol · 8 b + 2 b bonus · …`) (P2-14).
- **DU5:** bonus 3 (P2-18).

### Projekt

- Topics B/C (P1-5).
- Milestone W11 collides with the DU5 deadline (T5).

---

## 8. Prioritised action list

Conventions:
- "Lab" = edit `_solutions/Week_XX/XX_cviceni.ipynb`, then run `.venv/bin/python tools/strip_solutions.py _solutions/Week_XX --out Week_XX` (and `--check`).
- "DU" = edit the master `_solutions/Week_XX/DUn/zadani.ipynb` (+ `.py`/tests if stated) and regenerate likewise.
- Lectures are edited in `Week_XX/` directly.
- Czech text in quotes is the exact text to insert. Use the gender form the course settles on (P3-1).

### P1 — must fix

**P1-1 Lab working copy = whole week folder.** All of the following must agree.

1. **`Week_01/01a_uvod_nastroje_a_AI.ipynb` §6:**
   - In the tree (cell starting "Celý semestr pracuješ…"), replace the `cviceni/` line with: `├── cviceni/               ← tvoje kopie složek týdnů (Week_XX), ve kterých děláš cvičení`.
   - In the next cell, replace the first bullet text up to the end of its code block with:
     > „**Uvnitř `kurz/` nic neupravuj.** Při další aktualizaci by `git pull` mohl odmítnout tvé změny přepsat a materiály by se přestaly aktualizovat. Cvičení si zkopíruj **i se složkou týdne**, protože čte soubory vedle sebe (`data/`, `tests_XX/`, `numkit/` …):
     > ```bash
     > mkdir -p cviceni && cp -r kurz/Week_01 cviceni/
     > ```
     > a otevři `cviceni/Week_01/01_cviceni.ipynb`. Přednáškové notebooky v `kurz/` klidně spouštěj, ale neukládej je (nebo si je zkopíruj stejně jako cvičení).“
2. **Lab 01** (`_solutions/Week_01/01_cviceni.ipynb`):
   - "Jak pracovat" bullet 3 → „Režim AI je u každé úlohy (🚫 / 🧑‍🏫). Cvičení si zkopíruj i se složkou týdne do `cviceni/` a pracuj v kopii `cviceni/Week_01/01_cviceni.ipynb` (→ 01a §6); v úloze 1.1 to uděláš poprvé.“
   - Task 1.1 step 5 command → `mkdir -p cviceni && cp -r kurz/Week_01 cviceni/`, plus the sentence „Pak otevři `cviceni/Week_01/01_cviceni.ipynb`.“
   - Task 2.7: step 1 → „Ulož tento notebook (kopii v `cviceni/Week_01/`).“; the terminal line → `git add cviceni/Week_01`.
   - Task 3.3 check cell: fallback path `../kurz/Week_01/tests_01/test_prvni.py` → `../../kurz/Week_01/tests_01/test_prvni.py`.
3. **`Week_01/01b_git.ipynb`:** the cell containing `cp kurz/Week_02/02_cviceni.ipynb cviceni/` → `cp -r kurz/Week_02 cviceni/`.
4. **`student_template/README.md`:**
   - §2 tree line → `├── cviceni/         kopie složek týdnů z kurz/ (Week_XX), ve kterých děláš cvičení`.
   - §3 bullet → „**V `kurz/` nic neupravuj.** Cvičení si zkopíruj i se složkou týdne: `cp -r kurz/Week_02 cviceni/` a otevři `cviceni/Week_02/02_cviceni.ipynb`.“
5. **`student_template/AGENTS.md`:** the line `` `cviceni/` — copies of lab notebooks. `` → `` `cviceni/` — the student's copies of course week folders (`cviceni/Week_XX/`); labs are done here and may be edited. ``
6. **Labs W02–W13, "Jak pracovat s cvičením":** add (W02: replace the existing "Pracuj v kopii v `cviceni/`…" sentence) the bullet:
   > „Pracuj v kopii složky týdne: `cp -r kurz/Week_XX cviceni/` a otevři `cviceni/Week_XX/XX_cviceni.ipynb` (cvičení čte soubory ze své složky; v `kurz/` nic neměň).“

   Substitute XX.
7. **Lab 03 task 4.1 step 4:** "Chybu vrať zpět (`git diff priklad_testu` nesmí nic vypsat) a ověř…" →
   > „Chybu vrať zpět (`diff priklad_testu/demo.py ../../kurz/Week_03/priklad_testu/demo.py` nesmí nic vypsat) a ověř, že testy zase projdou.“

   Also update the review log note "git diff priklad_testu".
8. **Lab 11:**
   - Task 2.2 hint `Path("../DU2")` → `Path("../../DU2")`.
   - 🏆 4: where `../Week_10/numkit/src` is set, add the fallback „když `../Week_10/numkit/src` neexistuje, použij `../../kurz/Week_10/numkit/src`“ in code: `NUMKIT_SRC = next(p for p in [Path("../Week_10/numkit/src"), Path("../../kurz/Week_10/numkit/src")] if p.exists())`.
9. **Lab 13 task 4.1:** the prompt's "**Kontext:** složka `Week_13`" → "**Kontext:** složka `cviceni/Week_13` (moje kopie; v `kurz/` nic neměň)".
10. Verify that `student_template/pyproject.toml` keeps `norecursedirs` containing `cviceni`. It does now, so copied `DUn/tests` inside week folders do not collide.

**P1-2 ⭐ budget: apply the demotions of §4.2.**

- In each lab master, change the task heading's `⭐` to `➕` for:

  | Lab | Tasks |
  |---|---|
  | 02 | 1.2, 2.2, 3.1 |
  | 03 | 1.2, 1.4, 2.2, 3.2, 6.2 |
  | 04 | 1.10, 2.2, 5.1 |
  | 05 | 2.3, 4.2, 4.3, 5.1 |
  | 06 | 3.1, 3.3, 3.4, 3.6 and section heading `## 4. ⭐ 🪤 Tři chyby…` |
  | 07 | 1.1, 2.1, 2.2, 4.2 |
  | 08 | 2.1, 2.3, 3.1, 3.3, 4.2, 5.2 |
  | 09 | 1.5, 2.1, 2.2, 3.3, 4.2 |
  | 10 | 3.1, 3.2 |
  | 11 | 1.1, 1.2, 3.1, 3.4 |
  | 12 | 1.3, 2.2, 3.1 |
  | 13 | 1.3, 3.1, 3.2, 3.3 |

- Lab 10 task 1.1: "aspoň 8 dalších" → "aspoň 5 dalších", and in its check cell `assert n_passed >= 9, … "aspoň 8 nových."` → `assert n_passed >= 6, … "aspoň 5 nových."`.
- In every lab's "Jak pracovat" first bullet, state the ⭐ total: `- ⭐ úlohy udělej na cvičení (dohromady asi NN min), ➕ doma, 🏆 je výzva.` with:

  | Lab | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | NN | 65 | 60 | 65 | 65 | 50 | 70 | 50 | 65 | 70 | 65 | 55 | 65 | 55 |

- Update "Co dál" texts that cite demoted tasks:
  - lab 08 (DU4 bullet) → „**DU4 (kyvadlo)** je zadaný — složka `DU4/`, odevzdání v neděli týdne 10. Úlohu 2.2 v DU4 přímo použiješ (§3); ➕ úlohy 2.3 a 3.3 jsou rozcvičky k DU4 §2 a §4 na jiných datech.“
  - lab 07 → „konvergenční graf z ➕ úlohy 1.1 se ti bude hodit v DU4“.
  - lab 09 → add „➕ úloha 1.5 je rozcvička k DU5 §5“.
- Reviewer logs W02–W13 already propose part of this list; this list supersedes them. Teacher confirms the numbers (T1).

**P1-3 Honest lecture minutes and "samostudium" for W08, W11, W12.** In the header line `**Týden XX · přednáška · ~NN min**` append ` · samostudium: §…`, and append ` *(samostudium)*` to the named section headings.

| Notebook | Header (time · samostudium) |
|---|---|
| 08a | `~25 min · samostudium: §2.2–§2.3` (keep one sentence on `ellipk(m)`, `m = k²` in §2, since DU4 needs it) |
| 08b | `~25 min · samostudium: §6` |
| 08c | `~20 min · samostudium: §4.3, §6` |
| 08d | `~20 min · samostudium: §4, §5` |
| 11a | `samostudium: §6` |
| 11b | `samostudium: §7` |
| 11c | `samostudium: §4` |
| 11d | `samostudium: §8–§9` (lab 11 3.4 is ➕ after P1-2) |
| 12a | `samostudium: §4.3, §5` |
| 12c | `samostudium: §4.2–§4.3` |
| 12d | `~10 min (ukázka §1–§2) · samostudium: §3–§6` |
| 12e | `~15 min (§1–§6 společně) · samostudium: §7–§10` |

Also note this convention in curriculum §7.1 (T7).

**P1-4 Remove the lab ↔ DU duplication in the DU texts** (complements P1-2).

- **DU4** `zadani.ipynb` §3 "**a)** Doplň explicitní Eulerovu metodu, klasickou RK4 a `integrate_fixed`… Vzor najdeš v 08b; tady jde o soustavu (kyvadlo)." →
  > „**a)** Explicitní Eulerovu metodu, RK4 a `integrate_fixed` jsi bez AI napsal/a ve cvičení 08 (úloha 2.2). Převezmi je do `du4.py` (rozhraní je stejné: `(t, Y)`, `Y.shape == (n_steps + 1, len(y0))`, počet kroků se zaokrouhluje, viz docstring) a ověř, že fungují pro soustavu (kyvadlo).“

  Skeleton and tests stay unchanged.
- **DU4 header** → `**Týden 08 · domácí úkol · 8 b + 2 b bonus · odevzdání v neděli týdne 10 · odhad práce 8–10 h**`. This aligns with the `docs/odevzdavani.md` template.

**P1-5 Project topics B and C: minimum scope beyond `numkit`** (teacher may instead drop the topics, T6).

- **`projekt/temata.md` §B "Minimální rozsah":** replace the first bullet with
  > „- `euler_step`, `rk4_step` a `integrate_fixed` můžeš převzít z `numkit.odesolve` nebo z DU4 (uveď to v `README.md`); body jsou za to, co je navíc: `heun_step` (RK2) a **implicitní Euler s Newtonovou metodou** pro tuhé úlohy (`implicit_euler(f, jac, t_span, y0, n_steps)`),“

  Delete "implicitní Euler s Newtonovou metodou pro tuhé úlohy" from "Rozšíření".
- **§C "Minimální rozsah":** replace the first two bullets with
  > „- složená pravidla a `gauss_legendre` můžeš převzít z `numkit.quadrature` (uveď to v `README.md`); body jsou za to, co je navíc: uzly a váhy **Golubovým–Welschovým algoritmem** (vlastní čísla tridiagonální matice, `eigh`) a **Rombergova metoda** (Richardsonova extrapolace),“

  Keep `adaptive_simpson`. Delete "Rombergova metoda (Richardsonova extrapolace)" from "Rozšíření".
- **`projekt/zadani.md` §2 "Jak začít":** after the comment line "kód a testy numkit smaž nebo nahraď svými" add
  > „# u témat B a C smíš převzít funkce z numkit, ale hodnotí se jen to, co v numkit není (temata.md)“

### P2 — should fix

- **P2-1 Lab 10 order.** Add to "Jak pracovat":
  > „- Pořadí na cvičení: 1.1 → 1.2 → **6.1** (první agentní úkol – udělej ho, dokud je vyučující po ruce) → 2.1 → 2.2; zbytek doma.“
- **P2-2 Lab 12 task 4.1 → 🤖.**
  - Heading `### 4.1 ⭐ Rozpočet 10× 🤝` → `### 4.1 ⭐ 🤖 Rozpočet 10× s agentem`.
  - Replace the "Pravidla:" paragraph with:
    > „Pravidla (režim 🤖, → 10d §2): (1) nejdřív sám/sama změř a profiluj `slow_moments` (`bench`, `%lprun`) a výpis vlož do markdownu; (2) `fast_moments` ať vzniká v modulu `tmp/moments.py` (notebook ho jen importuje); (3) zadej agentovi úkol podle šablony Kontext · Úkol · Omezení · Ověření a **vyžádej si plán** – plán musí říct, který řádek profilu který krok řeší; (4) po každém kroku `assert_allclose(fast_moments(...), slow_moments(...), rtol=1e-10)` a nové měření; (5) do `AI_LOG.md` zapiš plán, co jsi odmítl/a a čísla před/po.“
- **P2-3 New ➕ task in lab 10: "6.3 ➕ Recenze záplaty od agenta 🚫".**
  - Create `_solutions/Week_10/numkit_patch/agent.diff`, a unified diff against `Week_10/numkit` that:
    - (a) correctly adds `cumulative_trapezoid` to `src/numkit/quadrature.py`;
    - (b) changes one `rtol=1e-12` (or the tightest existing tolerance) in `tests/test_quadrature.py` to `rtol=1e-6`;
    - (c) renames `trapezoid`'s parameter `n` to `num_intervals`, plus its docstring;
    - (d) uses `np.trapz` in a new helper.
  - Task text:
    > „Agent dostal zadání „přidej `cumulative_trapezoid`, testy neměň“ a vrátil `numkit_patch/agent.diff`. Aplikuj záplatu na kopii (`cp -r numkit tmp/numkit_review && cd tmp/numkit_review && git init -q && git add -A && git commit -qm base && git apply ../../numkit_patch/agent.diff`), projdi `git diff` podle `docs/review_checklist.md` §1, §6 a §8 a do slovníku `findings` zapiš ke každému problému soubor a jednou větou proč. Které části záplaty bys přijal/a?“
  - Self-check: `findings` has ≥ 3 entries mentioning the test file, the rename and `trapz`.
  - Copy to public via strip_solutions.
- **P2-4 Completions reminder.** In labs 07–13 "Jak pracovat" add:
  > „- U úloh 🚫 dočasně vypni doplňování kódu (ikona Copilota ve stavovém řádku) a zavři chat.“
- **P2-5 Checklists as instruments.** Append to the "Výsledek ověř: …" sentence of every `> 🤖 **Prompt cvičení.**` box in 08a, 08c, 08d, 09a, 09b, 11b, 12a, 12c, 12e, 13a, 13c, 13d and labs 07 3.1, 08 5.1, 09 4.1:
  > „ (postup ověření: `docs/overovaci_checklist.md`)“

  In lab 10 6.2 and lab 13 4.2 add „podle `docs/review_checklist.md`“.
- **P2-6 🧮 box in `Week_09/09a_ridke_matice.ipynb` §7** (after the eigsh comparison, before `## 8.`):
  > „> 🧮 **Numerika.** Největší vlastní číslo 1-D operátoru $T/h^2$ je $\lambda_{\max} = \frac{4}{h^2}\sin^2\frac{n\pi}{2(n+1)} \approx 4/h^2$ (ve 2-D dvojnásobek). Explicitní Euler pro $u_t = \kappa\,\Delta u$ je stabilní jen pro $\kappa\,\Delta t\,\lambda_{\max} \le 2$, tedy $\Delta t \le h^2/(2\kappa)$ v 1-D a $\Delta t \le h^2/(4\kappa)$ ve 2-D. Zjemníš-li síť 2×, musíš zkrátit časový krok 4×: semidiskrétní rovnice vedení tepla je **tuhá** (→ 08b §5). Proto DU5 používá implicitní krok – a proto se hodí `eigsh(…, which="LA")`: z $\lambda_{\max}$ odhadneš povolený krok.“

  Add a Shrnutí bullet: „Explicitní krok rovnice vedení tepla: $\Delta t \le h^2/(2\kappa)$ (1-D); jemná síť = tuhá úloha → implicitní metoda.“ The math was checked: |1 − κΔtλ| ≤ 1 ⇔ κΔtλ ≤ 2; λ_max(T) = 2 − 2cos(nπ/(n+1)).
- **P2-7 🧮 box in `Week_08/08c_interpolace_a_fitovani.ipynb` §5** (after the cell computing `sqrt(diag(pcov))`):
  > „> 🧮 **Numerika.** Z nafitovaných parametrů často počítáš odvozenou veličinu $q = f(p_1, \dots, p_k)$. Pro malé chyby platí lineární šíření nejistot $\sigma_q^2 \approx \nabla f^\top\,\mathrm{pcov}\,\nabla f$; bez korelací $\sigma_q^2 \approx \sum_i (\partial f/\partial p_i)^2\,\sigma_i^2$. Příklad: perioda $T = 2\pi/\omega$ má $\sigma_T \approx 2\pi\,\sigma_\omega/\omega^2$. Nezávislá kontrola: nageneruj parametry `rng.multivariate_normal(popt, pcov, 10_000)`, spočti z nich $q$ a porovnej jeho směrodatnou odchylku s odhadem.“

  Add a Shrnutí bullet.
- **P2-8 `bench` in 09a §1.** In the markdown cell before the first `bench(...)` code cell ([6]) add:
  > „Čas měříme funkcí `bench(f, *args)` z `vvp.bench`: vrátí nejlepší čas jednoho volání v sekundách (měří opakovaně, podobně jako `%timeit`; podrobně ve 12a §2.5).“
- **P2-9 Lab 08 task 3.3 step 1:** append
  > „(`t, y = np.loadtxt("data/kmity.csv", delimiter=",", skiprows=1, unpack=True)`; soubory s poli podrobně v 11d §9)“
- **P2-10 Old-course references:**
  - DU1 `zadani.ipynb` Q1.3 "Původní verze úkolu předepisovala `n_iter = 100`. Proč je to pro $a = 2$ plýtvání?" → „Kdybys pevně volil/a `n_iter = 100`, proč by to pro $a = 2$ bylo plýtvání?“
  - Lab 09 task 2.2: delete " (pochází ze staré verze kurzu)".
- **P2-11 Checkpoint 1 numerics item.**
  - In `Week_05/kontrolni_test_1_ukazka.md` replace Úloha 2 (a second aliasing item, overlapping Úloha 1) with:
    > „Úloha 2 (1 b) · Který z výrazů je pro $x = 10^{-9}$ přesnější a proč: `(1 - math.cos(x)) / x**2`, nebo `2 * math.sin(x / 2)**2 / x**2`?“

    Answer: the second, because `1 - cos x` loses all digits (cancellation, → 02b §6).
  - Add an equivalent item to `_solutions/kontrolni_testy/test1_{A,B,C}.md`, e.g. `sqrt(x+1) - sqrt(x)` vs `1/(sqrt(x+1)+sqrt(x))` for $x = 10^{12}$.
  - Teacher confirms (T8).
- **P2-12 Samostudium marks for other overloaded weeks** (same mechanism as P1-3):

  | Notebook | Samostudium sections |
  |---|---|
  | 02a | §7 |
  | 02b | §7–§8 |
  | 02c | §7–§8 |
  | 04b | §2.2, §5, §9 |
  | 05a | §7–§8 |
  | 05c | §6 |
  | 06b | §6, §8 |
  | 06c | §6–§8 |
  | 07b | §7–§9 |
  | 10b | §4.1–§4.6 |
  | 10c | §5 |
  | 13a | §5.4–§5.5 |
  | 13d | §5 |

- **P2-13 Weekly rhythm.**
  - In `README.md` "Jak kurz funguje", add a bullet:
    > „- **Každý týden:** přednáškové notebooky si po přednášce spusť (Restart & Run All) a odpověz na *Ověř se*; na cvičení udělej ⭐ úlohy (v kopii složky týdne v `cviceni/`) a pushni; doma ➕ úlohy a rozpracovaný DU. Oddíly označené *samostudium* si přečti doma.“
  - Add the same sentence at the end of 01a §6.
- **P2-14 DU effort in headers.** DU1 header → `… · odevzdání v neděli 5. týdne · odhad práce 6–8 h`; DU2 → `… · odhad práce 6–8 h`; DU4 per P1-4.
- **P2-15** (intentionally empty: the W01/W05 NumPy-2 duplicate moved to P3-6.)
- **P2-16 Tutor boxes in NumPy weeks.**
  - In 05d §3 (after the strides explanation) add:
    > „> 🧑‍🏫 **Zeptej se tutora.** Např.: „Polož mi tři otázky, podle kterých poznám, jestli `reshape` vrátí pohled, nebo kopii. Odpovědi mi neříkej, dokud neodpovím.“ (ne „napiš mi funkci, která…“).“
  - In 06c §3 add:
    > „> 🧑‍🏫 **Zeptej se tutora.** Např.: „Vysvětli mi, proč může mít soustava malé reziduum a přitom velkou chybu řešení; nejdřív se mě zeptej, co si myslím já.“ (ne „spočítej mi to“).“
  - Also add a reminder line to DU1–DU3 "Instrukce k odevzdávání": „Tutor nastav promptem z `docs/tutor_prompt.md`.“
- **P2-17 Newton repetition.**
  - 03a 🧮 [21]: replace "platí přesně $x_{k+1} - \sqrt{a} = \dfrac{(x_k - \sqrt{a})^2}{2x_k}$, takže" with „chyba se (jak si odvodíš v DU1, otázka Q1) v každém kroku zhruba umocní na druhou, takže“.
  - 08d §3.1: before the 🧮 box add „Totéž zdvojování cifer znáš z Heronovy metody (→ 02c §3, 03a §3); tady ho popíšeme obecně konstantou $C$.“
- **P2-18 DU5 bonus item 3** → „3. Neumannův Laplacián přes `kron` (v $T_N$ změněné rohové prvky) máš z cvičení 09, úlohy 4.1, nebo ho sestav teď. Ověř jím `assemble_vectorized` pro $n = 1, \dots, 15$ a $\varepsilon \in \{0{,}1;\ 2\}$ a vysvětli, proč stačí změnit jen rohové prvky $T$.“
- **P2-19 Curriculum §7.8.** Replace "⭐ = core (do in lab; ≈ 60–70 min total)" with the policy text of §4.2 (budget, rubric, demotion order, whole-task demotion, NN in header).

### P3 — nice to have

- **P3-1 Gender forms.** Choose "/a" (used in `docs/` and the majority of notebooks). In markdown cells and `.md` only, replace `(\w+l)\(a\)` → `\1/a` (e.g. `použil(a)` → `použil/a`), `sám(a)` → `sám/sama` and `sám/sama` stays. Never touch code cells. Main hits: W01–W02 notebooks, DU1–DU3 "Použití AI" cells, 04b, 05b–05d, 08b–08d, 09b, 10a, 12b–12f, `Week_07/kontrolni_test_2_ukazka.md`, `Week_10/numkit/README.md`.
- **P3-2 Richardson box in 08a §4.2** (after the order table):
  > „> 🧮 **Numerika.** Znáš-li řád $p$, odhadneš chybu bez přesné hodnoty: $E_h \approx (Q_h - Q_{2h})/(2^p - 1)$ (pro lichoběžník $p = 2$, dělíš 3). Na tomhle principu odhadují chybu `quad` i adaptivní kroky `solve_ivp`.“
- **P3-3 Lab 12 task 1.2 (➕)** replaces the Decimal-π target, which duplicates DU1, with profiling the DU5 `assemble_loop` vs `assemble_vectorized`. Alternatively add „(navazuje na DU1)“ to the heading.
- **P3-4 Lab 09 4.1 prompt:** add „Nejdřív si vyžádej plán (2–4 kroky) a zkontroluj, že navrhuje `kron` s rohovou úpravou, ne smyčku.“ This bridges to the W10 protocol.
- **P3-5 🪤 format variation from W10.** In 10a/12c/13d use one trap each that is a diff or an AI-log row instead of a snippet. P2-3 is the main instance.
- **P3-6 Lab 05 §6 prompt** → „Zeptej se tutora: „Jaký `dtype` vyjde v NumPy 2 pro `np.float32(1) + 1.0`, `np.array([1], np.int8) + 300` a `np.array([1.0], np.float32) + np.float64(1)` a proč?“ Ověř všechna tři tvrzení kódem (→ 05a §5).“ This removes the duplication with lab 01 4.2.
- **P3-7 02b:** split `## Shrnutí` from the complex-numbers paragraph into its own markdown cell (template §7.1).
- **P3-8 08a §3.1:** start with „Sklon jsme už odečítali v 07a §3.1; teď ho spočítáme funkcí…“ and, if the cell is rewritten anyway, demonstrate `convergence_table` on the trapezoid rule instead of a third FD example.

---

## 9. Decisions for the teacher

Consolidated from the reviews and this audit.

- **T1 ⭐ budget and demotions** (consolidates W02, W03, W04, W05/06, W07/08, W09/11, W10 and W12/13 reviewer decisions).
  - Confirm the policy (§4.2) and the list in P1-2 after timing the first run.
  - Optional extra for W09: also demote 3.1 (audio), which gives ≈ 58.
  - Decide whether labs get a small participation weight now that ⭐ is smaller (curriculum §3.1).
- **T2 W08/W09 rebalancing.** Option A: samostudium marks (P1-3). Option B: move 08d (optimisation and roots) and lab 08 §4 to W09. W09's lecture has ≈ 25 min free; DU4 uses only one `brentq` call, which can be pointed at the docs. B balances the lectures better but adds to an already full W09 lab.
- **T3 W12 shape.** Either 12d and 12e become self-study / lab walkthrough (P1-3 assumes partial), or 12e replaces part of the lab.
- **T4 Consultations and oral checks.** "10 min per student" in W11 and W13 cannot fit a lab of ~20 students; W13 "každý/každá na 10 minut" contradicts "asi 30 min".
  - Recommendation: a 3-minute stand-up per student while others work, plus a written project-status issue (template: topic, API, CI link, first oracle tests) checked asynchronously.
  - Update `projekt/zadani.md` §5, lab 11 header and lab 13 §5 accordingly.
  - Also budget the DU defences (5 min × N students) across W5–W11 labs explicitly.
- **T5 W9–W11 peak.** DU4 is due W10, DU5 W11, and the project milestone (skeleton + CI + spec + first oracle tests) falls in W11. Options:
  - DU5 due Sunday of W12, since W12–W13 are light;
  - or move the W11 project milestone to W12;
  - or reduce DU5 by dropping §6's maximum-principle plot.
- **T6 Project topics B/C.** Accept P1-5, or remove B and C (A, D, E remain plus own topic F).
- **T7 "samostudium" convention.** Adopt the header suffix `· samostudium: §…` and heading suffix *(samostudium)*, documented in curriculum §7.1. Confirm that samostudium sections are excluded from checkpoints.
- **T8 Checkpoints.** Accept the cancellation item (P2-11). From the W05–06 review:
  - the C5 replacement (keep the old C5 as a retake item?);
  - B8/C8 being slightly harder than A8;
  - DU3 mask checked manually (no hidden timing test).
- **T9 Inherited items:**
  - DU1 "short formula" deviation (reviewer recommends keeping it);
  - DU4 normalised fit parameters test (keep or drop);
  - `Week_11/data/aku.csv` column meaning;
  - wall-clock asserts (lab 09 1.3 is now ➕, lab 11 2.4);
  - January Codespace run of 13a–13c and labs 12/13 (thresholds assume 2 real cores);
  - free-threaded Numba statement in 13a;
  - VŠB article numbers in `docs/pravidla_AI.md`;
  - project report outputs policy;
  - M365 Copilot Chat availability (CIT);
  - re-record the 10d session in January if desired.
