# Project milestones and defence week (v2.1)

Binding: `../ZMENA_v2.1.md`, `../curriculum_v2.md` §6. Student-facing sources:
`projekt/zadani.md`, `projekt/rubrika.md`, `Week_13/README.md`.
There are twelve teaching blocks; B12 is FEM in configuration `fem`.
Week 13 has defences and consultations, without new content.

## Timeline

| When | Milestone | Check |
|---|---|---|
| B10 | project released; topic and repo URL in LMS by the end of the block | LMS form |
| Sunday W11 | M1: topic, package skeleton, README specification draft, green CI | written feedback in `projekt/STATUS.md` |
| Sunday W12 | M2: three tests, first report output, first AI-log entries | written feedback in `projekt/STATUS.md` |
| Sunday W12 | optional early submission for W13 defence | last pushed commit before the deadline |
| W13 | defences; consultations for the others | 8-min defence |
| Sunday before the exam-period defence (date in LMS) | remaining submissions | last pushed commit before the deadline |
| exam period | remaining defences | same format as W13 |

## Project framework and assessment

Expected effort ≈ 10 h. Installable package, short README, three tests of at least two independent
oracle types, report with three outputs and two decisions (one prediction committed before computing),
short AI log, green pytest/ruff CI. Performance work, mypy strict, hypothesis/mutation tests,
AGENTS.md project section and rejected AI output are optional.
Rubric: 10 specification/tests + 15 verification/decisions + 10 answer/visualisation + 5 reproducibility
+ 10 oral defence = 50 b. Course: DU 50 b + project 50 b; pass ≥ 51 b and a defended project.
No additional minimum per part is set; this remains a teacher decision.

## W13 (180 min)

| min | segment |
|---|---|
| 0–5 | introduction and defence rules |
| 5–165 | sixteen 10-min slots: at most fifteen students (8 min defence + 2 min marking/change), final slot reserved |
| 165–180 | exam-period instructions, grading, feedback |

The defence: oracles 1 min + random function explanation 3 min + live modification with prediction
3 min + AI-log question 1 min. Chat closed, completions off; editor, terminal and NumPy/SciPy
documentation allowed. Defence can lower the other rubric scores if the student cannot explain the code.
If few students sign up, unused time goes to consultations; remaining defences are in the exam period.

## Consultations and AI budget

`projekt/STATUS.md` at M1/M2: topic · API · oracles · CI · outputs · blocker · AI sessions/credits.
Teacher replies asynchronously in 1–3 lines. During B11/B12 task time, a short question (≤ 3 min)
uses the test output, CI and one oracle. W13 consultations use the reserved or unused slots.
No ten-minute consultation for every student (20 × 10 = 200 min).
One short agent session/week (≤ 15 model calls, ≈ 15–30 credits) + at most two Ask turns;
plan first, tests first, stopping condition, one small step, diff and commit. Agent works on `.py`
files; test oracles and tolerances belong to the student. Every student also defends at least one DU
orally (5 min, without AI), which checks fundamentals independently of AI.
