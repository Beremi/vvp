# Block 06 – NumPy II: broadcasting, ufunc a redukce, lineární algebra (+ DU3)

**WP:** WP3. **Files:** `Week_06/06_numpy_broadcasting_linalg.ipynb` (main; master), `Week_06/06_ukoly.ipynb` (tasks; master), `Week_06/06x_doplnek_linalg.ipynb` (supplement), `Week_06/DU3/` (adapted). **Homework:** DU3 released (due Sunday W8); DU2 due Sunday. **Credits:** ≈ 3.

## Learning goals
- State and apply the broadcasting rules; predict result shapes; use outer/pairwise patterns (`a[:, None] * b[None, :]`, distance matrix, Vandermonde); estimate temporaries; spot the `(n,)` vs `(n,1)` bug.
- Use ufuncs (`out=`, `.reduce`, `.at`), reductions with `axis`/`keepdims`, `std(ddof=)`, `bincount`, `np.trapezoid`; know `np.vectorize` is not a speed-up.
- Solve `Ax = b` with `solve` (never `inv`), check residuals, use `norm`, `cond` (Hilbert), `lstsq` vs normal equations, `eigh`, `svd` with `Vh`; know `det` is not a singularity test.

## Time plan
| min | segment |
|---|---|
| 0–5 | Úvod (CP1 results; DU2 due Sunday). |
| 5–30 | §1 Broadcasting (+ ✏️ 1 shapes, ✏️ 2 distances). |
| 30–50 | §2 ufunc a redukce (+ ✏️ 3 trapezoid order). |
| 50–60 | Přestávka. |
| 60–95 | §3 Lineární algebra (+ 💬 demo, ✏️ 4 Hilbert). |
| 95–105 | §4 Rozklady (short). Shrnutí. |
| 105–165 | Samostatné úlohy (3 DU defences). |
| 165–180 | Závěr: DU3 walkthrough (spiral constraints, Mandelbrot mask, `imshow(origin="lower")` note "plot after B07"). |

## Main notebook `06_numpy_broadcasting_linalg.ipynb` (≈ 95 min; runtime < 10 s; ≈ 60 cells)

First cell: `import numpy as np; from numpy.linalg import solve, norm, cond, eigh, svd, lstsq; rng = np.random.default_rng(42)`; `from vvp.verify import assert_close` where used.

### 1. Broadcasting (≈ 25 min) — reuse 06a
1. Rules (align right; equal or 1; 1 stretches with stride 0) with 4 ASCII diagrams; ⚠️ **Záměrná chyba.** `(3,4) + (3,)` with the real message; `np.broadcast_shapes`, `np.broadcast_to` (read-only view, strides 0).
2. Patterns in one cell each: `v[:, None]` vs `v[None, :]`; outer product; column standardisation; per-row scaling (🔮 `M * s` vs `M * s[:, None]`); Vandermonde `x[:, None] ** np.arange(n)`; `ogrid` function tables.
3. 🪤 **AI past.** `(n,) vs (n,1)`: `y` from a CSV shaped `(100, 1)`, `y_pred` `(100,)` → `err` is `(100, 100)`, mean plausible but wrong; the test `assert err.shape == y.shape`; rule: assert shapes at boundaries.
4. `keepdims=True` (1 cell).
- **✏️ Společně: odhadni tvar (5 min)** – prediction dict of 8 shapes (v1 lab 1.1 list incl. the error case and `broadcast_to(...).strides`).
- **✏️ Společně: párové vzdálenosti (8 min)** – stub: distance matrix of 200 seeded 2-D points via `P[:, None, :] - P[None, :, :]` **and** via `|x|²+|y|²−2x·y` with `@`; reference loop given; check `assert_allclose` (rtol 1e-12 for broadcasting, 1e-8 for `@` + a markdown question why). 🧮 **Numerika.** memory of the `(n, n, 3)` temporary (n = 10⁴ → 2.4 GB) and the cancellation in the `@` formula for close points.

### 2. ufunc a redukce (≈ 18 min) — reuse 06b condensed
1. ufunc = elementwise + broadcasting + dtype rules; `out=` (no temporaries); `np.add.reduce/accumulate`; `np.add.at` vs 🔮 `counts[idx] += 1` with repeated indices; `np.bincount(minlength=)`. One sentence: this is FEM assembly (DU5).
2. Reductions `axis` (picture: axis 0 goes down the rows), `keepdims`, `std(ddof=)` (🧮 which one `statistics.pvariance` computes – B01), `nanmean`, ⚠️ **Záměrná chyba.** `np.max([])`.
3. Summation accuracy: `np.sum` pairwise vs a float32 loop (🧮 box).
4. Useful: `clip`, `diff`, `gradient` (B03 link), `np.trapezoid` (⚠️ **Verze.** `np.trapz` removed in NumPy 2.4 – AI writes it constantly), `argsort` reorder rows, `unique(return_counts=True)`.
5. 🪤 **AI past.** `np.vectorize` presented as "vectorised" optimisation: Heaviside loop vs `np.vectorize` vs `np.where` with `%timeit`.
- **✏️ Společně: řád lichoběžníku (7 min)** – stub: `np.trapezoid(np.sin(x), x)` on [0, π] for n = 10, 20, 40, 80; error table; check ratios in [3.8, 4.2]. 🧮 "ratio 4 per doubling = order 2; the plot comes in B07, the formal tool in B08."

### 3. Lineární algebra (≈ 30 min) — reuse 06c §1–§4
1. `*` vs `@`, `np.dot` for 1-D, `A.T` view (1 cell).
2. `solve(A, b)`; **never** `inv(A) @ b`: timing (n = 2000) and residual comparison; residual check `norm(A @ x - b) / norm(b)`; ⚠️ **Záměrná chyba.** `LinAlgError` singular.
3. Norms, `cond`; 🧮 **Numerika.** Hilbert table n = 2..14 (`scipy.linalg.hilbert`): `cond`, relative error of `solve(H, H @ x_true)`; lose `log10(cond)` digits; forward error ≤ cond × backward error. ⚠️ **Pozor.** `det(A) == 0` is not a singularity test (`det(0.1·I₁₀₀)`).
4. Least squares: quadratic fit on seeded noisy data; `lstsq(V, y, rcond=None)` vs normal equations (`cond(V)` vs `cond(V.T @ V)` for degree 8 on [0, 1]); `Polynomial.fit` as the proper tool (B08).
- **💬 Ukázka: tři způsoby, jak to může být špatně** – Ask, Auto, selection = a 12-line snippet solving a least-squares problem via `inv(V.T @ V) @ V.T @ y` with `det(V.T @ V) < 1e-10` as a singularity check. Prompt: „Uveď tři způsoby, jak tento kód může dát numericky špatný výsledek, i když proběhne bez chyby. Neopravuj ho.“ Expected: a good model names `inv`, normal equations (κ²), `det` threshold; a weak one names only one. Check cell: run the snippet on the degree-8 Vandermonde and compare with `lstsq` (`assert_allclose` fails or passes – both outcomes teach). Fallback: captured answer listing all three. Lesson: adversarial prompts beat "je to správně?". ≈ 1–2 credits.
- **✏️ Společně: Hilbertova matice (8 min)** – stub: table n = 2..14 of `cond` and relative error; **predict first** at which n the error exceeds 1e-3; check prediction in [10, 13]; markdown: `log10(cond)` rule.

### 4. Rozklady (≈ 8 min) — reuse 06c §5 condensed to 4 cells
`eigh` for symmetric (🔮 `eigh` on a non-symmetric input silently uses the lower triangle) + check `A @ v ≈ λ v`; `svd(full_matrices=False)` → `U, S, Vh` with reconstruction `allclose` (🪤 **AI past.** `V.T` instead of `Vh`); `matrix_rank`; `cholesky` one line; the 1-D Laplacian `T` (2, −1) eigenvalues `2 − 2cos(kπ/(n+1))` checked with `assert_allclose` – the DU5 preview (1 cell, kept from lab 3.5 as exposition).

### Shrnutí
8 bullets. Last line: `Doplněk (nepovinné): 06x_doplnek_linalg.ipynb – einsum, dávkové operace, komplexní pole, scipy.linalg, qr.`

## Task notebook `06_ukoly.ipynb` (core ≈ 50 min)

| # | Mode | Task | Statement | Diff. | min | Self-check | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 🚫 | Vektorizuj (reference loops given) | (a) Cauchy matrix `1/(x_i − y_j)`; (b) Cartesian → polar for an (n,2) array; (c) column standardisation; (d) outer product vs `np.outer`. | medium | 12 | `assert_allclose` vs loops (rtol 1e-12) | v1 1.2 b–e (distances are ✏️ 2) |
| 2 | 🚫 | Histogram kostek | 10⁵ throws of two dice; counts of sums via `bincount` and `np.add.at`; expected frequencies. | easy | 8 | `assert_array_equal(bincount, add_at)`; tolerance vs expected | v1 2.2 |
| 3 | 🚫 | Redukce | Row-wise argmax; per-column mean/std(ddof=1); running mean via `cumsum`; `np.diff`. | easy | 7 | vs loop versions | v1 2.1 |
| 4 | 🚫 | Soustava a reziduum | Random SPD `A`, solve, residual < 1e-12; `inv(A) @ b` timing n = 1000. | easy | 6 | residual assert | v1 3.1 |
| 5 | 🚫 | SVD správně | `U, S, Vh = svd(A)`; reconstruct; rank-k error table; the `V.T` version fails `allclose`. | easy | 6 | reconstruction | v1 3.6 |
| 6 | 🧑‍🏫 | Tři chyby od asistenta | Snippets: (a) `inv(A) @ b` with cond 1e12, (b) `det(A) < 1e-10` on `0.01·I`, (c) `np.vectorize` "optimisation". For each write the one-line test/measurement that exposes it (you may ask the tutor *why*, not *what to write*). | medium | 10 | asserts | v1 4.1 |
| **Navíc** | | | | | | | |
| 7 | 🚫 | Nejmenší čtverce | Quadratic fit: `lstsq` vs normal equations; print both `cond`s; parameters within tolerance. | medium | home | `assert_allclose` to true params | v1 3.3 |
| 8 | 🚫 | `(n,)` vs `(n,1)` | Given shapes: compute MSE naively (wrong), detect with a shape assert, fix. | easy | home | MSE equals loop value | v1 1.3 |
| 9 | 🚫 | `out=` bez dočasných polí | `(A + B) * (-A/2)` in place. | medium | home | `assert_allclose` | v1 2.4 |
| 10 | 🚫 | Hodnost | `np.arange(30).reshape(5, 6)`: rank and why. | easy | home | rank == 2 | v1 3.4 |
| 11 | 🚫 | `eigh` past | Non-symmetric input to `eigh` vs `eig`; explain. | easy | home | differ | v1 3.7 |
| **Výzva** | | | | | | | |
| 12 | 🚫 | Vandermonde a `Polynomial.fit` | Degree-12 fit on [0, 1000]: raw `lstsq` vs `Polynomial.fit`. | medium | home | residual comparison | v1 5 |

"Co dál": DU3 released today (copy `kurz/Week_06/DU3`); DU2 due Sunday; B05–B06 fundamentals return in DU3 and the AI-free oral checks.

## Homework: DU3 „NumPy bez cyklů: spirála a Mandelbrot“ (reuse v1 DU3, 33 master tests)
Unchanged spec/tests (`_rework/04_outlines/week_06.md` §DU3). Adapt header `**🧑‍🏫 Režim: AI jako tutor.** · 10 b + 2 b bonus · odevzdání v neděli 8. týdne · odhad práce 5–7 h`; the plotting cells keep the note "po bloku 7" (the `imshow` call is given); references `(→ 05b §5)` → `(→ 05 §2)`.

## Doplněk `06x_doplnek_linalg.ipynb` (WP3; no master)
06b §8 `einsum`; 06c §6 batched operations (`A.shape == (k, n, n)`, `solve` on stacks); §7 `scipy.linalg` (`lu`, `solve_banded`, `solve_triangular`, `expm`); §8 complex arrays (`conj`, `A.conj().T`); `qr`; `np.lexsort/partition`.

## v1 → v2 mapping and deletions
06a → §1; 06b §1–5, §7 → §2; §6, §8 → `06x`; 06c §1–4 → §3; §5 → §4; §6–8 → `06x`. Lab: 1.1 → ✏️ 1; 1.2 a → ✏️ 2, b–e → 1; 1.3 → 8; 2.1 → 3; 2.2 → 2; 2.3 → folded into §2 🔮; 2.4 → 9; 2.5 → ✏️ 3; 3.1 → 4; 3.2 → ✏️ 4; 3.3 → 7; 3.4 → 10; 3.5 → §4 exposition cell; 3.6 → 5; 3.7 → 11; 4.1 → 6; 5 → 12. Delete `06a…06c`, `06_cviceni` (+ master).

## Copilot credit estimate
Teacher: 1 turn ≈ 1–3. Students: task 6 ≈ 1–2, explanations ≈ 1 → ≈ 3.

## Stav po implementaci (review v2, listopad 2026)

- `keepdims` moved from §1 to §2. Implemented time plan: §1 5–37, §2 37–60, **break 60–70 (after §2)**, §3 (+ 💬) 70–94, §4 + Shrnutí 94–105, tasks 105–165, závěr (DU3) 165–180.
- Task core 49 min.
