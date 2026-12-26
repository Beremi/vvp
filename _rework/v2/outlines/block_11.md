# Block 11 – Výkon a paralelismus: měření, model nákladů, Numba

> **v2.1:** Tato osnova je podkladem pro §1–§4 hlavního notebooku: původní §1 se nově dělí na měření (§1) a profilování (§2), původní §2 odpovídá §3 a původní §3 odpovídá §4. Hlavní notebook je `11_vykon_numba_jax.ipynb` (§5 JAX: jit, x64, vmap, .at[]; §6 grad, Newton, úskalí jit, Numba vs JAX); paralelismus (dříve §4) je v `11z_doplnek_paralelismus.ipynb`; úlohy jsou přečíslované 1–12 (3 = grad, 4 = vmap/grad, 10–11 = 11z, 12 = 11x). Zdrojem obsahu pro §5–§6 a úlohy jsou mastery v `_solutions/Week_11/`.

**WP:** WP5. **Files:** `Week_11/11_vykon_a_paralelismus.ipynb` (main; master), `Week_11/11_ukoly.ipynb` (tasks; master), `Week_11/workload.py` (moved from Week_12), `Week_11/c/{mat_vec.c, mat_vec.h, pruchod_grafem.c, pruchod_grafem.h, pruchod_grafem_cdef.h}` and `Week_11/tests_11/test_matvec.py` (moved from Week_13; used by `11x`), supplements `Week_11/11x_doplnek_cython_nativni.ipynb` and `Week_11/11y_doplnek_mpi.ipynb` (WP7). **Homework:** project M1 due Sunday W11; DU5 due Sunday W12. **Credits:** ≈ 15 (second agent week).

Compression: v1 W12 (6 notebooks) + W13 (6 notebooks) → one main notebook. Kept in the main flow: honest measurement, scaling, profiling, cost model, hierarchy of fixes, `@njit` + verification, Amdahl + GIL in 2026 + `prange` with a race. Everything else → supplements.

## Learning goals
- Benchmark honestly (`perf_counter`, repeats, min, warm-up, `vvp.bench`), fit a scaling exponent, profile with `cProfile` and `line_profiler`, read a profile.
- Reason with the cost model: Python object overhead, NumPy per-call overhead, scalar indexing of arrays, temporaries and bandwidth, cache and stride, `fastmath`; the hierarchy of fixes (algorithm → library → vectorise → JIT → compile → parallel), "profile first, stop when fast enough".
- Use Numba `@njit` (compile cost, typing errors, what works), verify fast == slow with tolerances; `@njit(parallel=True)` + `prange` with a reduction; detect a race by repeated runs; state Amdahl's law and the GIL situation in 2026 (default vs free-threaded build, threads vs processes vs native parallelism).
- Drive an agent through a profile-justified optimisation with a correctness test as the stopping condition.

## Time plan
| min | segment |
|---|---|
| 0–5 | Úvod (M1 due Sunday; DU5 due W12). |
| 5–30 | §1 Jak měřit (+ ✏️ 1 scaling exponent). |
| 30–55 | §2 Model nákladů (+ ✏️ 2 predict-measure-explain). |
| 55–65 | Přestávka. |
| 65–85 | §3 Numba a případová studie vzdáleností (+ ✏️ 3 `@njit` with verification). |
| 85–105 | §4 Paralelismus: Amdahl, GIL 2026, `prange` a závod (+ 💬 demo profile-reading prompt). Shrnutí. |
| 105–170 | Samostatné úlohy – **task 1 (🤖) first**; 3 DU defences. |
| 170–180 | Závěr: one student's before/after table from task 1; what M2 (W12 block) needs; project weeks format. |

## Main notebook `11_vykon_a_paralelismus.ipynb` (≈ 95 min; runtime ≤ 240 s on 2 cores incl. Numba compilation; ≈ 60 cells)

First cell: `import time, math, os, numpy as np, matplotlib.pyplot as plt; from vvp.bench import bench, scaling, fit_exponent; from numpy.testing import assert_allclose; import numba; from numba import njit, prange; rng = np.random.default_rng(42)`. ⚠️ **Pozor.** cells marked "≈ 20 s" compile or benchmark; run the notebook once before the block.

### 1. Jak měřit (≈ 22 min) — reuse 12a §1–§4 condensed
1. Intuition fails: recap of two surprising timings (B05 loop vs NumPy; B06 `inv` vs `solve`) – 1 cell.
2. Benchmark correctly: `perf_counter`, repeats and `min` (noise is additive), warm-up (JIT, caches), `%timeit -o`, noise on a shared 2-core VM (`%timeit` twice), `bench(f, *args)` demo.
3. Scaling: `scaling(make_args, f, sizes)` over 2^k; log-log plot; `fit_exponent` ≈ 1/2/3 vs theory; crossover points.
4. Profiling: `workload.py` (three hotspots); `cProfile` + `pstats` (`sort_stats("cumulative")`), `%prun`; `line_profiler` (`%lprun -f f f(args)`); what each shows. 🔮 "which hotspot dominates in this printed profile?"
- **✏️ Společně: exponent škálování (7 min)** – stub: time `np.sort`, a Python-loop sum and `A @ B` over sizes; fit exponents; check each within ±0.3 of the expected (1 (n log n ≈ 1.1), 1, 3) – the check tolerances are generous and the cell prints the measured values.

### 2. Model nákladů: proč je to pomalé (≈ 22 min) — reuse 12b condensed
1. Cost of one operation measured live: Python float add ≈ 30–60 ns, `math.sin` ≈ 60 ns, `np.sin` on a scalar ≈ 1 µs (call overhead), `np.sin` on 10⁶ ≈ 5 ns/element; 🧮 rule: NumPy per-call overhead ≈ 1 µs → arrays < ~100 elements lose.
2. Scalar indexing of an ndarray in a loop is slower than a list (boxing) – measured.
3. Temporaries and bandwidth: `y = a*b + c` vs `np.multiply(a, b, out=y); y += c` (measured); ~10 GB/s → 10⁸ floats ≈ 80 ms per pass; when memory-bound, threads do not help (→ §4).
4. Cache and stride: row-wise vs column-wise sum of a large C-order array (measured, 1 cell); naive i-j-k vs i-k-j matmul in Numba (1 cell, 🔮 predict the winner).
5. `fastmath` and SIMD: Numba sum with/without `fastmath=True`; results differ in the last bits (`==` fails, `assert_allclose(rtol=1e-12)` passes) – 🧮 **Numerika.** floating-point addition is not associative; tests must allow it.
6. Hierarchy of fixes (algorithm → library → vectorise → JIT → compile → parallel) + "profile first; stop when fast enough"; 🪤 **AI past.** cargo-cult list (`@njit` on vectorised code → slower; `multiprocessing` for a 1 µs task; untyped Cython) – one measured example (`@njit` on `np.sin(x).sum()`).
- **✏️ Společně: odhadni, změř, vysvětli (8 min)** – prediction dict (winner) for 4 pairs: list vs ndarray scalar-loop sum (10⁵); `sum(a)` vs `np.sum(a)` for n = 10 and 10⁶; `a*b + c` vs `out=` (10⁷); `np.sin` on 1 element × 10⁴ calls vs one call on 10⁴; check compares predictions with measurements; one-line explanation each with the cost-model term.

### 3. Numba a případová studie (≈ 20 min) — reuse 12c §1–§3, §6 and 12e condensed
1. `@njit`: first call compiles (`%time` first vs second), `cache=True`; ⚠️ **Verze.** `nopython=True` is the default since 0.59. What works (loops, arrays, `math`, tuples) and what does not (mixed lists, pandas, most of SciPy); ⚠️ **Záměrná chyba.** a `TypingError` and how to read it; `numba.typed.List` one line.
2. When Numba helps (scalar loops NumPy cannot express: recurrences, early exit, stencils) and when not (already vectorised – measured).
3. Case study distances (12e condensed to 5 cells): pure-Python loop → ndarray loop (slower; boxing) → broadcasting `(n,n,3)` (fast until memory traffic wins; crossover plot) → `scipy.spatial.distance.cdist` (library answer, 1 line) → `@njit` double loop ≈ cdist; takeaway table (lines of code · speed · memory). Every variant `assert_allclose(rtol=1e-10)` to the reference.
- **✏️ Společně: `@njit` s ověřením (8 min)** – stub: a recurrence `x_{k+1} = r x_k (1 − x_k)` for 10⁶ steps (not vectorisable) as a Python loop and `@njit`; check `assert_allclose` and speed-up ≥ 20× (the check prints the measured factor; fails only below 5× to tolerate CI noise).

### 4. Paralelismus na jednom stroji (≈ 20 min) — reuse 13a §1–§3 and 13b condensed
1. Amdahl: `S(p) = 1/((1−f) + f/p)`; plot for f = 0.5, 0.9, 0.99; on 2 cores max 2×; 🔮 "f = 0.9, p = 2 → S = ?" (1.82).
2. What limits: compute-bound vs memory-bound (bandwidth is shared: `np.dot` on 2 threads ≈ same); oversubscription (`threadpoolctl`, `NUMBA_NUM_THREADS`, `os.process_cpu_count()`).
3. GIL in 2026 (one markdown cell): what it protects; `sys._is_gil_enabled()`; free-threaded `python3.14t` exists (not default); ⚠️ models often claim "Python cannot use multiple cores"; three routes: threads (I/O or native code releasing the GIL), processes (CPU-bound Python; `ProcessPoolExecutor` with workers in a module – one captured example), native parallel code (`prange`, OpenMP, MPI → `11y`).
4. `@njit(parallel=True)` + `prange` on the distance loop: `set_num_threads(1)` vs 2 → ≈ 1.7–1.9×; reductions recognised (`s += x[i]`).
5. 🪤 **AI past.** parallelising the `k` loop of matmul with `prange` (`C[i, j] += …`) → wrong results nondeterministically; the test: run 10× vs `A @ B` with `assert_allclose`; parallelise `i` instead. 🧮 reduction order changes the last bits → tolerances, never `==`.
- **💬 Ukázka: čti profil, ne pocity** – Ask, Auto, context = the printed `%lprun` output of `slow_moments` (the task-1 function) pasted as a selection. Prompt: „Tady je výstup line_profiler. Který řádek optimalizovat jako první a proč? Navrhni jednu konkrétní změnu, zatím bez kódu.“ Expected: names the hottest line (the double Python loop) and suggests vectorisation/`cdist`; a weak model suggests `@njit` on everything. Check: measured – apply the suggested change by hand in a prepared cell variant and `bench` it vs the baseline + `assert_allclose`. Fallback: captured answer. Lesson: give the profile, ask for one step, measure. ≈ 1–2 credits.

### Shrnutí
8 bullets. Last line: `Doplňky (nepovinné): 11x_doplnek_cython_nativni.ipynb – Cython, ctypes/cffi, hranice s nativním kódem; 11y_doplnek_mpi.ipynb – MPI s mpi4py, IT4Innovations.`

## Task notebook `11_ukoly.ipynb` (core ≈ 50 min; task 1 first)

| # | Mode | Task | Statement | Diff. | min | Self-check | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 🤖 | Rozpočet 10× s agentem | Provided `slow_moments(points)` (per-point neighbourhood statistics, Python loops, n = 3000). Rules (audit P2-2): (1) measure and profile yourself first (`bench`, `%lprun`), paste the profile into markdown; (2) `fast_moments` lives in `tmp/moments.py`; (3) one agent session (*Local*, Auto, Manual): prompt by the template with the profile attached, **ask for a plan** – the plan must say which profile line each step addresses; stopping condition: `assert_allclose(fast_moments(P), slow_moments(P), rtol=1e-10)` and ≥ 10× on this machine; (4) after each step re-measure; (5) `AI_LOG.md`: plan, what you rejected, numbers before/after, model + cost. If the agent loops twice, finish by hand (vectorise + `cdist`). | hard | 25 | speed-up ≥ 10 and `allclose` | v1 4.1; ≈ 10–15 credits |
| 2 | 🚫 | `fastmath` a tolerance | `@njit` sum with/without `fastmath`; `==` fails, `assert_allclose(rtol=1e-12)` passes; write the correct test. | easy | 6 | asserts | v1 3.2 |
| 3 | 🚫 | Amdahl z měření | From 1- and 2-thread timings of the §4 kernel compute f; predict the 4-core speed-up; what limits f. | easy | 7 | f in (0.8, 1.0]; prediction consistent | v1 13 lab 1.1 |
| 4 | 🤝 | `prange` matmul | Parallelise over i, over j, over k; test each 10× against `A @ B`; which races and why; efficiency table. | medium | 12 | i/j allclose; k flagged (warning, not failure, if it happens to pass) | v1 13 lab 1.2 |
| **Navíc** | | | | | | | |
| 5 | 🤝 | Prvočísla: najdi to | Profile `primes_test` → the scalar `np.sqrt` in the loop; replace; measure; `@njit` both; why the sieve gains less. | medium | home | vs sieve; speed-up ≥ 3× | v1 1.3 |
| 6 | 🤝 | Difuze se `@stencil` | 2-D explicit diffusion; stability `δt ≤ h²/(4λ)`; predict blow-up at 1.1× the limit; mass conserved for stable δt (B09 🧮). | medium | home | mass to 1e-10; NaN/overflow when unstable | v1 2.2 |
| 7 | 🤝 | Knihovna nejdřív | Replace your task-1 core with `cdist`/`KDTree` and compare. | medium | home | allclose | v1 4.2 |
| 8 | 🤝 | Monte Carlo π s procesy | `ProcessPoolExecutor`, module worker, per-worker `default_rng(seed + i)`; speed-up on 2 cores; error ∝ 1/√N. | medium | home | |π̂ − π| < 3σ; exponent ≈ −0.5 | v1 13 lab 1.3 |
| 9 | 🚫 | Kargo-kult | Three "optimised" snippets (`@njit` on `np.sin(x).sum()`; `Pool` for 1000 calls of a 1 µs function; untyped Cython via `11x`) measured vs baseline; reject with a table. | easy | home | each ≥ 0.8× baseline | v1 3.1 |
| **Výzva** | | | | | | | |
| 10 | 🤝 | Agent píše lepidlo (`11x`) | Let the agent generate a cffi API-mode wrapper for `c/mat_vec.c` with input validation; review against the boundary checklist; `tests_11/test_matvec.py` must pass; log. (Counts as the week's agent session if task 1 was done by hand.) | medium | home | tests pass | v1 13 lab 4.1 |

"Co dál": project M1 by Sunday; W12 = project work + stand-ups (bring tests + CI); DU5 due Sunday W12; the performance part of the project uses `bench`, a profile and one measured optimisation with a verification test.

## Homework
None new (project M1, DU5).

## Doplňky (WP7; no masters)
- `11x_doplnek_cython_nativni.ipynb` (runtime ≤ 120 s; `%%cython` cells ≤ 30 s each): 12d (Cython: `-a` annotation, memoryviews, directives, `cythonize -i`, "BLAS wins", `cdef extern` wrapper) + 13d (ABI, `gcc -shared`, `ctypes` with `ndpointer` and the unsafe raw-pointer 🪤, `cffi` ABI mode with `from_buffer` and the `cdef`-clean header, binding map in one cell, the boundary checklist) + `c/` sources + `tests_11/test_matvec.py`.
- `11y_doplnek_mpi.ipynb` (runtime guard `shutil.which("mpirun")`; `!mpirun --oversubscribe -n 4 {sys.executable} tmp/…`): 13c (model, hello, trapezoid with `allreduce`, `Scatterv/Gatherv`, deadlock described, IT4Innovations Slurm sample).

## v1 → v2 mapping and deletions
12a §1–4 → §1 (§5–6 dropped/one line); 12b → §2; 12c §1–3, §6 → §3 (§4–5 → one line each); 12e → §3 case study (condensed); 13a §1–3, §6 + 13b §1–3 → §4 (13a §4–5 → one captured example; 13b §4–5 → one line); 12d + 13d → `11x`; 13c → `11y`; 12f, 13x_* → dropped (12f's lesson is one sentence in §2.6). Labs: 12 lab 1.1 → ✏️ 2; 1.2 → dropped (DU1 duplicate); 1.3 → 5; 2.1 → §2 cell + 4; 2.2 → 6; 2.3–2.4 → dropped; 3.1 → 9; 3.2 → 2; 4.1 → 1; 4.2 → 7; 5 → dropped; 13 lab 1.1 → 3; 1.2 → 4; 1.3 → 8; 1.4–1.5, 2.x, 3.x → dropped or `11x`/`11y` text; 4.1 → 10; 4.2, 5 → dropped. Move `Week_12/workload.py`, `Week_13/c/`, `Week_13/tests_13/` → `Week_11/`. Delete everything else in `Week_12/`, `Week_13/` and their masters; WP0 writes `Week_12/README.md`, `Week_13/README.md`.

## Copilot credit estimate
Teacher: 1 Ask turn ≈ 1–2. Students: task 1 ≈ 10–15 (one session), explanations ≈ 1 → ≈ 15. Students out of credits: task 1 by hand with the written plan; the 🤖 requirement is then met in the project weeks.

## Stav po implementaci (review v2, listopad 2026)

- Distance-scaling graph dropped (ratio does not grow with n); §4 prints the number of **physical cores** and states both cases (2 physical cores vs 2 vCPU of one core, S(2) ≈ 1).
- Agent task 1 writes `moments.py` in the week folder (not `tmp/`, which is gitignored in the student template); task 10 (Výzva) is 🤖 and keeps `AI_LOG.md`.
