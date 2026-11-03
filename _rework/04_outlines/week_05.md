# Week 05 — NumPy I: pole v paměti, dtype, indexování, view vs copy (+ Checkpoint 1)

**Work package:** WP3. **AI mode:** 🚫 for all predict items, 🧑‍🏫 otherwise (API lookup with docs links allowed; no code generation for tasks).
**Prerequisites:** W2 (floats, references, slicing of lists), W3 (comprehensions), W4 (dunders – for understanding `ndarray` methods). **Lecture:** 05a (30 min), 05b (20 min), 05c (20 min), 05d (20 min). **Lab:** `05_cviceni.ipynb` (first 20 min = Checkpoint 1). **Homework:** DU1 due Sunday; DU2 in progress.

## Learning goals
- Describe an `ndarray` as buffer + shape + strides + dtype; compute `nbytes`; explain C/F order, transposition as a view, contiguity.
- Predict dtype results under NumPy 2 promotion (NEP 50), integer overflow/wraparound, float32 precision, `np.finfo`/`np.iinfo`; explain `isclose`/`allclose` semantics (`|a−b| ≤ atol + rtol·|b|`).
- Create arrays (`array`, `arange` vs `linspace`, `zeros/ones/full/*_like`, `eye`, `diag`, `meshgrid(indexing=)`, `mgrid/ogrid`, `reshape/ravel/flatten`, `newaxis`, `concatenate/stack/split`, `tile/repeat/pad`) and random numbers with `default_rng(42)`.
- Index and slice (basic, negative, step, `...`), fancy indexing (incl. `np.ix_`), boolean masks with `& | ~` and the precedence pitfall, `np.where`, `nonzero`, `argmax`, assignment through masks, the chained-indexing pitfall.
- Predict whether an operation returns a view or a copy (`base`, `flags`, `shares_memory`); explain in-place vs rebinding, function side effects on arrays, `out=`.

## Reuse / fix notes
- `05a`: keep attributes list (with interpretation), `astype` vs `view` bit reinterpretation, structured dtype with truncation (shortened). **Fix:** no `np.ndarray(shape=…)` uninitialised demos (use `np.zeros`), no `help(np.ndarray)`/`dir`/`print(A.data)`; **add** finfo/iinfo, overflow, NEP 50, scalar repr `np.float64(3.5)`, nan/inf, isclose semantics, `'U'` vs `'S'`.
- `05b`: keep meshgrid/mgrid/ogrid (`3j` trick), `newaxis`, set/dict pitfall (explained). **Fix:** `default_rng`; show `eye`, `pad`, `diagflat(k=-1)`, `linspace(endpoint=False)` (the old lab needed them); `arange` float-step warning; `reshape/ravel/flatten` taught here **once** (05d only revisits `base`); drop the matplotlib teaser; add `*_like`, `stack`, `split`, `fromfunction`; explain `meshgrid(indexing='xy' vs 'ij')` (root of the old 07f `Z.T` bug and DU3 orientation).
- `06a` → `05c`: keep intentional-error cells (tagged), paired fancy indexing; **fix** "slicing same as lists" (views!), "index arrays must have the same length" (→ broadcastable); add `& | ~`, precedence, `where`, `nonzero`, `ix_`, `...`, mask assignment, chained-indexing pitfall.
- `06b` → `05d`: keep and expand the `shares_memory` table; **fix** `np.diag` read-only view (explain `flags.writeable`), "typically a copy" → always a copy for fancy/mask; connect to strides; add in-place `+=` vs rebinding, side effects through function arguments, `reshape` of non-contiguous copies.
- `05_ukoly`/`06_ukoly`: keep border/checkerboard/sub-diagonal/excluded-ends/structured array (**fix** `np.string_` → `'U10'`), view/copy prediction (1.2.x incl. diag), float semantics quiz (1.4.4–1.4.5) as predict-explain; drop pure numpy-100 trivia.

---

## `05a_ndarray_a_dtype.ipynb` — „ndarray: pole v paměti a datové typy“ (~40 cells; runtime < 5 s)

1. **Proč NumPy** — timing: sum of squares of 10⁶ numbers with a Python loop vs `np.sum(x**2)` (`%timeit`; ~100×); one sentence on the cost model (details W12).
2. **Anatomie pole** — `a = np.arange(12, dtype=np.float64).reshape(3, 4)`; `ndim, shape, size, dtype, itemsize, nbytes, strides`; ASCII picture of the flat buffer; `strides == (32, 8)` explained; `a.T.strides` (view, no copy); `np.asfortranarray`, `flags['C_CONTIGUOUS']`; 🧮 estimate memory **before** allocating: `n*n*8` for a float64 n×n (10⁴ → 800 MB) — habit box.
3. **dtype** — table (`int8…int64`, `uint8…`, `float16/32/64`, `complex64/128`, `bool`, `np.longdouble` = platform); `np.zeros(3, dtype=np.int8)`; `np.finfo(np.float32)` (eps 1.19e-7, max 3.4e38, 7 digits), `np.finfo(np.float64)`, `np.iinfo(np.int32)`; 🔮 `np.float32(0.1) == 0.1` (False); `np.float32(16777216) + 1` (stays).
4. **Přetečení celých čísel** — `np.int8(127) + 1` → `-128` with `RuntimeWarning` (verified in the course env); `np.uint8(200) + np.uint8(100)` → 44; `np.arange(5, dtype=np.int32).prod()` fine but `np.arange(1, 25).prod()` overflows int64 (= wrong value, **no** warning for array ops — show with `math.factorial(24)`); Python `int` never overflows. 🪤 AI past: `np.arange(1, n+1).prod()` as a factorial for n ≥ 21 → silently wrong; test catches via `math.factorial`.
5. **Pravidla povýšení typů (NEP 50, NumPy 2)** — `np.float32(3) + 3.0` → float32 (Python scalars are "weak"); `np.array([1, 2]) + 1.5` → float64; `np.int8 array + 300` → OverflowError? (implementer: check — in NumPy 2 adding a Python int out of range to an int8 array raises `OverflowError`; show as 💥); `np.float32 array + np.float64 scalar` → float64 (NumPy scalars are strong); `np.result_type`; 🕰️ box: NumPy 1.x promoted by value; AI models trained on old code get this wrong. NumPy 2 scalar repr `np.float64(3.5)` and `.item()`.
6. **nan, inf a porovnávání** — `np.array([1, np.nan]).sum()` → nan; `np.nansum`; `np.isnan`; `np.inf` arithmetic; `1/np.array(0.0)` → inf + `RuntimeWarning` (NumPy warns, Python raises); `np.errstate(divide="raise")`; `np.isclose(a, b, rtol=1e-5, atol=1e-8)` **formula** `|a−b| ≤ atol + rtol·|b|` (asymmetric; `atol` default 1e-8 is wrong for tiny quantities — 🧮 box with `np.isclose(1e-10, 2e-10)` → True!); `np.allclose`; `np.testing.assert_allclose` (prints the mismatch; default `rtol=1e-7, atol=0` — the tool we use in checks).
7. **Strukturované dtype a reinterpretace** — `np.dtype([("id", "i4"), ("name", "U10"), ("value", "f8")])`, record access, truncation of `'U3'` (keep, short); `np.float64` array `.view(np.int64)` bit reinterpretation vs `.astype` (keep); `np.bytes_`/`'S'` vs `'U'` one line (🕰️ `np.string_` removed in NumPy 2).
8. **Datum a čas** — `np.datetime64`, `timedelta64` (1 cell).
9. Shrnutí / Ověř se (asserts: student fills predicted dtypes for 5 expressions).

## `05b_vytvareni_poli.ipynb` — „Vytváření polí a náhodná čísla“ (~34 cells)

1. `np.array` from lists (nested → 2-D; ragged → `ValueError` 💥; from set/dict → 0-d object array, explain), `dtype=` argument, `np.asarray` (no copy if already array).
2. `arange` (int steps; ⚠️ float step: length/endpoint unreliable → `linspace`), `linspace(start, stop, num, endpoint=False, retstep=True)`, `logspace`, `geomspace`.
3. `zeros/ones/full/empty` (+ ⚠️ `empty` garbage), `*_like`, `eye/identity`, `diag` (vector→matrix and matrix→vector), `diagflat(v, k=-1)`, `tri/triu/tril(k=)`, `np.fromfunction(lambda i, j: i + j, (3, 3))`.
4. **Tvar** — `reshape` (`-1`), `ravel` (view when possible) vs `flatten` (copy), `newaxis`/`None` (`v[:, None]`, `v[None, :]`), `squeeze`, `expand_dims`, `np.concatenate(axis=)`, `vstack/hstack/stack`, `split`, `repeat` vs `tile` (🔮 item), `np.pad`.
5. **Mřížky** — `np.meshgrid(x, y)` default `indexing='xy'` → `X.shape == (len(y), len(x))`! vs `indexing='ij'`; picture; `mgrid[0:1:5j, 0:2:3j]` (complex step = count), `ogrid` (open, broadcasting-ready — W6); ⚠️ box: "the most common source of transposed plots" (→ 07b). 🔮: shape of `meshgrid(np.arange(3), np.arange(4))[0]`.
6. **Náhodná čísla** — `rng = np.random.default_rng(42)`; `rng.random(size)`, `rng.normal(mu, sigma, size)`, `rng.integers(low, high, size, endpoint=False)`, `rng.choice`, `rng.permutation/shuffle`, `rng.uniform`; reproducibility = same seed same stream; independent streams via `rng.spawn`; 🕰️/🪤 box: legacy `np.random.seed(0); np.random.rand(3)` still works but is frozen/legacy and global-state — AI code uses it constantly; also `np.random.randint` excludes the upper bound while `rng.integers(..., endpoint=True)` can include it.
7. Shrnutí / Ověř se.

## `05c_indexovani_a_masky.ipynb` — „Indexování, řezy a masky“ (~36 cells; 2 `raises-exception`)

1. 1-D/2-D indexing, `a[i, j]` vs `a[i][j]` (same here; cost differs), dropping a dimension `a[1]` vs `a[1:2]` (🔮 shapes), negative indices, steps, `a[::-1]`, `a[::2, 1::2]`, `...` (`a[..., 0]`).
2. ⚠️ **Řez je pohled** (unlike lists): `b = a[1:3]; b[0] = 99` changes `a` (→ 05d).
3. Assignment into slices: scalar, array of the same shape, broadcast preview `a[:, 0] = 0`.
4. **Pokročilé (fancy) indexování** — `a[[0, 2]]`, repeats, negative, out-of-range (💥), result is a **copy**; 2-D pairs `m[[0, 1, 2], [1, 2, 0]]` → vector; index arrays must be **broadcastable** (💥 cell with the real error message "could not be broadcast together"); submatrix with `np.ix_([0, 2], [1, 3])`; `np.take`, `np.put` one line; `argsort`-based reordering preview.
5. **Masky** — `a > 2` → bool array; `a[a > 2]` (copy); combining `(a > 2) & (a < 5)` — ⚠️ precedence: `a > 2 & a < 5` → `TypeError`/wrong (💥), `~mask`, `mask.sum()` counts, `np.any/all`; mask along one axis `m[rows_mask, :]`; **assignment through masks** `a[a < 0] = 0` (modifies in place), `np.clip` alternative; `np.where(cond, x, y)` and `np.where(cond)` → indices; `np.nonzero`, `np.argmax/argmin` (+ 2-D with `np.unravel_index`), `np.flatnonzero`, `np.count_nonzero`.
6. 🪤 **Zřetězené indexování** — `a[idx][0] = 5` has no effect when `idx` is a list (copy); `a[idx] += 1` works via `__setitem__`; AI past: a "fix negative values" line `data[data < 0][:] = 0` that does nothing; the test that catches it.
7. `np.isin`, `np.unique(return_counts=True)`, `np.searchsorted` (sorted lookups) — 1 cell each (🕰️ `np.in1d` removed).
8. Shrnutí / Ověř se.

## `05d_view_a_copy.ipynb` — „View, copy a paměť“ (~30 cells)

1. Recap: slice = view; `b.base is a`; `flags.OWNDATA`; `np.shares_memory(a, b)`.
2. **Tabulka: co je view a co kopie** — one code cell printing a table for: `a[1:]`, `a[::2]`, `a.T`, `a.reshape(-1)` (contiguous → view), `a.T.reshape(-1)` (→ copy!), `a.ravel()`, `a.flatten()`, `a[[0, 1]]`, `a[a > 0]`, `np.diag(a)` (view, **read-only**), `np.triu(a)` (copy), `a.astype(a.dtype)` (copy), `a + 0` (copy), `a.view()`, `np.broadcast_to(v, (3, 3))` (view with stride 0, read-only). Students **predict first** (🔮 with a prediction dict) — the signature exercise of the week.
3. **Proč**: strides explain everything — view = same buffer + new shape/strides/offset; `reshape` can only be a view if the elements are reachable with constant strides; `np.ascontiguousarray` forces a copy; `a.T.flags`.
4. `np.diag(a)` is a read-only view: `d[0] = 1` → `ValueError` (💥); `d.flags.writeable`; `np.diagonal(a).copy()` or `a.flat[::n+1]` to write the diagonal (W6 uses `np.fill_diagonal`).
5. **Změna na místě vs přiřazení** — mirror of W2: `b = a; a += 1` changes `b`; `a = a + 1` rebinds; `np.add(a, 1, out=a)`; dtype preserved in place (`a_int += 0.5` → `UFuncTypeError` 💥: casting rule `same_kind`).
6. **Funkce a vedlejší účinky** — `def normalize(x): x -= x.mean(); return x` destroys the caller's data (🪤 AI past, full box with the test that catches it: `x_orig.copy()` comparison); fix: `x = x - x.mean()` or document "in place". When in-place is desired (big arrays): say so in the docstring.
7. **Kopie jsou drahé** — `%timeit` `a.copy()` for 10⁸ bytes; views are free; `np.may_share_memory` vs `shares_memory`.
8. Shrnutí / Ověř se.

---

## `05_cviceni.ipynb` — „Cvičení 5: NumPy I“

**§0 Kontrolní test 1** (markdown cell): 20 min, paper, 🚫; format and sample in `Week_05/kontrolni_test_1_ukazka.md`.

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Odhadni dtype a tvar (8) | `np.array([1, 2, 3]) / 2`; `np.arange(3, dtype=np.int32) + np.int64(1)`; `np.float32(1) + 1.0`; `np.array([1, 2]) + 1.5`; `np.uint8(250) + np.uint8(10)`; `np.arange(6).reshape(2, 3)[1].shape`; `np.ones((2, 3))[:, 0:1].shape`; `np.meshgrid(np.arange(3), np.arange(4))[0].shape`. | easy | 🚫 | prediction-dict check |
| 1.2 ⭐ Kolik paměti | Compute (by formula, no allocation) `nbytes` of a 20000×20000 float64, float32, complex128; decide which fits into 8 GB; then verify on a 2000×2000 by allocating. | easy | 🚫 | assert on the formula values |
| 2.1 ⭐ Konstrukce | (a) 5×5 ones with zero interior; (b) checkerboard via slicing **and** via `tile`, explain in markdown why `Z[1::2, ::2] = 1` works; (c) 5×5 with 1..4 on the sub-diagonal (`diagflat(k=-1)`); (d) 10 values in (0,1) excluding both ends (`linspace(0, 1, 12)[1:-1]`); (e) 3×3 with 0..8 and its float32 copy. | easy | 🚫 | `assert_array_equal` vs hard-coded expected |
| 2.2 ⭐ Strukturované pole | dtype `[("name", "U10"), ("mass", "f8"), ("charge", "i1")]` with 3 particles; change one field; sort by mass. | easy | 🚫 | asserts |
| 2.3 ⭐ Reprodukovatelná náhoda | `rng = default_rng(42)`; 1000 normals; mean/std; show that a second `default_rng(42)` reproduces; **predict** whether `rng.random()` after that gives the same number. | trivial | 🚫 | assert equality of streams |
| 3.1 ⭐ Indexování | On `m = np.arange(30).reshape(5, 6)`: 3rd row; last column; every second column; sub-matrix rows {0,2,4} × cols {1,3} (`ix_`); reversed rows. | easy | 🚫 | `assert_array_equal` |
| 3.2 ⭐ Masky | Random ints in [-10, 10] (seed 42): replace negatives with 0 in place; count values in [2, 5] with `&`; indices of the 3 largest (`argsort`); **fix** the provided `a > 2 & a < 5` line; `np.where` to implement a piecewise function `f(x) = x² for x<0 else sqrt(x)` without warnings (use `np.where` with `np.sqrt(np.abs(x))` or `np.errstate` — 🧮 note: `np.where` evaluates both branches). | medium | 🚫 | asserts; warnings check |
| 3.3 ➕ `argmax` 2-D | Position of the maximum of a random 6×7 via `unravel_index`. | easy | 🚫 | assert |
| 4.1 ⭐ View nebo kopie? (12) | The 05d table as a prediction dict (`"view"`/`"copy"`/`"chyba"`); then verified with `shares_memory`. | medium | 🚫 | check cell |
| 4.2 ⭐ Diagonála | Predict then run: `d = np.diag(a); d[0] = 100` → `ValueError`; write the diagonal two valid ways (`np.fill_diagonal`, `a.flat[::n+1]`). | easy | 🚫 | asserts |
| 4.3 ⭐ Transpozice | `b = a.T`: `b.base is a`? strides? Does `b.reshape(-1)` share memory? Predict, verify, explain in markdown. | easy | 🚫 | prediction check |
| 4.4 ⭐ 🪤 Normalizace na místě | Provided assistant function destroys input; write the test that exposes it (`x_orig = x.copy(); f(x); assert_array_equal(x, x_orig)`); fix. | easy | 🧑‍🏫 (explain) / 🚫 (code) | the test passes on the fixed version |
| 4.5 ➕ `+=` a dtype | Predict `a = np.arange(3); a += 0.5` → error; `a = a + 0.5` → float array. | trivial | 🚫 | try/except check |
| 5.1 ⭐ Float sémantika (predict-explain) | `np.nan == np.nan`; `np.nan in [np.nan]`?; `0.3 == 3 * 0.1`; `np.array(0) / 0`; `np.array(0) // 0`; `np.array([np.nan]).astype(int)` (undefined value + warning); `np.inf - np.inf`. Each with a one-line explanation in markdown. | medium | 🚫 | prediction check (strings "True"/"False"/"nan"/"warning") |
| 6.1 ➕ 🧑‍🏫 Verze NumPy 2 | Ask the tutor: "Co se změnilo v NumPy 2.0 a 2.4?" List 3 claims; verify each by code (`np.float_`, `np.trapz`, `np.in1d` absent; `np.trapezoid` present). | easy | 🧑‍🏫 | asserts on `hasattr` |
| 7 🏆 Sítová matice | Build the 2-D grid index matrix `np.arange(n*n).reshape(n, n)` and, with slicing only, the arrays of "left neighbour index" and "right neighbour index" for all interior horizontal edges (preparation for DU5). | medium | 🚫 | `assert_array_equal` for n=3 against hard-coded |

**`Week_05/kontrolni_test_1_ukazka.md`** (public sample, 8 items with answers): 3 aliasing/mutation predictions (list alias, `+=`, tuple with list), 1 scope (UnboundLocalError), 1 default-argument, 1 float (`0.1+0.2`, pick the right `isclose` call), 1 exception-flow (`try/except/else/finally` order of prints), 1 generator exhaustion. The real variants in `_solutions/kontrolni_testy/test1_A.md`, `_B`, `_C` (8 items each, same mix, different snippets) with answer keys.

Teacher notes: masters in `_solutions/Week_05/`. All hard-coded expected arrays computed by the master.

**Data files:** none.
