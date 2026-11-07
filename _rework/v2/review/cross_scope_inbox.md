# v2 cross-scope items (for the course-wide consistency audit)

- docs/odevzdavani.md standard DU instruction text has 🧑‍🏫 in the AI bullet; §4.1 allows emoji in a DU only in the header → write the mode in words in the standard text; align DU3 (still has 🧑‍🏫 in bullet).
- DU4 and DU5 use v1 wording „5 minut na cvičení“ for defences → align with docs/odevzdavani.md and DU1–DU3 (defence during independent work in a block).
- B02 task notebook uses ⚠️ in a box; B03/B04 task notebooks use no emoji in boxes (§4.1: task notebooks only mode emoji) → unify all task notebooks (no box emoji).
- strip_solutions now uses `# TODO: doplň` in %%bash/%%sh cells (Week_01 regenerated).
- B05/B06 reviewer: outlines block_05/06 time plans changed (B06 break after §2 ≈ min 60); curriculum §2 should say only 🔮/🪤 count in timing heuristic (doc-only).
- B10 reviewer: AI log rule aligned (🤝 → "Použití AI" line; 🤖 → also AI_LOG.md in task folder) — check B11 and all task notebooks match.
- Teacher decisions so far: `match` supplement-only (04x) vs core in B02; B04/B06 break timing; checkpoint paper-only; agent session cost calibration; W13 capacity 15 defences; maxRequests honoured?; git ≥ 2.28 on lab PCs; all 💬 fallbacks to be replaced by real captures in testing round.
- B09–B11 reviewer: Codespace "2-core" = 2 vCPU, likely SMT siblings of one physical core → measured on SMT: prange/BLAS S(2) ≈ 1.0, processes slower than serial. B11 now prints physical cores and states both cases; check `projekt/rubrika.md`/`zadani.md` performance part and any "2 jádra" claims; add an `lscpu` + B11 §4 check to `testing_plan.md`.
- B09–B11 reviewer: agent-written files must not live in `tmp/` (gitignored in student_template → no diff/commit). B11 fixed (`moments.py`, cffi files in week folder); check B10 / project instructions for the same pattern.
- DU5 "5 minut na cvičení" fixed (→ "v bloku").

**Stav (audit konzistence v2):** všechny položky vyřízeny, viz `audit_consistency_v2.md` (oddíl „Vyřízení cross_scope_inbox.md“).
