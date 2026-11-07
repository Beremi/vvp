# Project weeks (W12, W13) and the exam period

**WP:** WP6 (text) + WP0 (`projekt/zadani.md` §5–§6, `Week_12/README.md`, `Week_13/README.md`). **Group size assumed:** ≈ 20 students per 180-min slot. **Project spec, topics, rubric:** `projekt/{zadani, temata, rubrika}.md` (v1, unchanged in substance). **AI mode:** 🤖 for the work (Copilot Free budget ≈ 1 agent session/week + Ask), 🚫 at the defence.

## Timeline

| When | Milestone | Checked how |
|---|---|---|
| B10 (W10) | project released; topic chosen by the end of the block (form in LMS: topic A–F, repo URL) | LMS form |
| Sun W11 | **M1**: `projekt/` in `vvp-DU` with `AGENTS.md`, `README.md` API spec draft (functions, shapes, dtypes, tolerances), package skeleton (src layout, `pyproject.toml`, `uv.lock`), CI green on the skeleton tests | teacher checks the repo asynchronously (10 min/student, Mon–Tue) and writes 1–3 lines into a `STATUS.md` issue/file per student |
| W12 block | **M2** (in class): ≥ 3 oracle-type tests written by the student (analytic, order, invariant/reference), first convergence plot in `report.ipynb`, `AI_LOG.md` with ≥ 1 plan request and ≥ 1 rejected output | 3-min stand-up per student (see below) |
| W13 block | **Defences** of students who submit by Sunday W12 (optional early slot); consultations for the rest | 8-min defence |
| Sunday before the exam-period defence | **Submission** = last commit before the deadline (date: teacher) | hidden checks: `uv sync --frozen`, `uv run pytest -q`, `ruff check`, `mypy` (basic), "Restart & Run All" of `report.ipynb` ≤ 5 min, `git diff` of `tests/` vs the AI log |
| Exam period | defences (8 min each) for everyone not defended in W13 | |

**Teacher decisions (flag):** T3 defences in W13 (early slot) vs all in the exam period; whether M1/M2 carry points (design: no points, but missing M1 costs 2 points of "Kvalita a reprodukovatelnost" and missing M2 costs 2 points of "Specifikace a testy"); the submission date.

## W12 – Projektový týden 1: práce + konzultace (180 min)

| min | segment |
|---|---|
| 0–10 | Úvod: M1 results summary (anonymised: how many green CIs, typical problems), today's goal = M2, the stand-up order (alphabetical, posted). |
| 10–30 | **Mini-lekce (markdown, projector): „Jak vypadá dobrý `report.ipynb` a dobrá obhajoba“** – the rubric line by line with one good/bad example each: a convergence plot with observed order and reference slope vs a plot without; an "Ověření" table with 3 independent oracles vs "testy prošly"; a profile before/after with the same tolerance test vs "zrychleno"; what the defence asks (explain a random function, live modification, predict before running). 10 slides' worth, in `Week_12/README.md`. |
| 30–165 | **Práce na projektu** with Copilot (agent sessions allowed; budget reminder: ≈ 1 session; Ask for the rest). In parallel, **stand-ups**: the teacher calls students one by one (3 min each ≈ 60 min for 20): student shows (1) `pytest -q` output, (2) the CI badge, (3) one oracle test and says why it is independent, (4) the next step. The teacher writes 1–2 lines into the student's `STATUS.md`. Students waiting keep working. |
| 165–180 | Závěr: common issues seen in the stand-ups (3 bullets), what to submit by W13 for the early defence slot, DU5 due Sunday. |

Rules in the room: agent sessions only on `.py` files with tests present first; `git commit` before each agent step; the teacher does not debug agent output – the student shows the diff and the test.

## W13 – Projektový týden 2: obhajoby + konzultace (180 min)

Two parallel tracks in the same room (or the second track in the corridor/online): **defences** at the teacher's desk, **work/consultations** for the others (a second teacher/assistant if available; otherwise students use the written `STATUS.md` feedback and the checklist).

| min | segment |
|---|---|
| 0–5 | Úvod: defence order (early-slot students, alphabetical), rules (🚫: laptop with the project open, chat closed, completions off; the teacher may ask to open the Copilot status dashboard). |
| 5–165 | **Obhajoby, 8 min each** (≈ 16–18 students per block; the rest in the exam period). Format: (1) 1 min – the student shows the convergence plot or the invariant check and names the oracles; (2) 3 min – the teacher picks a random function from the package: "vysvětli řádek po řádku; proč tahle tolerance"; (3) 3 min – live modification ("změň okrajovou podmínku / přidej metodu Heun / změň krok"), the student **predicts the effect before running** the test or the plot, then runs it; (4) 1 min – one question from the AI log ("co jsi odmítl/a a proč"). Grading note written immediately on the rubric sheet (`projekt/rubrika.md` table; defence 0–10 can lower the other parts). Meanwhile: others work; a sign-up sheet for 3-min consultations with the assistant or the teacher in the breaks between defences (every 5th slot is a 5-min buffer). |
| 165–180 | Závěr: what the exam-period defences look like, how the final grade is composed, course feedback form (anonymous, 5 questions: pace, usefulness of the AI parts, Copilot Free sufficiency, hardest block, suggestions). |

If fewer than 10 students take the early slot, W13 becomes a second consultation block (same stand-up format as W12, 3 min each) with defences only in the exam period.

## Consultation format (fits 20 students)

- **Stand-up, 3 min, in class** (W12, optionally W13): show tests + CI + one oracle, say the next step. No debugging; the teacher gives one direction.
- **Written status** (`STATUS.md` in the student's `projekt/`, or an issue in `vvp-DU`): template `Téma · API (3 řádky) · Testy (orákula, kolik) · CI (odkaz) · Výkon (co změřeno) · Blokuje mě · AI (sessions, kredity)`; updated by the student before W12 and W13; the teacher answers asynchronously in 1–3 lines.
- **No per-student 10-min consultations** (infeasible: 20 × 10 = 200 min).
- Copilot as consultant: students are reminded that Ask with the project `AGENTS.md` attached is the first consultant (≈ 1 credit per question); the teacher's time is for direction, not for debugging.

## Defence (8 min, 🚫) – checklist for the teacher

1. Project open in VS Code, chat closed, completions off (status bar visible).
2. Random function (dice/`random.choice` over the package's public functions).
3. Explain + one "why" on numerics (tolerance, method choice, stability).
4. Live modification with prediction → run → compare.
5. One AI-log question.
6. Score 0–10 on the sheet; note whether the other rubric parts should be lowered (cannot explain own code → yes).

## Copilot budget in project weeks

≈ 15 credits/week: 1 agent session (≤ 15 model calls, Plan first, tests first, stopping condition) + a few Ask turns. Students who run out: pair work in class (one drives, one verifies; both log), Copilot Student if approved, or finish by hand – the rubric rewards verification and understanding, not the amount of AI use.
