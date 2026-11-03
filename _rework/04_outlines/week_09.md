# Week 09 — SciPy II: řídké matice a FFT (+ DU5 released)

**Work package:** WP5. **AI mode:** 🤝 (lab §1–2 core derivations 🚫).
**Prerequisites:** W6 (linear algebra, `eigh`, Laplacian 1-D), W7 (`spy`, pcolormesh), W8 (verification toolkit, manufactured solutions). **Lecture:** 09a (50 min), 09b (40 min). **Lab:** `09_cviceni.ipynb`. **Homework:** DU5 released (due Sunday of W11); DU4 in progress.

## Learning goals
- Explain why and when sparse storage wins (memory/time demo); use the sparse **array** API (`csr_array`, `coo_array`, `lil_array`, `diags_array`, `eye_array`, `kron`, `.toarray()`), know the `*` vs `@` trap, duplicates summing in COO (assembly), `spy`.
- Solve sparse systems: `spsolve`, `splu` (factor once, solve many; correct permutations), iterative `cg`/`gmres` with residual history and a Jacobi/ILU preconditioner; compute a few eigenpairs with `eigsh` (`which`, `sigma`); use `csgraph` basics.
- Use `scipy.fft` (`rfft/rfftfreq`, normalisation, two-sided vs one-sided, `fftshift`), understand sampling/aliasing and leakage/windows, denoise by thresholding and by a proper filter (`scipy.signal`), use the convolution theorem and spectral differentiation (exponential convergence), 2-D FFT.

## Reuse / fix notes
- `08c`: keep formats + internal arrays, COO duplicate summing with FEM motivation, `diags`, `spsolve`, `splu`, triangular solves, `eigsh`. **Fix:** `*_matrix`/`.todense()` → `*_array`/`.toarray()`; markdown `sp.eye` → `sparse.eye_array`; `diags` int input FutureWarning → float data; **LU reconstruction uses both `perm_r` and `perm_c`** (`Pr @ A @ Pc = L @ U`); add dense-vs-sparse timing/memory, `cg`/`gmres`, preconditioning, `spy`, fill-in mention, `kron` 2-D Laplacian, `eigsh` smallest via `sigma`.
- `08d`: `fftpack` → `scipy.fft` (🕰️ box incl. the `fftpack.rfft` packed-format trap); `rfft/rfftfreq`, normalisation (the old threshold 200 was a magic number), seeded noise; keep the audio (`butterfly_noise.wav` moved to `Week_09/data/`); add aliasing, windows, `signal.butter`+`sosfiltfilt`, convolution theorem, spectral derivative.
- DU5: name the operator (implicit Euler step for the heat equation on a grid with Neumann boundary); vectorised assembly becomes **required** (skeleton without syntax errors); tests on invariants; smallest eigenmodes; `spy` instead of dense `imshow` for n=100; time-stepping with mass conservation.

---

## `09a_ridke_matice.ipynb` — „Řídké matice“ (~46 cells; runtime < 30 s)

1. **Proč řídké** — 1-D Laplacian for n = 10⁴: dense `nbytes` = 800 MB vs `csr.data.nbytes + indices + indptr` ≈ 0.36 MB; matvec timing dense (n=4000) vs sparse; `solve` dense O(n³) vs `spsolve` banded; 🧮 estimate before allocating (W5 habit).
2. **Formáty** — `coo_array((data, (row, col)), shape=)`: duplicates are **summed** (keep the FEM/assembly motivation: contributions from elements sharing a node); `csr_array`: `data`, `indices`, `indptr` printed for a 4×4 example and explained (🔮 predict `indptr`); `csc_array`; `lil_array` for incremental fill (slow matvec; convert); `dok_array` one line; conversions `.tocsr()`, `.tocoo()`; `.toarray()` (⚠️ never for large n); `nnz`, `.eliminate_zeros()`, `.sum_duplicates()`.
3. **Array vs matrix API** — 🕰️/🪤 box: `csr_matrix` (legacy): `*` is matmul, `.todense()` returns `np.matrix`; `csr_array` (current): `*` is **elementwise/broadcast** (verified: `csr_array * vector` → a `coo_array` of outer-product shape, no error!), `@` is matmul; AI-generated code mixes them — the test: `assert (A @ x).shape == (n,)`.
4. **Konstrukce** — `diags_array([-1., 2., -1.], offsets=[-1, 0, 1], shape=(n, n))` (float data to avoid the FutureWarning), `eye_array`, `block_diag`, `kron`: 2-D Laplacian `L2 = kron(I, T) + kron(T, I)`; `spy(L2)` and `spy(L2, markersize=…)`; the DU5 matrix `I + ε·L` preview with n = 3 and its 9×9 print (reference matrix from DU5).
5. **Přímé řešení** — `spsolve(A, b)` (CSC/CSR); `splu(A.tocsc())` → `lu.solve(b)` for many rhs (timing: 100 solves with `splu` vs 100 `spsolve`); `lu.L`, `lu.U`, `lu.perm_r`, `lu.perm_c`: reconstruction **`Pr @ A @ Pc ≈ L @ U`** with `Pr = csc_array((ones, (perm_r, arange)))` as in the SciPy docs (the old notebook used one permutation; it only worked because the matrix was symmetric); `spsolve_triangular` once; fill-in: `lu.L.nnz` vs `A.nnz` for the 2-D Laplacian (why ordering matters).
6. **Iterační řešiče** — `cg(A, b, rtol=1e-10, callback=…)` collecting residual norms → semilogy plot; iterations vs n (grows ~√cond); Jacobi preconditioner `M = diags_array(1/A.diagonal())` via `LinearOperator`; `spilu` + `LinearOperator(matvec=ilu.solve)` one cell; `gmres` for nonsymmetric; 🧮 stopping tolerance is on the residual, not on the error — relate via `cond`.
7. **Vlastní čísla** — `eigsh(A, k=4, which="LM")` (largest) vs `which="SM"` (slow) vs **`sigma=0`** (shift-invert, fast) → smallest; compare the 1-D Laplacian eigenvalues with `2 − 2cos(kπ/(n+1))` (`assert_allclose`); eigenvectors reshaped to the grid and plotted (`pcolormesh`); the DU5 lesson: the *smallest* modes are the smooth ones.
8. **`csgraph`** — `connected_components`, `shortest_path`, `breadth_first_order` on a small random graph (`rng`); link to W12 case study.
9. Shrnutí / Ověř se.

## `09b_fft.ipynb` — „Fourierova transformace: `scipy.fft`“ (~40 cells; runtime < 20 s; audio cell loads `data/butterfly_noise.wav`)

1. **Co FFT počítá** — DFT definition (one formula), `fft`/`ifft`, `rfft`/`rfftfreq(N, d=dt)` for real signals, amplitude normalisation `2|F|/N` (and `|F|/N` for the DC term), `fftshift` for two-sided plots; 🕰️ box: `scipy.fftpack` is legacy and **`fftpack.rfft` returns a packed real array**, not complex — AI code mixing `fftpack.rfft` with `np.abs(...)` plots nonsense; the test: `rfft` output dtype is complex.
2. **Syntetický signál** (keep, seeded): 3 harmonics + Gaussian noise (`rng.normal`), `Audio` playback, one-sided spectrum with correct frequencies and amplitudes (`assert_allclose` on the three peaks' amplitudes within 10 %).
3. **Vzorkování a aliasing** — sample 9 Hz at 10 Hz → apparent 1 Hz (plot); Nyquist; 🧮 rule and a 🔮 item ("11 Hz sampled at 10 Hz appears as?").
4. **Únik (leakage) a okna** — non-integer number of periods → smeared peak; `signal.windows.hann` fixes it; amplitude correction factor (1 cell).
5. **Odšumění prahem** (keep, now relative): zero coefficients with `|F| < α·max|F|`, `irfft`, compare SNR; the audio task reused in the lab; ⚠️ thresholding is a demo, not a filter design.
6. **Pořádný filtr** — `signal.butter(4, fc, fs=fs, output="sos")` + `sosfiltfilt` (zero-phase); frequency response `sosfreqz`; 1 cell each.
7. **Konvoluce** — `signal.fftconvolve` vs `np.convolve` timing (n = 10⁵); the convolution theorem in one formula; moving average as convolution.
8. **Spektrální derivace** — periodic `f(x) = exp(sin x)` on [0, 2π): `df = irfft(1j·k·rfft(f))`; error vs N table: N = 8, 16, 32, 64 → error drops to ~1e-12 (exponential/spectral convergence) vs central differences (order 2) — 🧮 the course's second convergence picture; `observed_order` is not finite for spectral methods (say so).
9. **2-D FFT** — `fft2` of a synthetic image; low-pass mask; `ifft2`; 1–2 cells.
10. Shrnutí / Ověř se.

---

## `09_cviceni.ipynb` — „Cvičení 9: řídké matice a FFT“

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ CSR ručně | Build the given 4×4 matrix from `(data, (row, col))`; **predict** `indptr`/`indices`; verify; then build the same via `csr_array((data, indices, indptr))`. | easy | 🚫 | `assert_array_equal(A.toarray(), expected)`; prediction check |
| 1.2 ⭐ 1-D Poisson | `−u'' = f` on (0,1), Dirichlet, `diags_array` with `1/h²`; manufactured `u = sin(πx)`, `f = π² sin(πx)`; `spsolve`; `observed_order` = 2 on h = 1/16…1/512; plot error vs h (log-log). | medium | 🚫 | `assert_order(h, err, 2, tol=0.1)` |
| 1.3 ⭐ Faktorizuj jednou | 50 right-hand sides: `splu` once vs `spsolve` ×50 timing; verify equal solutions. | easy | 🤝 | `assert_allclose`; `t_splu < t_spsolve` |
| 1.4 ⭐ CG a předpodmínění | 2-D Laplacian via `kron` for n = 32, 64, 128: `cg` iterations to rtol 1e-8 (table), with Jacobi preconditioner; residual history plot; markdown: iterations ∝ n (≈ √cond). | medium | 🤝 | asserts on residual < 1e-8·‖b‖; iterations roughly double per n doubling (ratio in [1.6, 2.4]) |
| 1.5 ⭐ Nejmenší vlastní módy | `eigsh(sigma=0)` for the 2-D Laplacian n=30: 4 smallest eigenvalues vs analytic `(2−2cos(πk/(n+1))) + (2−2cos(πl/(n+1)))` combos; plot the 4 modes as grids. | medium | 🤝 | `assert_allclose` (rtol 1e-8) |
| 1.6 ➕ `csgraph` | Random graph (seed 42, 200 nodes): connected components, BFS order from node 0; compare the reachable set with a hand-written frontier loop. | easy | 🤝 | `assert_array_equal` sets |
| 2.1 ⭐ 🪤 `*` vs `@` | Assistant code with `csr_array` and `A * x`: show the shape, write the assert that catches it, fix. | easy | 🤝 | assert shape |
| 2.2 ⭐ 🪤 LU rekonstrukce | Given the old one-permutation reconstruction on a **nonsymmetric** 5×5: it fails; fix with `perm_r`/`perm_c`. | medium | 🤝 | `assert_allclose(Pr @ A @ Pc, L @ U)` |
| 3.1 ⭐ Odšumění nahrávky | Load `data/butterfly_noise.wav` (mono, 44.1 kHz, 7 s); spectrum; choose a threshold / a low-pass `butter`; listen; markdown: what you heard, which cut-off, why. | medium | 🤝 | assert output length == input; energy above 8 kHz reduced ≥ 90 % |
| 3.2 ⭐ Aliasing | Predict the apparent frequency for 11 Hz, 19 Hz, 21 Hz sampled at 10 Hz; verify with `rfft` peak. | easy | 🚫 | prediction check |
| 3.3 ⭐ Spektrální derivace | `exp(sin x)` derivative error vs N = 8…64; compare with central differences at the same N. | medium | 🚫 | assert error(N=64) < 1e-10; FD error > 1e-3 |
| 3.4 ➕ Okno | Show leakage for 10.5 periods; fix with Hann; amplitude recovered within 5 %. | easy | 🤝 | assert amplitude |
| 3.5 ➕ Konvoluční věta | `fftconvolve` vs `np.convolve` on random signals (seed): equal, timing. | easy | 🤝 | `assert_allclose` |
| 4.1 ⭐ Prompt cvičení | Ask the assistant for "the 2-D Laplacian as a sparse array using kron, Neumann boundary, n×n grid"; verify against the DU5 n=3 reference matrix (ε=0.1 → `I + ε L`); log. | medium | 🤝 | `assert_allclose(A.toarray(), reference)` |
| 4.2 ⭐ 🪤 Čtyři pasti | (a) `fftpack.rfft` treated as complex, (b) `eigsh(which="LM")` when smallest were wanted, (c) `np.trapz` (removed), (d) `spsolve` on a `lil_array` without conversion (warning) — find/fix/explain. | easy | 🤝 | asserts |
| 5 🏆 2-D Poisson vyrobené řešení | `u = sin(πx) sin(πy)`, Dirichlet, `kron` operator, `observed_order` 2; CG vs `spsolve` time for n = 256. | hard | 🚫 | `assert_order(…, 2)` |

Teacher notes: masters in `_solutions/Week_09/`; the DU5 n=3 reference matrix is a constant in the lab (same as in DU5).

**Data files:** `Week_09/data/butterfly_noise.wav` (moved from Week_08; 617 kB; mono 44.1 kHz; keep as is).

---

## DU5 — „Řídká matice a difuze na mřížce“ (`Week_09/DU5/`; 8 b + 2 b; 🤝 + `AI_LOG.md`; due Sunday of W11; effort 6–8 h)

**Files:** `zadani.ipynb`, `du5.py`, `tests/test_du5.py`, `AI_LOG.md`, `_solutions/Week_09/DU5/…`.

**What the matrix is (say it in the text):** `A = I + ε L`, where `L` is the graph Laplacian of the 4-neighbour n×n grid (Neumann/no-flux boundary): `L[i,i] = deg(i)`, `L[i,j] = −1` for neighbours. `A x = b` is **one implicit Euler step** of the heat equation `u_t = κ Δu` with `ε = κ δt / h²`. Keep the picture and the n=3 reference matrix (ε=0.1) from the old DU5; cells ordered row-major.

**Module signatures:**
```python
def assemble_loop(n: int, eps: float) -> sparse.csr_array        # lil_array filled in a double loop, converted to CSR
def assemble_vectorized(n: int, eps: float) -> sparse.csr_array  # index arrays for horizontal/vertical edges + diagonal → coo_array → tocsr; no Python loops over cells
def reference_3x3(eps: float) -> np.ndarray                      # the 9×9 reference (given)
def solve_step(A, u: NDArray) -> NDArray                         # one implicit step with spsolve
def simulate(n: int, eps: float, u0: NDArray, n_steps: int) -> NDArray   # (n_steps+1, n, n) using splu once
def smallest_modes(n: int, k: int) -> tuple[NDArray, NDArray]   # k smallest eigenpairs of L via eigsh(sigma=…) (or of A)
def laplacian_eigenvalues_exact(n: int) -> NDArray              # sorted λ_kl = (2−2cos(πk/n)) + (2−2cos(πl/n)), k,l = 0..n−1 (Neumann)
```

**Tasks:**
1. `assemble_loop`; print for n=3 (compare with `reference_3x3`); `spy` for n=100 (**not** `imshow(A.toarray())` — ⚠️ 800 MB).
2. `assemble_vectorized` (hint structure from the old bonus: index matrix `np.arange(n*n).reshape(n, n)`, right/left/down/up neighbour index arrays via slicing — the W5 🏆 task prepared this); compare with the loop version for n = 1..12 (`(A1 - A2).nnz == 0` or `allclose` on `toarray()` for small n); timing n = 200 (vectorised < 0.5 s).
3. Properties as tests in the notebook: symmetric, every row sums to 1, `nnz == n² + 4n(n−1)`, five diagonals (`A.diagonal(k)` for k ∈ {0, ±1, ±n} nonzero elsewhere zero), positive definite (`eigsh` smallest > 0).
4. Solve `A x = b` with `b` = unit square in the middle (given), plot `x` as a grid; CG iterations vs `spsolve` time for n = 100.
5. Eigenmodes: 4 **smallest** eigenpairs of `L`, plotted as grids; compare eigenvalues with `laplacian_eigenvalues_exact(n)[:4]` (`assert_allclose`); markdown: why the smallest modes are smooth and the largest are checkerboards.
6. Time stepping: `simulate(60, 0.5, u0=hot square, 50)`; animation or 6 snapshots; **mass conservation** `u.sum()` constant to 1e-10 relative (why: `1ᵀA = 1ᵀ` for Neumann → the row-sum property); maximum principle (max decreases).
7. **Ověření** section (checks used and why independent) + `AI_LOG.md`.
8. ➕ Bonus (2 b): Dirichlet variant (boundary cells fixed at 0) built with `kron` (`T` tridiagonal): compare with the Neumann one; show mass is **not** conserved and the smallest eigenvalue is positive; 3-D grid assembly with `kron` for n=20 and `spy`.

**Visible tests:** `assemble_loop(3, 0.1)` equals the reference (`toarray`, rtol 1e-12); `assemble_vectorized(3, 0.1)` equals it; both agree for n ∈ {1, 2, 5, 8}; symmetry; row sums 1; nnz formula for n = 10; dtype float64; `solve_step` residual < 1e-10; `simulate` conserves mass (n=20, 10 steps, 1e-10); `smallest_modes(10, 3)` eigenvalues match `laplacian_eigenvalues_exact(10)[:3]` (rtol 1e-8; the first is 0 → use atol 1e-8); returns CSR.
**Hidden tests:** `assemble_vectorized(300)` < 1 s (loop version would take seconds); n=1 edge case; `A` positive definite; `simulate` maximum principle; `smallest_modes` eigenvectors orthonormal; eigenvector for λ=0 is constant; `solve_step` with a random `u` matches dense `np.linalg.solve` for n=6; both assemblers return the same `indices/indptr` after `sort_indices()`.

**Rubric:** tests 3 b; plots + property tests + interpretation (3, 5, 6) 3 b; "Ověření" + AI log 2 b; bonus 2 b. **Oral:** "what is ε physically", "why are row sums 1 and what does it imply", "change the stencil to 8 neighbours — which lines change".
