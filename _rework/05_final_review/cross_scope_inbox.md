# Cross-scope issues reported by slice reviewers (to be routed)

## From review W05-06
- W09 DU5 references W05 lab task as „Síťová matice“; actual title „Indexy sousedů na mřížce“ → fix in W09 DU5.
- W02 02a: no explicit demo of `t[0] += [x]` (tuple containing list) trap, which checkpoint 1 relies on (sample item 3, A3, B3) → add to 02a (or 02_cviceni).
- (ignored) ruff format instability of stripped stubs: CI format check only covers src/tools/tests, notebooks not format-checked.

## From review W03-04
- 11c heading "## 5. DU2 vs SymPy" → "vs." (W11).
- Lab ⭐ loads still ~80 min in W02, W03, W04 (target 60–70) → teacher decision / auditor.

## From review W09-11
- 08a has no §4.1 heading but is referenced (sent to W07-08 reviewer).
- Gender forms mixed across course (e.g. "naučil/a" vs "naučil(a)") → auditor: pick one convention.
- Curriculum AI-log column names differ from docs/AI_LOG_sablona.md → auditor (docs template is the reference).
- W12/W13 labs lack "Týden XX · cvičení" line (sent to W12-13 reviewer).
- aku.csv column meaning unknown → teacher.

## From review W10+docs
- W05/W06 lab badges lack closing period → auditor.
- DU3 says "keep outputs in the notebook", other DUs silent → auditor: unify across DU1–DU5 per docs/odevzdavani.md.
- Teacher: verify VŠB article numbers in docs/pravidla_AI.md; project report outputs policy; M365 Copilot Chat via CIT; ⭐ demotions.

## Status (consistency audit)
All items above resolved or routed to the teacher – see `audit_consistency.md` („Cross-scope inbox – status“).
