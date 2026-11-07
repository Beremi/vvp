# Block 05 – NumPy I: pole v paměti, indexování, view/copy (+ Kontrolní test 1)

**WP:** WP3. **Files:** `Week_05/05_numpy_pole.ipynb` (main; master), `Week_05/05_ukoly.ipynb` (tasks; master), `Week_05/05x_doplnek_dtype.ipynb` (supplement), `Week_05/kontrolni_test_1_ukazka.md` (keep; header `🚫`, 15 min, 8 items). **Homework:** DU1 due Sunday; DU2 in progress. **Credits:** ≈ 3.

## Learning goals
- Describe an `ndarray` as buffer + shape + strides + dtype; compute `nbytes` before allocating; explain why `a.T` is free.
- Predict dtype results under NEP 50, integer overflow, `float32` precision; explain `isclose`/`allclose` semantics (`|a−b| ≤ atol + rtol·|b|`).
- Create arrays (`arange` vs `linspace`, `zeros/ones/full`, `eye`, `reshape`, `newaxis`, `meshgrid(indexing=)`, `default_rng(42)`).
- Index and slice, use fancy indexing and boolean masks (`& | ~`, precedence), `np.where`, assignment through masks, the chained-indexing pitfall.
- Predict view vs copy (`base`, `shares_memory`), in-place vs rebinding, side effects through function arguments.

## Time plan (checkpoint block)
| min | segment |
|---|---|
| 0–5 | Úvod. |
| 5–20 | **Kontrolní test 1** (paper, 🚫, 15 min, 8 items; B02–B04). |
| 20–45 | §1 Anatomie pole a dtype (+ ✏️ 1). |
| 45–60 | §2 Vytváření polí a náhodná čísla. |
| 60–70 | Přestávka. |
| 70–90 | §3 Indexování a masky (+ ✏️ 2, 💬 demo). |
| 90–110 | §4 Pohled, nebo kopie? (+ ✏️ 3 the signature table). Shrnutí. |
| 110–170 | Samostatné úlohy (DU defences: 3 students × 5 min start today). |
| 170–180 | Závěr (task 4 results on the projector; DU1 due Sunday). |

## Main notebook `05_numpy_pole.ipynb` (≈ 80 min walkable; runtime < 5 s; ≈ 55 cells; ≤ 6 🔮)

First cell: `import math; import numpy as np; rng = np.random.default_rng(42)`.

### 1. Anatomie pole a datové typy (≈ 25 min) — reuse 05a §1–§6 condensed
1. Why NumPy: the `%timeit` loop vs `np.sum(x**2)` cell (keep, with the pairwise-summation remark).
2. Anatomy: `a = np.arange(12, dtype=np.float64).reshape(3, 4)`; attributes; the buffer picture; `a.T.strides` (view). 🔮 strides and shape of `a[::2, ::3]`. 🧮 **Numerika.** estimate memory before allocating (`8 n²`; 10⁴ → 800 MB; Codespace 8 GB; temporaries).
3. dtype table; `np.finfo(np.float32)`/`float64`, `np.iinfo`; 🔮 `np.float32(16777216) + 1`.
4. Integer overflow: `np.int8(127) + 1` warns; `np.arange(1, 25).prod()` silently wrong (compare `math.factorial(24)`). 🪤 **AI past.** `np.arange(1, n+1).prod()` as factorial for n ≥ 21; the test that catches it.
5. NEP 50 in one code cell printing 4 results (`np.float32(3) + 3.0` → float32; `np.array([1, 2]) + 1.5` → float64; `np.float32 array + np.float64(1)` → float64; `np.int8 array + 300` → `OverflowError` as ⚠️ **Záměrná chyba.**). ⚠️ **Verze.** NumPy 1.x promoted by value; models trained on old code get this wrong.
6. `nan`/`inf`, `np.nansum`, `np.errstate`; `np.isclose` formula and the `atol` default trap (🧮 `np.isclose(1e-10, 2e-10)` → True); `np.testing.assert_allclose` (rtol 1e-7, atol 0) = the course's check tool.
- **✏️ Společně: odhadni dtype a tvar (6 min)** – prediction dict of 8 expressions (v1 lab 1.1 list); check cell.

### 2. Vytváření polí a náhodná čísla (≈ 12 min) — reuse 05b condensed to 6 cells
`np.array` from nested lists (ragged → ⚠️ **Záměrná chyba.** `ValueError`); `arange` (⚠️ float step) vs `linspace(endpoint=)`; `zeros/ones/full/eye/diag`; shape: `reshape(-1)`, `ravel` vs `flatten`, `newaxis` (`v[:, None]`), `concatenate/stack`; `meshgrid(indexing="xy")` → `X.shape == (len(y), len(x))` vs `"ij"` (⚠️ **Pozor.** the most common source of transposed plots → B07); `rng = default_rng(42)`: `random`, `normal`, `integers(endpoint=)`, `choice`; ⚠️ **Verze.** legacy `np.random.seed/rand` is global state – AI code uses it constantly; `ruff` flags it (NPY002). 🔮 `np.meshgrid(np.arange(3), np.arange(4))[0].shape`.

### 3. Indexování, řezy a masky (≈ 20 min) — reuse 05c condensed
1. Basic indexing, dropping a dimension (`a[1]` vs `a[1:2]`), negative, steps, `...`; ⚠️ **Pozor.** a slice is a **view** (`b = a[1:3]; b[0] = 99` changes `a`) – unlike lists (B02).
2. Fancy indexing: `a[[0, 2]]` (copy), pairs `m[[0,1,2],[1,2,0]]`, `np.ix_`; ⚠️ **Záměrná chyba.** non-broadcastable index arrays.
3. Masks: `a > 2`, `(a > 2) & (a < 5)`, ⚠️ **Záměrná chyba.** `a > 2 & a < 5` (precedence), `~`, `mask.sum()`, assignment `a[a < 0] = 0`, `np.where(cond, x, y)` (both branches evaluated → warnings), `np.argmax` + `unravel_index`.
4. 🪤 **AI past.** chained indexing `data[data < 0][:] = 0` does nothing; the test that catches it; `a[idx] += 1` works.
- **💬 Ukázka: ptej se na pravidla, ověř kódem** – Chat → `tutor` (or Ask), Auto. Prompt: „Jaký `dtype` vyjde v NumPy 2 pro `np.float32(1) + 1.0`, `np.array([1], np.int8) + 300` a `np.array([1.0], np.float32) + np.float64(1)` a proč?“ Expected: lightweight models often answer with NumPy-1 value-based rules. Check cell runs all three (truth: `float32`, `OverflowError`, `float64` – verified in v1 lab 05 §6). Fallback: captured answer. Lesson: version-sensitive facts are verified by running code. ≈ 1 credit.
- **✏️ Společně: masky (7 min)** – stub: seeded ints in [−10, 10]: replace negatives in place; count values in [2, 5] with `&`; indices of the 3 largest (`argsort`); piecewise `f(x) = x² (x<0) else sqrt(x)` with `np.where` **without** warnings (`np.sqrt(np.abs(x))` or `np.errstate`); check with `assert_array_equal` and a `warnings.catch_warnings(record=True)` assert.

### 4. Pohled, nebo kopie? (≈ 18 min) — reuse 05d
1. `b.base is a`, `flags.OWNDATA`, `np.shares_memory`.
2. Why: a view = same buffer + new shape/strides/offset; `reshape` is a view only if reachable by constant strides (`a.T.reshape(-1)` copies); `np.ascontiguousarray`.
3. `np.diag(a)` is a read-only view (⚠️ **Záměrná chyba.** `d[0] = 1`); write the diagonal with `np.fill_diagonal` or `a.flat[::n+1]`.
4. In-place vs rebinding mirror of B02: `b = a; a += 1` changes `b`; `a = a + 1` rebinds; `out=`; ⚠️ **Záměrná chyba.** `a_int += 0.5` (`same_kind` casting).
5. 🪤 **AI past.** `def normalize(x): x -= x.mean(); return x` destroys the caller's data; the test `x_orig = x.copy(); f(x); assert_array_equal(x, x_orig)`; fix or document "in place". Copies cost (`%timeit a.copy()` for 10⁸ B) in one line.
- **✏️ Společně: tabulka view/copy (10 min, the signature exercise)** – prediction dict for 12 expressions (`a[1:]`, `a[::2]`, `a.T`, `a.reshape(-1)`, `a.T.reshape(-1)`, `a.ravel()`, `a.flatten()`, `a[[0, 1]]`, `a[a > 0]`, `np.diag(a)`, `a + 0`, `np.broadcast_to(v, (3, 3))`) with values `"view"`/`"copy"`; check computes the truth with `shares_memory` and reports mismatches; explanation per row in `<details>`.

### Shrnutí
8 bullets. Last line: `Doplněk (nepovinné): 05x_doplnek_dtype.ipynb – strukturované dtype, datum a čas, 'S' vs 'U', astype vs view.`

## Task notebook `05_ukoly.ipynb` (core ≈ 45 min – checkpoint block)

| # | Mode | Task | Statement | Diff. | min | Self-check | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 🚫 | Kolik paměti | `nbytes` by formula for 20000×20000 float64/float32/complex128; which fits 8 GB; verify on 2000×2000. | easy | 5 | asserts on formula values | v1 1.2 |
| 2 | 🚫 | Konstrukce | (a) 5×5 ones with zero interior; (b) checkerboard via slicing **and** `tile` + why `Z[1::2, ::2] = 1` works; (c) 1..4 on the sub-diagonal (`diagflat(k=-1)`); (d) 10 values in (0,1) excluding ends; (e) 3×3 0..8 and its float32 copy. | easy | 10 | `assert_array_equal` vs hard-coded | v1 2.1 |
| 3 | 🚫 | Indexování | On `np.arange(30).reshape(5, 6)`: 3rd row; last column; every second column; sub-matrix rows {0,2,4} × cols {1,3} (`ix_`); reversed rows. | easy | 6 | `assert_array_equal` | v1 3.1 |
| 4 | 🚫 | Transpozice a diagonála | `b = a.T`: `b.base is a`? strides? does `b.reshape(-1)` share memory? Predict, verify, explain. Then `d = np.diag(a); d[0] = 100` → predict the error; write the diagonal two valid ways. | easy | 8 | prediction check + asserts | v1 4.2–4.3 |
| 5 | 🧑‍🏫 | Normalizace na místě | Provided assistant function destroys its input; **you** write the test that exposes it, then fix. You may ask the tutor why `x -= …` differs from `x = x - …`. | easy | 7 | test passes on the fixed version; `Použití AI:` | v1 4.4 |
| 6 | 🚫 | Float sémantika (predict-explain) | `np.nan == np.nan`; `0.3 == 3 * 0.1`; `np.array(0) / 0`; `np.array(0) // 0`; `np.array([np.nan]).astype(int)`; `np.inf - np.inf`; one-line explanation each. | medium | 8 | prediction check | v1 5.1 |
| **Navíc** | | | | | | | |
| 7 | 🚫 | Reprodukovatelná náhoda | Two `default_rng(42)` streams agree; predict whether `rng.random()` after that repeats. | trivial | home | assert | v1 2.3 |
| 8 | 🚫 | `argmax` 2-D | `unravel_index` on a random 6×7. | easy | home | assert | v1 3.3 |
| 9 | 🚫 | `+=` a dtype | `a = np.arange(3); a += 0.5` → error; `a = a + 0.5` → float. | trivial | home | try/except | v1 4.5 |
| 10 | 🚫 | Strukturované pole | dtype `[("name","U10"),("mass","f8"),("charge","i1")]`, sort by mass (`05x`). | easy | home | asserts | v1 2.2 |
| **Výzva** | | | | | | | |
| 11 | 🚫 | Sítová matice | Index matrix `np.arange(n*n).reshape(n, n)`; left/right neighbour index arrays for interior horizontal edges by slicing (prep for DU5). | medium | home | `assert_array_equal` for n=3 | v1 7 |

"Co dál": DU1 due Sunday; DU2 in progress; next block broadcasting + linear algebra releases DU3; CP2 in B07 covers B05–B06.

## Homework
None released. Checkpoint 1: sample `kontrolni_test_1_ukazka.md` (reuse, already contains the cancellation item from the audit); banks `_solutions/kontrolni_testy/test1_{A,B,C}.md` unchanged (8 items; time 15 min – the items are short).

## Doplněk `05x_doplnek_dtype.ipynb` (WP3; no master)
05a §7–§8: structured dtypes (`'U3'` truncation), `.view(np.int64)` bit reinterpretation vs `astype`, `'S'` vs `'U'` (⚠️ **Verze.** `np.string_` removed), `datetime64/timedelta64`; 05c §7: `np.isin`, `np.unique(return_counts=True)`, `np.searchsorted` (⚠️ **Verze.** `np.in1d` removed).

## v1 → v2 mapping and deletions
05a §1–6 → §1; §7–8 → `05x`; 05b → §2; 05c §1–6 → §3; §7 → `05x`; 05d → §4. Lab: 0 → checkpoint; 1.1 → ✏️ 1; 1.2 → 1; 2.1 → 2; 2.2 → 10; 2.3 → 7; 3.1 → 3; 3.2 → ✏️ 2; 3.3 → 8; 4.1 → ✏️ 3; 4.2–4.3 → 4; 4.4 → 5; 4.5 → 9; 5.1 → 6; 6.1 → 💬 demo; 7 → 11. Delete `05a…05d`, `05_cviceni` (+ master).

## Copilot credit estimate
Teacher: 1 turn ≈ 1–3. Students: task 5 ≈ 1, explanations ≈ 2 → ≈ 3.

## Stav po implementaci (review v2, listopad 2026)

- 💬 demo (NEP 50) moved to the **end of §1**. Implemented time plan: KT1 5–20, §1 (+ 💬) 20–53, §2 53–60, break 60–70, §3 70–88, §4 + Shrnutí 88–110.
- Task core 44 min.
