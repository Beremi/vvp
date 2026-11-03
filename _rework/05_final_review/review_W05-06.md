# Review log · W05–W06 (incl. DU3, checkpoint 1 sample + variants)

Scope: `Week_05/`, `Week_06/`, `_solutions/Week_05/`, `_solutions/Week_06/` (incl. `DU3/`), `Week_05/kontrolni_test_1_ukazka.md`, `_solutions/kontrolni_testy/test1_{A,B,C}.md`.
Env: Python 3.14.7, NumPy 2.5.4, SciPy 1.18.1. Every notebook was executed with outputs saved, and every number in the prose was checked against the printed output. Every checkpoint snippet was run (`subprocess`, last exception line captured). DU3 tests were run against the master, against one alternative correct implementation and against three wrong ones.

## Opraveno

### Correctness (numerics / NumPy semantics)
- **06b §5.1 🧮 box (cell `06b-ufunc-a-redukce-033`)**: the box claimed that the `np.gradient` error (~2e-4) came "mainly from the first-order edge points" and that `edge_order=2` would reduce it. Measured: interior error = edge error = 1.64e-4 = h²/6 (sin'' = 0 at 0 and π), and `edge_order=2` makes it *worse* here (3.3e-4). I rewrote the box: the error is the O(h²) central difference (h²|f'''|/6). The edges are first order by default, which happens not to show up for sin on [0, π]. `edge_order=2` gives second order at the edges.
- **05a §4 🪤 explanation (`…-039`)**: "float64 with relative error ~1e-16" was wrong for a product of n factors. It now reads "řádově n·10⁻¹⁶" and adds that `171!` overflows to `inf`.
- **05a §3 dtype table (`…-020`)**: "default int is int64 *on Linux*". Since NumPy 2 the default is int64 on Windows too, so the text now says that.
- **06c §3 (`…-022`)**: "u n = 12 nezbyla žádná" was overstated (error 13 %). Now "od n = 12 prakticky žádná", and the text says that the rule of thumb is an upper bound.
- **06b §4 (`…-028`)**: "np.sum o 1e-7" now says explicitly that this is a relative error.
- **05d §3 (`…-011`)**: the stride argument implied that fancy indexing copies *because* the steps are non-constant. Added that fancy indexing **always** copies, even with constant steps (`a[[0, 1]]`), which matches the table above it.
- **05d §1 (`…-002`)**: "`x.base` is None u kopie" was generalised to "u pole, které data vlastní".
- Verified correct and left unchanged: `np.float32(0.1) == 0.1` → `True` under NEP 50 (weak Python float; explained correctly, and the outline's "(False)" was rightly corrected by the implementer); the NEP 50 rules and the 🕰️ NumPy 1.x examples (`float32(3)+3.0`→f64, `f32 array + float64(1)`→f32, `int8 + 300`→int16); `int8 array + 300` → `OverflowError`; read-only `np.diag` / `broadcast_to` views; the `solve` batch semantics change (b.ndim==1); `eigh` reading only the lower triangle; `svd` → `Vh`; Hilbert conditioning; κ(VᵀV)=κ(V)²; the isclose formula and asymmetry; `in1d`/`trapz`/`string_` all absent in 2.5.4.

### DU3
- **Hidden tests**: the bonus tests (`julia`, `prime_mask`, `ulam_spiral`, `diagonal_prime_count`) raised `NotImplementedError` for students who skipped the bonus, which would have shown up as *failures* in the 4 b test part. Added the same `_bonus` skip helper the visible tests use. Checked: master 33 passed; a skeleton with the bonus unimplemented gives 25 passed, 8 skipped.
- **zadani header + "Instrukce k odevzdávání"** were aligned with DU1/DU2: header line `Týden 06 · domácí úkol · 8 b + 2 b bonus · …`, the standard bullets (docs/odevzdavani.md, Termín viz LMS, hidden tests, oral defence, bonus cap) and a rubric table (4 + 1 + 1 + 2 + 2 bonus, matching §3.1 and the outline). Also "mějte" → "měj" (2nd person singular).
- **Added "Příprava na obhajobu"** with 5 oral-defence questions (ring-2 slices, the zero border, why the mask prevents overflow, `origin`/`extent`, a live modification). This section was missing; DU1 and DU2 both have one.
- "Použití AI" cell: same wording as DU1/DU2.
- Part 2 text: the growth formula was garbled ("`|z|` roste jako `|z|^(2^i)`, po pár desítkách iterací přeteče"). Corrected to R^(2^i) with overflow after about 10 iterations (checked).
- Teacher notes: speed-up "30–100×" → "20–120×" (measured 20×/83×/120×); "lichá čtverce" → "čtverce lichých čísel (2k+1)²".
- Test strength checked with alternative implementations. A correct variant (squared modulus, `nonzero` indexing, `+= alive` counting) passes all 33. Off-by-one counting fails 5 tests (visible test included). No mask and no errstate fails the no-warnings tests. No mask with `np.errstate(all="ignore")` passes; this is accepted, see "Ponecháno".

### Checkpoint 1
- All 4 answer keys (sample, A, B, C) were run and **all printed outputs and exception types match**. This includes the float items: A6 `s=0.9999999999999999`, (b) only; B6 `1e16+1==1e16`, (a)(c)(d); C6 (b)(c)(d); sample (b) only. The post-exception state claims also match (`pair`, `config[2]` with `+=`, sample `t`).
- **Equivalence fix, C5**: the old item used the already-fixed `None` pattern, which made it easier than A5/B5 (mutable-default trap with output + fix/why). I replaced it with an equivalent trap (`def record(value, seen={})`, `print(r1 is r2, r1, r3)` → `True {'a': 1, 'b': 1} {'a': 1}`) plus "write the fixed header", and updated the key (verified by running).
- Prerequisites checked against W2–W4: every concept is taught (aliasing / `__iadd__` in 02a; 2**53, isclose/abs_tol and `sum([0.1]*10)` in 02b; `for…else`/`break` in 02c; iterators/`next`/`map`/`zip`/exhaustion in 03a; `try/except/else/finally` in 03b; LEGB/`UnboundLocalError`/`nonlocal`/late binding in 04a). The one exception is noted under "Pro jiné rozsahy".

### Labs (masters edited, public regenerated)
- **⭐ load**: W05 has only 70 min after the checkpoint and 12 ⭐ tasks (≈ 72 min estimated), so I demoted **2.2 Strukturované pole → ➕**. W06 had 14 ⭐ tasks (≈ 84 min), so I demoted **2.2 Histogram kostek → ➕** (`add.at` is still core via 2.3).
- 06 lab 1.3: the confusing task sentence ("…po explicitním sjednocení tvaru volajícím") was rewritten as two clear steps.
- 06 lab 1.2 teacher note: the error estimate for the `@` distance formula was made precise (ε|p|²/D, up to √ε·|p| for close points).

### Progression / cross-references / conventions
- Forward references written as "(→ …)" in lectures were rephrased as "uvidíme v …" (§7.8). 05a ×2, 05b ×5, 05c ×4, 05d ×1, 06a ×3, 06b ×3. 05b "(→ 03b, Týden 07)" → "(→ 03b §7; … uvidíme v Týdnu 07)".
- Every backward reference was opened and checked: 02a, 02b, 03a, 03b §7, 04b, 05a §2/§5/§6, 05b §4, 05c, 05d, 06a §3.1/§3.5 all point to the right content.
- 06a: "Starý kód kurzu…" (students never saw the old course) → "V čistém Pythonu bys … (→ 03a)". The inline "🔮 **Odhadni tvary**" was turned into the exact §7.3 🔮 box.
- Glossary: "Ufunkce" → "Univerzální funkce (ufunc)" (05d); first use of broadcasting in 05b now has "(rozšiřování tvarů)"; "Fortranském" → "fortranském"; "Pythonovské" → "pythonovské"; "Množina (ani slovník)" → "(stejně jako slovník)".
- "vs" → "vs." in all markdown cells of the scope (17 occurrences); code is untouched.
- 06b comment shortened so the line stays ≤ 100 characters (ruff format).

## Ponecháno záměrně
- **DU3 mask constraint is not enforced by tests**: a mask-less implementation that silences warnings with `np.errstate` produces correct counts and passes. Behaviour tests cannot see the mask; the requirement is graded by the teacher (rubric "dodržení omezení" and the oral question "proč maska"). Tolerances and thresholds were left as they are: `spiral(2001) < 0.25 s` (master 11 ms, loop > 1 s) and `mandelbrot` n=1000 < 5 s (master 0.28 s).
- `np.float32(0.1) == 0.1` is `True`, so the outline's "(False)" was wrong. The notebook's explanation and the follow-up `== np.float64(0.1)` → `False` are correct.
- Timing claims ("50–200×", "2–3×", "20–100×") match this machine's measurements within the stated ranges. These cells print timings live.
- Lab cells slightly over 25 lines (05 master 4.1 dict 32 lines, 06 master 1.2 35 lines incl. solution, 06 4 setup 27 lines). The public versions are shorter, and splitting them would break the task structure.
- Checkpoint item difficulty differs a little in places, which I consider acceptable: B8 (`zip(evens, evens)`) and C8 (`2 in map(...)` consumes the iterator) are a bit trickier than A8. C4 tests closure lookup instead of `UnboundLocalError`; it is still item 4 "scope" and taught in 04a §4.1. A3 is almost the same trap as public sample item 3; that is intended, since the sample prepares students.
- `06c` imports `scipy.linalg` and `06a` uses `cdist`. This is per the outline and is not a new dependency.

## Pro jiné rozsahy
- **W09 / DU5** (`Week_09/DU5/zadani.ipynb` and master): the reference "(→ 05_cviceni, úloha 7 🏆 „Síťová matice“)" uses a title that does not exist. The W05 lab §7 is called „Indexy sousedů na mřížce“ (`grid_edges(n)`).
- **W02 / 02a**: checkpoint 1 (sample item 3, A3, B3) relies on the `t[0] += [x]` trap: `TypeError`, yet the list inside is changed. 02a teaches `list.__iadd__`, but I found no explicit demo of the tuple-containing-list `+=` case. Students see it in the public sample, but consider adding a 🔮 to 02a §2 or §6.
- **tools/strip_solutions.py**: generated stubs `def f(...):\n    ...  # TODO: doplň` are not `ruff format`-stable (ruff collapses them to `def f(...): ...  # TODO`). `ruff format --check Week_*` in CI (§5.7) will therefore flag public labs: `Week_06/06_cviceni.ipynb` here, and 11 files across W03/W04/W07. Either emit stubs ruff accepts or exclude public labs from the format check.

## Rozhodnutí pro vyučujícího
1. ⭐→➕ demotions (05: 2.2 structured array; 06: 2.2 dice histogram). Revert if you prefer the outline's full ⭐ set and accept ~75–85 min of core work.
2. The checkpoint C5 replacement (mutable-default trap with a dict). The old C5 (None pattern) could instead be kept as a retake item.
3. B8/C8 iterator items are slightly harder than A8. Decide whether to use B/C as retakes or to equalise them.
4. DU3: whether to add a hidden check that `escape_counts` really uses an active mask (e.g. via a timing test with a large k on an all-escaping grid). I recommend keeping it as a manual rubric item.

## Verification (final)
- `OPENBLAS_NUM_THREADS=2 .venv/bin/python tools/run_notebooks.py Week_05 Week_06 _solutions/Week_05 _solutions/Week_06 --check-clean` → 13/13 OK (~22 s total; longest is the DU3 master at 7.4 s).
- `strip_solutions.py … --check` → OK for W05 (1 file) and W06 (5 files).
- `.venv/bin/pytest -q _solutions/Week_06/DU3` → 33 passed. The public `Week_06/DU3` tests collect (20).
- `.venv/bin/ruff check` on all four dirs → all checks passed. `ruff format --check` → only the strip-tool stubs in `Week_06/06_cviceni.ipynb` fail (see above).
