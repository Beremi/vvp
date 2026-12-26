# Block 09 – SciPy II: řídké matice a FFT (+ DU5)

**WP:** WP5. **Files:** `Week_09/09_ridke_matice_fft.ipynb` (main; master), `Week_09/09_ukoly.ipynb` (tasks; master), `Week_09/09x_doplnek_pandas_a_soubory.ipynb` (supplement, WP7; uses `Week_09/data/{aku.csv, README.md, senzory.csv, generate_senzory.py}` moved from Week_11), keep `Week_09/data/butterfly_noise.wav`, `Week_09/DU5/` (adapted, due **W12**). **Homework:** DU5 released (due Sunday W12); DU4 in progress. **Credits:** ≈ 8.

## Learning goals
- Explain when sparse storage wins; use the sparse **array** API (`csr_array`, `coo_array` with summed duplicates, `diags_array`, `kron`), the `*` vs `@` trap, `spy`.
- Solve sparse systems with `spsolve`, `splu` (factor once), `cg` with residual history; compute a few eigenpairs with `eigsh(sigma=)`; relate the largest eigenvalue to the explicit-diffusion time-step limit.
- Use `scipy.fft` (`rfft/rfftfreq`, normalisation), understand aliasing, denoise by thresholding, and show spectral derivative convergence (exponential) vs finite differences.
- Ask Copilot for a plan before code (Ask), verify the generated operator against a reference matrix.

## Time plan
| min | segment |
|---|---|
| 0–5 | Úvod (DU4 in progress; DU5 released, due W12). |
| 5–30 | §1 Proč řídké, formáty, `*` vs `@` (+ ✏️ 1 CSR by hand). |
| 30–55 | §2 Konstrukce a přímé řešiče (+ ✏️ 2 1-D Poisson manufactured). |
| 55–65 | Přestávka. |
| 65–85 | §3 Iterační řešiče a vlastní čísla (+ 💬 demo plan-then-generate). |
| 85–110 | §4 FFT (+ ✏️ 3 aliasing prediction, ✏️ 4 spectral derivative). Shrnutí. |
| 110–170 | Samostatné úlohy (3 DU defences). |
| 170–180 | Závěr: DU5 walkthrough (`A = I + εL`, the n = 3 reference matrix, vectorised assembly required, `spy` not `imshow`). |

## Main notebook `09_ridke_matice_fft.ipynb` (≈ 95 min; runtime < 40 s; ≈ 60 cells)

First cell: `import numpy as np; import matplotlib.pyplot as plt; from scipy import sparse; from scipy.sparse import linalg as spla; from scipy import fft, signal; from vvp.verify import observed_order, assert_order; from vvp.bench import bench` + one sentence explaining `bench(f, *args)` (best-of time; details in B11 – audit P2-8).

### 1. Proč řídké matice, formáty, past `*` vs `@` (≈ 22 min) — reuse 09a §1–§3
1. 1-D Laplacian n = 10⁴: dense `nbytes` 800 MB vs CSR ≈ 0.36 MB; matvec timing dense (n = 4000) vs sparse; 🧮 estimate before allocating (B05 habit).
2. Formats: `coo_array((data, (row, col)), shape=)` – duplicates **summed** (FEM assembly motivation); `csr_array` internals `data/indices/indptr` on a 4×4 (🔮 predict `indptr`); `lil_array` for incremental fill; `.toarray()` ⚠️ never for large n; `nnz`.
3. ⚠️ **Verze.** + 🪤 **AI past.** `csr_matrix` (legacy: `*` = matmul, `.todense()`) vs `csr_array` (`*` elementwise/broadcast – `A * x` gives an outer-product-shaped COO with no error, verified); the test `assert (A @ x).shape == (n,)`.
- **✏️ Společně: CSR ručně (6 min)** – stub: build the given 4×4 from `(data, (row, col))`; predict `indptr`/`indices`; verify; rebuild via `csr_array((data, indices, indptr))`; check `assert_array_equal(A.toarray(), expected)`.

### 2. Konstrukce a přímé řešiče (≈ 22 min) — reuse 09a §4–§5
1. `diags_array([-1., 2., -1.], offsets=[-1, 0, 1], shape=(n, n))` (float data), `eye_array`, `kron`: 2-D Laplacian `L2 = kron(I, T) + kron(T, I)`; `spy(L2)`; the DU5 matrix `I + εL` for n = 3 printed (9×9 reference).
2. `spsolve`; `splu(A.tocsc())` → `lu.solve(b)` for many right-hand sides (timing 100 solves); `lu.L/U/perm_r/perm_c` with the correct reconstruction `Pr @ A @ Pc ≈ L @ U` (1 cell); fill-in `lu.L.nnz` vs `A.nnz`.
- **✏️ Společně: 1-D Poisson s vyrobeným řešením (10 min)** – stub: `−u'' = f` on (0,1), Dirichlet, `diags_array` with `1/h²`; `u = sin(πx)`, `f = π² sin(πx)`; `spsolve`; `observed_order` on h = 1/16…1/512; check `assert_order(h, err, 2, tol=0.1)`; log-log plot (B07 function). This is the toolkit's "manufactured solution" in practice.

### 3. Iterační řešiče a vlastní čísla (≈ 20 min) — reuse 09a §6–§7 (+ audit P2-6)
1. `spla.cg(A, b, rtol=1e-10, callback=…)` collecting residual norms → semilogy; iterations vs n (≈ √cond); Jacobi preconditioner via `LinearOperator` (1 cell); 🧮 stopping tolerance is on the residual, not the error (relate via `cond`).
2. `spla.eigsh(A, k=4, which="LM")` vs `sigma=0` (shift-invert) for the smallest; compare the 1-D Laplacian eigenvalues with `2 − 2cos(kπ/(n+1))`; eigenvectors on the grid (`pcolormesh`): smallest modes are smooth.
3. 🧮 **Numerika.** explicit Euler for `u_t = κΔu` is stable only for `κΔt λ_max ≤ 2` → `Δt ≤ h²/(2κ)` (1-D), `h²/(4κ)` (2-D); refine h 2× → Δt 4×: the semidiscrete heat equation is **stiff** (B08 §3) → DU5 uses an implicit step; `eigsh(which="LA")` gives `λ_max` (audit P2-6 text, verified 3.99621).
- **💬 Ukázka: nejdřív plán, pak kód** – Ask, Auto, two turns in one chat. Turn 1: „Chci sestavit 2-D Laplacián na mřížce n×n s Neumannovou (bezodtokovou) okrajovou podmínkou jako `scipy.sparse` pole. Navrhni postup ve 2–4 krocích, zatím bez kódu.“ Expected: a plan with `kron` and corner adjustments of `T` (a weak model proposes a Python loop – reject and ask again: „Bez smyček přes buňky, pomocí `kron`.“). Turn 2: „Napiš kód podle kroku 1–3; vrať funkci `laplacian_neumann(n)`.“ Check cell: `assert_allclose(sparse.eye_array(9) + 0.1 * laplacian_neumann(3), reference_3x3(0.1))` (the DU5 reference matrix is a constant in the notebook). Fallback: captured plan + code. Lesson: a plan costs one cheap turn and catches the wrong approach before the expensive one. ≈ 2–3 credits.

### 4. Fourierova transformace: `scipy.fft` (≈ 25 min) — reuse 09b §1–§3, §5, §8 condensed; §4, §6, §7, §9 → `09x`
1. DFT in one formula; `rfft`/`rfftfreq(N, d=dt)`; amplitude normalisation `2|F|/N` (`|F|/N` for DC); ⚠️ **Verze.** `scipy.fftpack` is legacy and `fftpack.rfft` returns a packed real array – 🪤 AI code mixing it with `np.abs` plots nonsense; the test: output dtype is complex.
2. Synthetic signal (3 harmonics + seeded noise), one-sided spectrum with the three peak amplitudes checked (`assert_allclose` within 10 %); `IPython.display.Audio` for `data/butterfly_noise.wav` (1 cell).
3. Sampling and aliasing: 9 Hz sampled at 10 Hz → 1 Hz; Nyquist; 🔮 "11 Hz sampled at 10 Hz appears as?".
4. Denoising by thresholding (relative threshold `α·max|F|`, `irfft`); ⚠️ a demo, not a filter design (`signal.butter` + `sosfiltfilt` in `09x`).
5. Spectral derivative of `exp(sin x)` on [0, 2π): `irfft(1j·k·rfft(f))`; error vs N = 8…64 → ~1e-12 (exponential/spectral convergence) vs central differences (order 2); 🧮 the course's second convergence picture; `observed_order` is not finite here.
- **✏️ Společně: aliasing (4 min)** – prediction dict for 11, 19, 21 Hz sampled at 10 Hz; check by `rfft` peak.
- **✏️ Společně: spektrální derivace (8 min)** – stub: error table vs N for spectral and central differences; check error(N=64) < 1e-10 and FD error > 1e-3; one log-lin plot.

### Shrnutí
8 bullets. Last line: `Doplněk (nepovinné): 09x_doplnek_pandas_a_soubory.ipynb – pandas 3 pro měřená data, soubory s poli (npz, HDF5), csgraph, filtry, okna, 2-D FFT.`

## Task notebook `09_ukoly.ipynb` (core ≈ 50 min)

| # | Mode | Task | Statement | Diff. | min | Self-check | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 🤝 | Faktorizuj jednou | 50 right-hand sides: `splu` once vs `spsolve` ×50; equal solutions; timing. | easy | 7 | `assert_allclose`; `t_splu < t_spsolve` | v1 1.3 |
| 2 | 🤝 | CG a předpodmínění | 2-D Laplacian via `kron` for n = 32, 64, 128: `cg` iterations to rtol 1e-8 (table), with Jacobi; residual history plot; markdown: iterations ∝ n. | medium | 12 | residual < 1e-8‖b‖; iteration ratio per doubling in [1.6, 2.4] | v1 1.4 |
| 3 | 🚫 | `*` vs `@` a LU | (a) assistant code with `csr_array` and `A * x`: show the shape, write the assert, fix; (b) the one-permutation LU reconstruction on a nonsymmetric 5×5 fails – fix with `perm_r`/`perm_c`. | medium | 10 | shape assert; `assert_allclose(Pr @ A @ Pc, L @ U)` | v1 2.1 + 2.2 merged, mode → 🚫 |
| 4 | 🤝 | Odšumění nahrávky | Load `data/butterfly_noise.wav`; spectrum; threshold or a low-pass `butter` (`09x`); listen; markdown: cut-off and why. | medium | 12 | output length == input; energy above 8 kHz reduced ≥ 90 % | v1 3.1 |
| 5 | 🚫 | Čtyři pasti | (a) `fftpack.rfft` treated as complex, (b) `eigsh(which="LM")` when smallest were wanted, (c) `np.trapz`, (d) `spsolve` on a `lil_array` without conversion – find/fix/explain. | easy | 8 | asserts | v1 4.2, mode → 🚫 |
| **Navíc** | | | | | | | |
| 6 | 🤝 | Prompt cvičení: Laplacián s plánem | Repeat the demo yourself (plan turn, code turn); verify against `reference_3x3(0.1)`; log. Warm-up for DU5 bonus 3. | medium | home | `assert_allclose` | v1 4.1; ≈ 3 credits |
| 7 | 🤝 | Nejmenší vlastní módy | `eigsh(sigma=0)` for the 2-D Laplacian n = 30: 4 smallest vs analytic combos; plot the modes (warm-up for DU5 §5). | medium | home | `assert_allclose(rtol=1e-8)` | v1 1.5 |
| 8 | 🤝 | Okno | Leakage for 10.5 periods; Hann fixes it; amplitude within 5 % (`09x`). | easy | home | amplitude assert | v1 3.4 |
| 9 | 🤝 | `csgraph` | Random graph: components, BFS order vs a hand-written frontier loop (`09x`). | easy | home | sets equal | v1 1.6 |
| 10 | 🤝 | Konvoluční věta | `fftconvolve` vs `np.convolve`, timing (`09x`). | easy | home | `assert_allclose` | v1 3.5 |
| **Výzva** | | | | | | | |
| 11 | 🚫 | 2-D Poisson s vyrobeným řešením | `u = sin πx sin πy`, Dirichlet, `kron` operator, order 2; CG vs `spsolve` for n = 256. | hard | home | `assert_order(…, 2)` | v1 5 |

"Co dál": DU5 released (copy `kurz/Week_09/DU5`; due Sunday of W12 – the project week – plan accordingly); DU4 due Sunday of W10; next block: tests, packages, agent + project release.

## Homework: DU5 „Řídká matice a difuze na mřížce“ (reuse v1 DU5, 31 master tests)
Unchanged spec/tests (`_rework/04_outlines/week_09.md` §DU5 incl. audit P2-18 bonus text, n = 2…15). Adapt: header `**🤝 Režim: AI s ověřením (AI_LOG.md povinný).** · 10 b + 2 b bonus · odevzdání v neděli 12. týdne · odhad práce 6–8 h`; references `09a §7` → `09 §3`; bonus 3 text → „Neumannův Laplacián přes `kron` máš z úlohy 6 (nebo z ukázky v bloku 9)…“; the stability 🧮 fact is quoted in §6 (why the implicit step). **Teacher decision T2** (curriculum §6): due W12 vs W11.

## Doplněk `09x_doplnek_pandas_a_soubory.ipynb` (WP7; no master; data in `Week_09/data/`; runtime < 20 s)
11d §1–§9 trimmed to ≈ 30 cells (read_csv with `sep=";"`, `decimal=","` on `aku.csv`; `senzory.csv` with `parse_dates`; `loc/iloc`, masks, `.str`; missing data and `-999` placeholders; `groupby/agg`, `pivot_table`; `resample/rolling`; Copy-on-Write 🪤 (chained assignment); `to_numpy`; array file I/O `loadtxt/genfromtxt/savez_compressed/h5py`); 09a §8 `csgraph`; 09b §4 windows, §6 `butter`/`sosfiltfilt`, §7 convolution theorem, §9 2-D FFT. Header "Nepovinné; úlohy 4, 8–10 a projektová témata ho mohou použít."

## v1 → v2 mapping and deletions
09a §1–3 → §1; §4–5 → §2; §6–7 → §3 (+ P2-6 box); §8 → `09x`; 09b §1–3, §5, §8 → §4; §4, §6–7, §9 → `09x`; 11d → `09x`. Lab: 1.1 → ✏️ 1; 1.2 → ✏️ 2; 1.3 → 1; 1.4 → 2; 1.5 → 7; 1.6 → 9; 2.1–2.2 → 3; 3.1 → 4; 3.2 → ✏️ 3; 3.3 → ✏️ 4; 3.4 → 8; 3.5 → 10; 4.1 → 💬 demo + 6; 4.2 → 5; 5 → 11. Move `Week_11/data/*` → `Week_09/data/` (WP7). Delete `09a`, `09b`, `09_cviceni` (+ master).

## Copilot credit estimate
Teacher: 2 turns ≈ 3–5. Students: task 6 (home) ≈ 3, tasks 1–2/4 optional generation ≈ 3, explanations ≈ 2 → ≈ 8.

## Stav po implementaci (review v2, listopad 2026)

- `fftpack.rfft` code demo dropped (⚠️ Verze box remains, task 5a practises the trap); ✏️ aliasing 3 min. Part A ≈ 44 min, part B ≈ 45 min.
