# Week 06 — NumPy II: broadcasting, ufunc a redukce, lineární algebra (+ DU3 released)

**Work package:** WP3. **AI mode:** 🚫 for predict items, 🧑‍🏫 otherwise.
**Prerequisites:** W5 (memory model, indexing, views), W2 (floats), W3 (finite differences). **Lecture:** 06a (30 min), 06b (25 min), 06c (35 min). **Lab:** `06_cviceni.ipynb`. **Homework:** DU3 released (due Sunday of W8); DU2 due Sunday.

## Learning goals
- State and apply the broadcasting rules; predict result shapes; use the outer/pairwise patterns (`a[:, None] * b[None, :]`, distance matrices, Vandermonde/Cauchy); estimate the memory of broadcast temporaries; spot the `(n,)` vs `(n,1)` bug.
- Explain ufuncs (`out=`, `.reduce/.accumulate/.at/.outer`), reductions with `axis`/`keepdims`, `std(ddof=)`, nan-aware functions, `bincount`, `histogram`, sorting helpers, `einsum`, `np.trapezoid`; know that `np.vectorize` is not a speed-up.
- Solve `Ax=b` with `solve` (never `inv`), check residuals, use `norm`, `cond` (Hilbert demo), `lstsq`, `qr`, `cholesky`, `eig` vs `eigh`, `svd` with `Vh`, `matrix_rank`; know `det` is not a singularity test; batched `@`.

## Reuse / fix notes
- `06c`: broadcasting was one cell → full notebook 06a; `m1` built by nested comprehension → `np.arange(5) + 10*np.arange(5)[:, None]`; **fix** `U, S, V = svd` → `Vh`; "matrix·vector" wording; "ryze imaginární"; `inv(m2) @ m2` false intuition → Hilbert conditioning demo; add `solve/norm/cond/lstsq/eigh/qr/cholesky/rank/allclose`.
- `06d` → `06b`: keep Heaviside `np.vectorize` vs real vectorisation with timing, `np.add.at`; add ufunc concept, `axis/keepdims`, `ddof`, `where/argmax/clip/nanmean/bincount/histogram/einsum`; seeded rng.
- `06_ukoly`: keep 1.3.x vectorisation tasks (with reference loops and `assert_allclose`), 1.3.7 rank reasoning, 1.4.9 `add.at` (now with a given index vector), 1.4.7 `out=`; the 1.4.3 operator-validity trivia only as a 2-item predict.
- DU3: keep Part 1 (constrained spiral) and Part 2 (Mandelbrot) with **tests**; **fix** `%timeit` at n=10001 (≈4 min, 800 MB) → cap at 2001 with `-n1 -r3`; reference returns int; handle overflow with a mask; `imshow(origin="lower", extent=…)`.

---

## `06a_broadcasting.ipynb` — „Broadcasting (rozšiřování tvarů)“ (~32 cells; 2 `raises-exception`)

1. **Pravidla** — align shapes from the right; dimensions must be equal or 1; 1 stretches (virtually, stride 0); missing leading dims are 1. ASCII diagrams for `(3,4)+(4,)`, `(3,4)+(3,1)`, `(3,1)+(1,4)→(3,4)`, `(3,4)+(3,)` ✗ (💥 with the real message), `(2,3,4)+(3,1)`.
2. `np.broadcast_shapes`, `np.broadcast_to` (view, `strides` contain 0, read-only 💥), `np.broadcast_arrays`.
3. **Vzory** — scalar ops; row/column vectors `v[:, None]` vs `v[None, :]`; **outer product** `a[:, None] * b[None, :]` (= `np.outer`); **standardise columns** `(X - X.mean(axis=0)) / X.std(axis=0)`; **per-row scaling** `M * s[:, None]` (🔮 vs `M * s`); **Vandermonde** `x[:, None] ** np.arange(n)`; **Cauchy** `1 / (x[:, None] - y[None, :])`; `np.add.outer`, `np.subtract.outer`; `ogrid` for function tables `f(X, Y)` without `meshgrid`.
4. **Párové vzdálenosti** — `d = np.sqrt(((P[:, None, :] - P[None, :, :])**2).sum(axis=-1))` for `P.shape == (n, 3)`; 🧮 memory of the temporary `(n, n, 3)` float64: n=10⁴ → 2.4 GB (estimate before running!); the `|x|² + |y|² − 2x·y` formulation via `@` (and its cancellation issue for close points — 🧮); `scipy.spatial.distance.cdist` exists (W12 revisits).
5. 🪤 **AI past: (n,) vs (n,1)** — `y` from a CSV shaped `(100, 1)`, `y_pred` shaped `(100,)`; `err = y - y_pred` is `(100, 100)`; `err.mean()` plausible but wrong; the test `assert err.shape == y.shape`; `np.squeeze`/`ravel` fix; rule: assert shapes at function boundaries.
6. `keepdims=True` keeps broadcasting alignment (`X - X.mean(axis=1, keepdims=True)`); 🔮 items (6 shapes).
7. Shrnutí / Ověř se.

## `06b_ufunc_a_redukce.ipynb` — „Univerzální funkce a redukce“ (~34 cells)

1. **ufunc** — elementwise + broadcasting + dtype rules; `np.sin`, `np.exp`, `np.sqrt` on arrays; `out=` (in-place, no temporaries: `np.multiply(a, b, out=a)`); `np.add.reduce` == `sum`, `.accumulate` == `cumsum`, `.outer`, `.at` (unbuffered, repeated indices); `np.add.at(counts, idx, 1)` vs the wrong `counts[idx] += 1` (🔮: repeated indices count once) vs `np.bincount(idx, minlength=)` (fast 1-D alternative); FEM-assembly motivation sentence.
2. **Redukce** — `sum/mean/std/var/min/max/prod/argmax/argmin/cumsum/cumprod/any/all` with `axis` (0 = down the rows → per column; picture), `axis=None`, `axis=(0,1)`, `keepdims`; `std(ddof=1)` sample vs population (🧮 which one does `statistics.pvariance` compute — connects to W1 demo); `np.ptp`, `np.median`, `np.percentile`.
3. **nan a redukce** — `np.nanmean`, `np.nanmax`; `np.sum` of empty = 0, `np.max` of empty → `ValueError` (💥).
4. **Přesnost sčítání** — `np.sum` uses pairwise summation: `np.sum(np.full(10**7, 0.1, dtype=np.float32))` vs `np.float32` Python loop `sum()` (the loop accumulates error; NumPy ≈ exact) — 🧮 box; `np.float64` accumulation via `dtype=np.float64` in `sum`; `math.fsum` for exact.
5. **Užitečné** — `np.clip`, `np.round` (banker's), `np.floor/ceil`, `np.sign`, `np.abs`, `np.maximum` (elementwise, vs `np.max`), `np.diff`, `np.gradient` (central differences on a grid — W3 link), `np.trapezoid` (🕰️ `np.trapz` removed in NumPy 2.4 — AI past example), `np.interp` (preview W8), `np.histogram`, `np.digitize`.
6. **Řazení** — `np.sort`, `argsort` (+ reorder rows by a column), `np.unique(return_counts=True, return_index=True)`, `np.searchsorted`, `np.lexsort` one line, `np.partition` one line.
7. **Vektorizace skalární funkce** — Heaviside: Python loop → `np.vectorize` (same speed, convenience only; `%timeit`) → `np.where`/comparison (fast) → `np.heaviside`; `np.piecewise`; 🪤 AI past: "vectorised" code using `np.vectorize` presented as optimisation.
8. **`einsum`** — `np.einsum("ii", A)` trace, `"ij,jk->ik"` matmul, `"ij,ij->i"` row-wise dot, `"bij,bjk->bik"` batched; readability note.
9. Shrnutí / Ověř se.

## `06c_linearni_algebra.ipynb` — „Numerická lineární algebra v NumPy“ (~44 cells; runtime < 10 s)

1. `*` elementwise vs `@` matmul; `np.dot` for 1-D; `v @ v` inner; `np.vdot` (conjugates); `A.T` view; `A @ v` (matrix·vector).
2. **Soustavy** — `x = np.linalg.solve(A, b)`; **never** `np.linalg.inv(A) @ b`: timing (n=2000) and accuracy comparison (residual); residual check `np.linalg.norm(A @ x - b) / np.linalg.norm(b)`; multiple right-hand sides `solve(A, B)`; `LinAlgError` for singular (💥).
3. **Normy a podmíněnost** — `norm(v)`, `norm(v, ord=np.inf)`, `norm(A)` (Frobenius) vs `norm(A, 2)`; `np.linalg.cond(A)`; 🧮 **Hilbert matrix** (`scipy.linalg.hilbert(n)`): table n = 2..14: `cond`, relative error of `solve(H, H @ x_true)`; rule of thumb: lose `log10(cond)` digits; forward error ≤ cond × backward error (one sentence). ⚠️ `det(A) == 0` is not a singularity test: `det(0.1 * np.eye(100))` = 1e-100, `det(10*np.eye(100))` = 1e100; use `cond`/`matrix_rank`.
4. **Nejmenší čtverce** — fit a line/quadratic to noisy data (`rng`): `np.linalg.lstsq(V, y, rcond=None)` vs normal equations `solve(V.T @ V, V.T @ y)` (cond squared! show `cond(V)` vs `cond(V.T @ V)` for degree 8 Vandermonde on [0, 1]); `np.polynomial.Polynomial.fit` (scaled domain) as the proper tool (W8).
5. **Rozklady** — `qr` (and `solve_triangular` via `scipy.linalg` one line), `cholesky` for SPD (and `LinAlgError` if not), `eig` (general, complex) vs `eigh` (symmetric → real, ascending) — 🔮 `eigh` on a non-symmetric input uses only the lower triangle (silently wrong!); eigen check `A @ v ≈ λ v`; `svd(A, full_matrices=False)` → `U, S, Vh`; reconstruction `U @ np.diag(S) @ Vh` with `allclose` (🪤 AI past: `V.T`); low-rank approximation of a synthetic image (rank 5 vs 20, 1 cell with imshow deferred? — **no matplotlib before W7**: print the relative error `norm(A - A_k)/norm(A)` instead; the picture appears in 07b); `matrix_rank`; `pinv` one line.
6. **Dávkové operace** — `A.shape == (k, n, n)`, `A @ v[:, :, None]`, `np.linalg.solve` on stacks, `np.linalg.inv` on stacks; `einsum` reminder.
7. **`scipy.linalg`** — one cell: superset (`lu`, `solve_banded`, `solve_triangular`, `expm`, `hilbert`); same `solve` with `assume_a="pos"`.
8. **Komplexní pole** — `np.conj`, `.real/.imag`, `np.angle`, `np.abs`; `A.conj().T` (Hermitian transpose); 1 cell.
9. Shrnutí / Ověř se.

---

## `06_cviceni.ipynb` — „Cvičení 6: NumPy II“

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Odhadni tvar (8) | `(3,4)+(4,)`, `(3,4)+(3,)` (error), `(3,1)*(1,4)`, `(2,1,3)+(4,1)`, `v[:, None] - v`, `M.sum(0).shape`, `M.sum(1, keepdims=True).shape`, `np.broadcast_to(v, (3, 3)).strides`. | easy | 🚫 | prediction dict |
| 1.2 ⭐ Vektorizuj (reference loops given) | (a) pairwise distance matrix of 200 points in 2-D (loop reference) via broadcasting **and** via `@`-formula; compare with `scipy.spatial.distance.cdist`; (b) Cauchy matrix; (c) Cartesian→polar for an (n,2) array; (d) column standardisation; (e) outer product vs `np.outer`. | medium | 🚫 | `assert_allclose` vs the loop reference (rtol 1e-12; for the `@` formula 1e-8 and a markdown question why) |
| 1.3 ⭐ 🪤 (n,) vs (n,1) | Given `y` of shape (100,1) and prediction (100,): compute MSE naively (wrong), detect with a shape assert, fix. | easy | 🧑‍🏫 | assert MSE equals the loop value |
| 2.1 ⭐ Redukce | Row-wise argmax; per-column mean/std (ddof=1) of a seeded matrix; running mean via `cumsum`; `np.diff` of a sequence. | easy | 🚫 | `assert_allclose` vs loop versions |
| 2.2 ⭐ Histogram kostek | 10⁵ throws of two dice (`rng.integers`), counts of sums via `bincount` and via `np.add.at`, compare; expected frequencies. | easy | 🚫 | `assert_array_equal(bincount, add_at)`; chi-square-ish tolerance check vs expected |
| 2.3 ⭐ `add.at` s opakováním | Given `idx = np.array([0, 2, 2, 5, 0, 2])`: predict `c[idx] += 1` vs `np.add.at`. | easy | 🚫 | prediction check |
| 2.4 ➕ `out=` | Compute `(A + B) * (-A/2)` in place without temporaries (`np.add(A, B, out=B); np.divide(A, 2, out=A); np.negative(A, out=A); np.multiply(A, B, out=A)`). | medium | 🚫 | `assert_allclose` vs straightforward expression |
| 2.5 ⭐ Lichoběžník | `np.trapezoid(np.sin(x), x)` on [0, π] for n = 10, 20, 40, 80 → error table; ratio ≈ 4 → order 2 (🧮; the convergence plot comes in W7). | easy | 🚫 | assert ratios in [3.8, 4.2] |
| 3.1 ⭐ Soustava a reziduum | Random SPD `A = M.T @ M + n*I`, `b`; solve; residual < 1e-12; compare with `inv(A) @ b` timing (n=1000). | easy | 🚫 | assert residual |
| 3.2 ⭐ Hilbertova matice | Table n=2..14 of `cond` and relative error of `solve`; **predict first** at which n error exceeds 1e-3; explain via `log10(cond)`. | medium | 🚫 | prediction check (n between 10 and 13) |
| 3.3 ⭐ Nejmenší čtverce | Quadratic fit to noisy data (seed 42): `lstsq` on Vandermonde vs normal equations; print `cond(V)` and `cond(V.T@V)`; parameters within tolerance of the true ones. | medium | 🚫 | `assert_allclose` to true params with atol derived from noise (implementer sets) |
| 3.4 ⭐ Hodnost | `np.arange(30).reshape(5, 6)`: rank (= 2) and **why** (rows are affine combinations of two) — markdown. | easy | 🚫 | assert rank == 2 |
| 3.5 ⭐ Laplaceova matice 1-D | Tridiagonal `T` (2, −1); `eigh`; compare eigenvalues with `2 - 2cos(kπ/(n+1))`, k=1..n; eigenvectors orthonormal (`V.T @ V ≈ I`). Preview of DU5. | medium | 🚫 | `assert_allclose` (rtol 1e-10) |
| 3.6 ⭐ SVD správně | `U, S, Vh = svd(A)`; reconstruct; rank-k error table; the 🪤 `V.T` version fails `allclose`. | easy | 🚫 | `assert_allclose` reconstruction |
| 3.7 ➕ `eigh` past | Feed a non-symmetric matrix to `eigh`; compare with `eig`; explain. | easy | 🚫 | assert that they differ |
| 4.1 ⭐ 🪤 Tři chyby od asistenta | Snippets: (a) `inv(A) @ b` with cond 1e12 (compare error), (b) `det(A) < 1e-10` singularity check on `0.01*I`, (c) `np.vectorize` as "optimisation". For each: write the one-line test/measurement that exposes it. | medium | 🧑‍🏫 | asserts |
| 5 🏆 Vandermonde a `Polynomial.fit` | Degree-12 fit on [0, 1000]: raw Vandermonde `lstsq` vs `Polynomial.fit` (domain scaling); compare residuals and `cond`. | medium | 🚫 | assert `Polynomial.fit` residual ≤ raw |

Teacher notes: masters in `_solutions/Week_06/`. Reference loop implementations are **given** in the public notebook (they define the spec).

---

## DU3 — „NumPy bez cyklů: spirála a Mandelbrot“ (`Week_06/DU3/`; 8 b + 2 b; 🧑‍🏫; due Sunday of W8; effort 5–7 h)

**Files:** `zadani.ipynb`, `du3.py`, `tests/test_du3.py`, `_solutions/Week_06/DU3/…`. No matplotlib use is required for the **tests**; the notebook plots (students have W7 by the deadline — the plotting cells are marked "po Týdnu 7" and use only `imshow` with the exact call given).

**Part 1 — Celočíselná spirála.** `spiral_reference(n)` (the old loop version, now returning `np.int64`, given in `du3.py` as a reference) and `spiral(n: int) -> np.ndarray` to implement with constraints: one loop over rings only, exactly four slice assignments per ring using `np.arange` and step `-1` where needed, a zero border trimmed at the end, `n` odd (`ValueError` otherwise), dtype `int64`. Then `%timeit -n1 -r3` for n = 101, 1001, 2001 (**not** 10001) vs the reference; markdown: complexity of both and why the slice version is faster (number of Python-level operations ∝ n vs n²).

**Part 2 — Mandelbrotova množina.** `mandelbrot(xmin, xmax, ymin, ymax, n, k) -> np.ndarray[int]` returning the escape iteration count (k for points that never escape) on an `n×n` grid built with `np.linspace` + broadcasting (`c = x[None, :] + 1j * y[:, None]` so that row index ↔ y — state this layout explicitly); vectorised iteration with an **active mask** so diverged points are not iterated further (no overflow → the test runs with `warnings.simplefilter("error")`); `imshow(counts, origin="lower", extent=(xmin, xmax, ymin, ymax), cmap="viridis")` given; question: what happens without `origin="lower"` (image flipped) and why (row 0 at top).

**Part 3 — Ověření (markdown + code):** symmetry of counts about the real axis (`counts[::-1] ≈ counts` for symmetric `ymin=-ymax`), `c = 0` never escapes, `c = 1` escapes at iteration 3, `c = -1` never escapes (period-2 orbit); timing n=1000, k=100 < 3 s.

**Bonus (2 b):** Julia set for `c = -0.8 + 0.156j` reusing the iteration (1 b); Ulam prime spiral: `spiral(n)` + a sieve (`np.ones(n*n+1, bool)` with slice assignments) → boolean image; count primes on the two main diagonals (1 b).

**Visible tests:** `spiral(n)` equals `spiral_reference(n)` for n ∈ {1, 3, 5, 7, 21}; dtype integer; `ValueError` for even n; `mandelbrot` shape `(n, n)` and dtype integer; `counts[c==0] == k`, `counts[c==1] == 3` (implementer: verify exact count conventions and fix the expected value accordingly), symmetry, no warnings (test uses `warnings.simplefilter("error")`), all counts in `[0, k]`.
**Hidden tests:** n = 51, 101 equality; timing `spiral(1001)` < 0.5 s (catches a per-element loop); `mandelbrot` for a window with known escape structure (e.g. all points with |c| > 2 escape at iteration 1); `mandelbrot` count on a tiny grid vs a pure-Python reference; Julia/Ulam bonus checks (prime count on the diagonal for n=101 equals a hard-coded number).

**Rubric:** tests 4 b; constraints respected (reviewed) 1 b; timing + complexity explanation 1 b; verification part + orientation answer 2 b. **Oral:** "show me the four slices for ring 2", "why does the mask prevent overflow", "what does `extent` do".
