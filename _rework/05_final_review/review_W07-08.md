# Review W07–W08 (incl. DU4, checkpoint 2)

Scope: `Week_07/`, `Week_08/`, `_solutions/Week_07/`, `_solutions/Week_08/`, `_solutions/kontrolni_testy/test2_*`.
Method: every notebook executed and its outputs compared with the prose. Every checkpoint snippet was run in NumPy 2.5.4. The DU4 test suites were run against the master, against an alternative correct implementation (RK45/LSODA/BDF/Radau, 08b-style `integrate_fixed`, zero-crossing `p0` + bounds) and against 8 plausible wrong variants. Both data generators were re-run and their output compared byte-for-byte with the committed CSVs.

## Opraveno

### Checkpoint 2
- `_solutions/kontrolni_testy/test2_A.md` Ú6: the answer key gave the wrong output format. NumPy prints `[  0 100 -56] float64`, not `[   0  100  -56]`; corrected.
- test2_A Ú2: the fix "po řádcích" was ambiguous. It now says "k `i`-tému řádku přičti `i`".
- test2_A Ú8: reworded the `eig` vs `eigh` answer to match 06c §5.2. `eig` does not *always* return a complex dtype.
- `Week_07/kontrolni_test_2_ukazka.md`: the promise "ostré varianty se liší jen čísly a tvary" was false, because variants A/B/C use different items of the same type. Reworded. Also polished the wording of Ú7 ("dvojnásobkem").
- All other answers (sample, A, B, C) are verified correct, and all items stay within W5–W6 material. A9 (halving the step) uses convergence order from W3/06_cviceni 2.5.

### 07a
- Cross-references: `(→ 03c §3)` pointed to "Soubory", but raw strings are in **03c §2** (fixed twice). `03b §7` was made more precise as `03b §7.1`.
- §3 predict-then-run explanation was **factually wrong**. It said the default is `nonpositive="mask"` (points vanish). The Matplotlib 3.11 default is `"clip"`: points are mapped far below the axis and the line drops off the bottom edge. Verified via `LogScale` signature and the transform. Rewrote the explanation and the Shrnutí bullet.
- "varuje od 20 obrázků" → "při více než 20".
- Fixed the double period in the 🪤 quote.

### 07b
- §6 polar ⚠️ box was **wrong**. It claimed that after `set_rlim(0, …)` negative radii are "drawn reflected". In fact Matplotlib masks them (the transform returns NaN). The rose only looks right because every petal is traced twice. Rewrote the box and added the explicit reflection recipe.
- §3 matrices: "pětibodový Laplace na mřížce 5 × 8" was not true. The ±1 couplings cross grid rows (188 vs 174 nonzeros). Reworded as "band structure similar to the 5-point Laplacian (09a)".
- SVD images: "řád k" → "hodnost k", matching the 06c terminology.
- §4: the lightness plot labels `RdBu_r` as "monotónní: False" without comment. Added a sentence explaining that a diverging map peaks in the middle by design.

### 07c (first 🤝 week)
- §1 told students to enable completions via the status-bar toggle. That does not work while the workspace sets `editor.inlineSuggest.enabled: false`, and it contradicted `docs/nastaveni_AI.md` §6. Now: set `true` in your repo's `.vscode/settings.json` (commit it); use the status bar only for a temporary disable. Shrnutí updated to match.
- §3 comparison: made it §7.9-robust. The captured outputs are now explicitly the offline fallback for a live demo, and the check cell works on whatever output the live run produces.
- §4 misleading plot (3): the title claimed "B je 1000× rychlejší", but the hidden log gap is 2.6 decades. Changed to "400×" so the "naive reading" is consistent. The truth (B is 2.5× slower) is unchanged.

### 07_cviceni (master + public)
- 2.6 polar rose: the solution plotted without `set_rlim`, so the auto `r_min ≈ −2.2` gave a distorted figure. The solution-note repeated the wrong "Matplotlib reflects" claim. Fixed the task text (centre must be r = 0, → 07b §6), the solution, the note, and added a self-check `get_rmin() == 0`.
- 3.1 prompt exercise: the check needs `atol=1e-3` on the zero-crossing times, but the grid spacing is 5e-3, so a "nearest sample" answer from an assistant would fail without explanation. The task now states the required accuracy and asks for it in the spec's *Ověření* field.
- 2.5: added the missing solution-note on bin choice (bias vs. variance).
- **Workload:** the ⭐ load was about 88 min, but only 70 min remain after the checkpoint. Demoted 2.3 (twin axes), 2.5 (histogram) and 5.1 (spirograph) to ➕. The remaining ⭐ load is about 70 min; the AI pair-work (3.1/3.2) stays core.
- AI log location: `cviceni/AI_LOG.md` → `AI_LOG.md` in the repo root (student_template), as the coordinator/docs reviewer asked.
- "vs" → "vs."; "Rungeho jevu" → "Rungeova jevu".

### 08a
- **Added the missing `### 4.1 Adaptivní kvadratura: quad a dblquad` heading.** Numbering previously jumped from §4 to §4.2. This was the coordinator's cross-scope item; no reference elsewhere currently uses `08a §4.1`, and all incoming `08a §…` references resolve.
- `ellipk` m↔k warning: "chyba o desítky procent" was overstated (the table shows 1–13 %). Reworded.
- Oracle table: the reference-library row said it detects "chybu v obou". Corrected to "nesoulad = chyba v jedné z nich; neodhalí společný omyl v zadání".
- Ověř se 1: removed a confusing parenthetical.

### 08b / 08c / 08d
- 08b: the drift comment "o něco větší" was really about 3× (output); corrected. Removed an extra blank line in a code cell.
- 08c: `(→ Týden 05)` → `(→ 05b §5)`.
- 08d §3.3: an ambiguous sentence ("Kdyby tam nebyl…") was rewritten so it clearly refers to the `sign == 0` line.

### 08_cviceni (master + public)
- 2.2: the task asks to integrate on [0, 2π] with h = 0.1…, which does not divide 2π. An 08b-style `integrate_fixed` raises `ValueError` there. The task now specifies `n = round(...)` with an adjusted step.
- **Workload:** 14 ⭐ tasks were about 110 min. Demoted three tasks that duplicate lecture cells almost verbatim to ➕: 1.2 (fixed_quad ≈ 08a §4.3), 3.2 (interpolation order ≈ 08c §2.5), 4.3 (Rosenbrock ≈ 08d §2, identical numbers).
- AI log location aligned with the template (`AI_LOG.md` in the repo root; DU4 keeps its own).
- "Rungeho jev" → "Rungeův jev" (matches 08c).

### DU4
- **Hidden test too strict:** `test_simulate_small_angle_matches_analytic` compared with the *linear* solution at `atol=1e-9`. But the nonlinear solution itself deviates from it by 8.8e-10, so a correct LSODA implementation failed (1.04e-9) and DOP853 only passed by 4 %. Changed to `atol=1e-8`, with an explanatory comment. A wrong g/L or frequency still produces errors around 1e-4.
- **Contract gap:** a fit without any `p0` passed every visible and hidden test, so the requirement "p0 odhadni z dat" was untestable. Plain `curve_fit` turns out to converge in |ω| on all tried datasets, but in 45 % of cases it returns A < 0, ω < 0 or φ outside [−π, π). Changes:
  - The contract now requires normalised output (`A > 0`, `ω > 0`, `φ ∈ [−π, π)`): added to the `fit_measurement` docstring and to zadání 4a.
  - The master now also normalises ω < 0.
  - Added the hidden test `test_fit_returns_normalised_parameters`. Its dataset breaks a naive fit; the bound is 4σ, and the master's z-scores are ≤ 1.2.
- The hidden tests for `period_numeric` (rtol 1e-6, < 1 s) were not in the spec. Added these requirements to the docstring and to zadání 2a. Radau with rtol 1e-10 needs about 2.2 s, so the time limit has to be stated.
- Zadání §4 said the generator "neprozrazuje parametry", but `generate_kyvadlo.py` contains them in `DEFAULTS`. Reworded: don't use them as `p0`, only as an after-the-fit 3σ check. Hidden tests use another dataset anyway.
- Solution-note for "Ověření": the tolerance rationale ("rtol 1e-6 = 100× solver tolerance") was inconsistent with the solver's rtol of 1e-11. Rewritten.
- Added the third oral question from the outline (RK45 on stiff problems) to the Hodnocení paragraph.
- Verified as correct:
  - Generators are deterministic: `generate_kyvadlo.py` and `generate_kmity.py` reproduce the committed CSVs byte-for-byte; public and master copies are identical.
  - Damped-pendulum relation g = L(ω² + γ²): derivation and error propagation are correct (σ_g = 0.014).
  - Numbers in the notes are correct: g = 9.787 ± 0.014, −1.7σ; naive −3.3σ; "true" g = 9.819; residual std 0.0106 vs σ = 0.01.
  - 1 % amplitude ≈ 0.398 rad; the Euler/RK4 cost estimate (8·10⁵ vs 160 f-evaluations).
  - Rubric 3 + 3 + 2 (+2 bonus) matches §3.1.
- Test suite strength: the wrong variants (cos instead of sin, default tolerances, energy with L instead of L², half-period events, loose period tolerance, ellipk(k), RK4 with the wrong stage time, fit without p0) are each caught by at least one test. Alternative correct implementations with RK45/DOP853/LSODA/BDF pass all tests.

## Ponecháno záměrně
- `cmap="jet"` / `get_cmap` / `tight_layout` / `plt.*` appear only as critique material: the 07b 🪤 box, the lightness comparison and 🕰️; the 07c captured AI code and the misleading-plot section; the 07 lab 4.1 trap. The outline explicitly asks for the 07b jet trap.
- `kmity.csv` (seed 2027 from the outline): the fitted ω lies 2.9σ from the truth, so the 3σ self-check in lab 3.3 passes with a small margin. It is deterministic, and every correct fit converges to the same minimum. Calibration across 200 seeds is fine (1 % of datasets have some parameter > 3σ). Seed kept.
- The 07c §3 scores (0/2/5 of 6) come from illustrative outputs. The conclusion is phrased with that caveat, and students reproduce it themselves in lab 3.2.
- 08a/08b use "krok h" without "[-]" on a few axes. Consistent within those notebooks; cosmetic.
- 08b `integrate_fixed` (raises) and DU4 (rounds n) differ on purpose. The hidden tests only use step sizes that divide the interval, so both are accepted.
- Ověř se blocks in 08c/08d use per-question `<details><summary>Odpověď</summary>`. Rendering is correct, with a blank line after the summary.

## Pro jiné rozsahy
- `docs/AI_LOG_sablona.md` line 8 still offers "(nebo v `cviceni/`)" as an alternative location. W7/W8 labs now point only to `AI_LOG.md` in the repo root (student_template); the docs reviewer may want to drop the alternative.
- No broken incoming references to 07a–08d found: 09a, 09b, 10a, 10d, 11b, 11c, 11_cviceni, 13c and docs were all checked. `08a §4.1` now exists if anyone wants to cite `quad` specifically. 11b cites `08a §4`, which is still valid.

## Rozhodnutí pro vyučujícího
- Lab ⭐ demotions. 07: 2.3, 2.5, 5.1 → ➕ (outline had them ⭐; the 20-minute checkpoint leaves 70 min). 08: 1.2, 3.2, 4.3 → ➕. Even so, W8 has 11 ⭐ tasks at roughly 85–90 min without AI help. Consider also demoting 2.1 or 4.2 if the labs overrun.
- DU4 now requires normalised fit parameters (A > 0, ω > 0, φ ∈ [−π, π)). If you prefer a looser contract, drop `test_fit_returns_normalised_parameters`, but then "p0 from data" is effectively untested.
