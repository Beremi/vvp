# Week 12 — Výkon: měření, model nákladů, Numba, Cython

**Work package:** WP7. **AI mode:** 🤝 (predict-measure-explain items 🚫 for the prediction part).
**Prerequisites:** W5–W6 (memory model, vectorisation), W9 (CSR, csgraph), W10 (tests, modules, uv), W3 (`%timeit`). **Lecture:** 12a (25 min), 12b (25 min), 12c (20 min), 12d (10 min), 12e walked through (10 min); 12f is self-study/lab. **Lab:** `12_cviceni.ipynb`. **Homework:** project (performance part starts now).

## Learning goals
- Benchmark honestly (`perf_counter`, repeats, min, warm-up/JIT, noise on 2 cores, `vvp.bench`), fit a scaling exponent, profile with `cProfile`/`line_profiler`/`scalene`, interpret a profile.
- Reason with a cost model: Python object overhead, NumPy call overhead, scalar indexing of arrays, temporaries and memory bandwidth, cache/blocking, SIMD and `fastmath` (and its effect on results), compute- vs memory-bound; the hierarchy of fixes (algorithm → library → vectorise → JIT → compile → parallel).
- Use Numba (`@njit`, compile cost, `cache`, typing errors, typed containers, `@vectorize`, `@stencil`, `fastmath`) and Cython briefly (memoryviews, `-a` annotation, `cythonize`, wrapping C); know when they do not help.
- Verify that optimised code is still correct (`assert_allclose`, tolerance changes under `fastmath`/reordering).

## Reuse / fix notes
- `11a` dropped. `11b`: keep the three-hotspot workload (write `workload.py` **once**), `cProfile`/`pstats`/`%prun`/`line_profiler`/`scalene`; add methodology and "interpret this" questions; `{sys.executable} -m scalene`.
- `11c` numexpr → 2 cells inside 12b (temporaries); seeded rng.
- `11d`: `@njit`; **fix** the first-call timing (show compile vs second call); add `vectorize`, typed lists, typing errors, `fastmath`, `cache`.
- `11e`: memoryviews, `%%cython -a`, `cythonize -i`, pure-Python mode; **state** the "BLAS wins" lesson; wrap-a-C-function section absorbed from 13d (no `importlib.reload` of extensions).
- `11f` → 12e: keep the progression; **fix** the np2/np3 contradiction (explain the crossover: n×n×3 temporary), the "NumPy inside loops" explanation (scalar boxing), add `pdist/cdist`, `vvp.bench`, explicit `plt.subplots`.
- `11g` → 12f: trim (one drawing via networkx; one bench helper; fix the print/legend mismatch; typed.List instead of reflected list; add `csgraph.breadth_first_order`; explain why the hand-built CSR in Python loops is slower).
- `11_ukoly`: keep π-Decimal profiling and primes (`np.sqrt` scalar call found by profiling); **fix** the diffusion formula (`λ·δt/h²`, parentheses) and numbering; `12_ukoly` matmul loop-order/blocking moves here (with a correctness test).

---

## `12a_benchmarking_a_profilovani.ipynb` — „Jak měřit: benchmark a profil“ (~36 cells; runtime < 40 s)

1. **Proč měřit** — intuition fails (the W2-W6 timings); "measure → change → measure".
2. **Benchmark správně** — `time.perf_counter`; repeats and `min` (not mean; why: noise is additive); warm-up (JIT, caches, lazy imports); `timeit` module and `%timeit -o` (`.best`, `.average`); noise on a shared 2-core VM (`%timeit` twice → different numbers; report ranges); same sizes, same dtypes, isolate the measured part; `vvp.bench.bench` demo.
3. **Škálování** — `vvp.bench.scaling` over sizes 2^k; log-log plot; `fit_exponent` ≈ 1 (linear), 2 (quadratic), 3 (matmul naive) — compare with theory; crossover points.
4. **Profilování** — `workload.py` (three hotspots: a pure-Python loop, a NumPy transcendental, a big `np.repeat(...).copy()`); `cProfile.run` → `pstats` (`sort_stats("cumulative")`, `print_stats(10)`), `%prun`; `line_profiler` (`%load_ext line_profiler`, `%lprun -f f f(args)`); `scalene` run from the notebook (`!{sys.executable} -m scalene --cli --html --outfile tmp/profile.html tmp/run_workload.py` + captured screenshot description); what each shows (function level / line level / Python vs native vs memory). "Interpret this profile" 🔮 items: which hotspot dominates, which tool shows the memory one.
5. **Paměť** — `tracemalloc` snapshot one cell; `nbytes` arithmetic; `py-spy` mention (attach to a running process).
6. Shrnutí / Ověř se.

## `12b_model_nakladu.ipynb` — „Model nákladů: proč je to pomalé“ (~34 cells; runtime < 60 s)

1. **Cena jedné operace** — Python `a + b` on floats ≈ 30–60 ns (boxing, dispatch), `math.sin` ≈ 60 ns, `np.sin` on a scalar ≈ 1 µs (call overhead!), `np.sin` on 10⁶ elements ≈ 5 ns/element; table measured live with `bench`; 🧮 rule: NumPy per-call overhead ~1 µs → arrays < ~100 elements are slower than Python.
2. **Skalární indexování pole je pomalé** — `for i in range(n): s += a[i]` (ndarray) vs list; boxing to NumPy scalars; the 12e lesson in advance.
3. **Dočasná pole a paměťová propustnost** — `y = a*b + c` creates temporaries; bandwidth ~ 10 GB/s → 10⁸ floats ≈ 80 ms per pass; `np.multiply(a, b, out=y); y += c` halves traffic (measured); `numexpr.evaluate("a*b + c")` (2 cells: fusion + blocks; it loses on tiny expressions); when memory-bound, parallel threads don't help (W13).
4. **Cache a blokování** — matmul in Numba: naive i-j-k vs i-k-j (contiguous inner loop) vs blocked; timing table n=512; why (cache lines, stride); 🔮 predict which order wins.
5. **SIMD a `fastmath`** — `np.sum` vs a Numba loop with/without `fastmath=True` (reassociation enables vectorisation); results differ in the last bits (`assert_allclose` with rtol 1e-12 passes, `==` fails) — 🧮 floating-point addition is not associative; tolerance in tests must allow it.
6. **Compute-bound vs memory-bound** — arithmetic intensity (flops/byte); dot product (memory-bound) vs pairwise distances (compute-bound); roofline sketch (ASCII); why `np.dot` ≈ bandwidth limit on 2 cores.
7. **Hierarchie zásahů** — (1) algorithm & data structure (12f), (2) existing library (`scipy.spatial.distance.pdist`, BLAS, `csgraph`), (3) vectorise, (4) JIT (Numba), (5) compile (Cython/C), (6) parallel — with the rule "profile first; stop when fast enough"; 🪤 AI past: cargo-cult list (`@njit` on vectorised code → slower; `multiprocessing` for a 1 ms task; untyped Cython).
8. Shrnutí / Ověř se.

## `12c_numba.ipynb` — „Numba: JIT pro smyčky“ (~34 cells; runtime < 60 s incl. compilation)

1. `@njit` (= `@jit(nopython=True)`; 🕰️ `nopython=True` is the default since 0.59; object mode is gone); first call compiles (`%time` first vs second call — the old notebook showed only the first and "Numba looked slower"); eager signature `@njit("float64(float64[:])")`; `cache=True`.
2. What works: loops, NumPy arrays and many ufuncs, tuples, `math`; what does not: lists of mixed types, pandas, arbitrary objects, most of `scipy`; **reading a typing error** (💥 `TypingError` on a function that appends to a list a string and an int; and on a dict argument) — the #1 pain point; `numba.typed.List/Dict`; reflected lists deprecated (12f uses typed lists).
3. When Numba helps: scalar loops that NumPy can't express (recurrences, early exit, stencils); when not: already vectorised code (measure: `@njit` on `np.sin(x).sum()` ≈ same or slower); Numba prefers loops over broadcasting (12e).
4. `@vectorize([float64(float64)])` → a real ufunc (broadcasting, `out=`); `@guvectorize` one example (row-wise norm); `@stencil` for finite differences (border semantics: zero-filled by default; `cval`), used in the lab diffusion task.
5. `fastmath=True` (what it permits; NaN assumptions), `parallel=True` preview (W13), `boundscheck` default off (silent UB — test with `boundscheck=True` while developing).
6. Verification of JIT code: the reference pure-Python/NumPy version stays in the module; tests run both (`assert_allclose`).
7. Shrnutí / Ověř se.

## `12d_cython_strucne.ipynb` — „Cython stručně“ (~20 cells; `%load_ext cython`; cells with `%%cython` ≤ 30 s compile each; tag the heaviest `skip-execution` only if > 60 s)

1. What Cython is (Python → C → extension); when (existing C, tight loops with complex control, releasing the GIL).
2. `%%cython -a` annotation: the yellow-lines demo on an untyped loop vs typed (`cdef Py_ssize_t i`, `double[::1] a` memoryview); `cpdef`; directives `boundscheck(False)`, `wraparound(False)`, `cdivision(True)`.
3. Pure-Python mode: `import cython; i: cython.Py_ssize_t` annotations in a `.py` file (link to W10 type hints).
4. Build outside notebooks: `cythonize -i tmp/fast.pyx`; `pyproject.toml` with setuptools/`meson-python` (text); 🕰️ `python setup.py build_ext` is deprecated.
5. **BLAS vyhrává**: `my_dot`/`my_norm` in Cython vs `np.dot`/`np.linalg.norm` → 5–10× slower without `-ffast-math`/SIMD; the lesson stated explicitly: Cython is for loops NumPy can't express, not for re-implementing BLAS.
6. **Zavolání existující C funkce**: `cdef extern from "mat_vec.h": void mat_vec(const double*, const double*, double*, size_t, size_t)`; wrapper with shape checks; `&a[0, 0]` from a memoryview; (the full native-code story is in 13d).
7. Shrnutí.

## `12e_pripadova_studie_vzdalenosti.ipynb` — „Případová studie: matice vzdáleností“ (≤ 240 s; condensed 11f)

Progression with `bench` and `assert_allclose` after every step: (1) pure-Python double loop over lists; `%lprun` → where the time goes; (2) symmetry halves the work; (3) the same loop over an ndarray is **slower** (scalar boxing) — measured; (4) partial vectorisation (row at a time); (5) full broadcasting `(n,n,3)` temporary — fastest for n ≲ 200, then the memory traffic wins and (4) overtakes: **the crossover explained** (plot both); (6) the `|x|²+|y|²−2x·y` trick via `@` (fast, cancellation for close points — 🧮 show a negative squared distance clipped); (7) `scipy.spatial.distance.pdist/cdist` — the library answer, 1 line, ≈ fastest; (8) `@njit` double loop ≈ cdist; Numba on the broadcasting version is slower (say why); (9) Cython typed loop; scaling plot n = 2^5…2^11 for all; takeaway table (lines of code vs speed vs memory). Verification: all variants `assert_allclose(rtol=1e-10)` to the pure-Python reference (except the `@`-trick: rtol 1e-6, explained).

## `12f_pripadova_studie_graf.ipynb` — „Případová studie: dosažitelnost v grafu“ (≤ 240 s; trimmed 11g; self-study)

Reachability in ≤ k steps from a start vertex: random graph (`rng`, n vertices, m edges), one networkx drawing (small n). Versions: (1) naive edge-list scan per step; `%lprun`; (2) frontier set + adjacency lists (dict of sets) — algorithmic change: ~1000× faster; (3) CSR built by hand (`indptr`, `indices`) with Python loops over NumPy scalars → **slower** than (2) (explain: boxing) ; (4) `@njit` on the CSR version → ~100× faster than (2); (5) `scipy.sparse` boolean matvec `A @ frontier` k times; (6) `csgraph.breadth_first_order` / `shortest_path(limit=k)`; typed.List for the adjacency version. Benchmarks in two parameters (k and n) with a single helper; scaling plot; takeaway: representation + algorithm dominate; JIT only afterwards.

---

## `12_cviceni.ipynb` — „Cvičení 12: měř, modeluj, zrychli“

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Odhadni, změř, vysvětli (6) | For each pair predict the faster one and the factor, then `bench`: (a) list vs ndarray scalar loop sum (n=10⁵); (b) `sum(a)` vs `np.sum(a)` for n=10 and 10⁶; (c) `x**2` vs `x*x` on 10⁶; (d) `a*b + c` vs `out=` version (10⁷); (e) float32 vs float64 `np.sum` (10⁷); (f) `np.sin` on 1 element ×10⁴ calls vs one call on 10⁴. Markdown explanation for each with the cost-model term. | medium | 🚫 (predict) / 🤝 (explain) | prediction dict (winner) check; factor within 3× of measured counts |
| 1.2 ⭐ Profil π v `Decimal` | Keep the Decimal π code (Archimedes vs Newton, eps = 1e-1…1e-100); `%lprun` both; which lines dominate and why; benchmark vs digits on log-log; fit exponent. | medium | 🤝 | asserts: both results within eps; exponent recorded |
| 1.3 ⭐ Prvočísla: najdi to | Profile `primes_test` → the `np.sqrt` scalar call inside the loop; replace with `math.isqrt`/`p*p > i`; measure the gain; `@njit` both functions; explain why the sieve gains less (already array ops). | medium | 🤝 | `assert_array_equal` vs sieve; speedup ≥ 3× recorded |
| 2.1 ⭐ Matmul v Numbě | Naive `matmul(A, B)` i-j-k, i-k-j, blocked (block 64); predict the order, measure n = 256, 512; compare with `A @ B` (BLAS) and explain the gap. | medium | 🚫/🤝 | `assert_allclose` vs `@` (rtol 1e-10); timing table printed |
| 2.2 ⭐ Difuze se `@stencil` | 2-D explicit diffusion `u += λδt/h² Σ(u_nb − u)`; stability `δt ≤ h²/(4λ)`; **predict** what happens at 1.1× the limit (blow-up), verify; invariant: total mass constant (Neumann via padding/`cval` handled — state the boundary choice); snapshots. | medium | 🤝 | assert mass conserved to 1e-10 for stable δt; assert `np.isnan`/overflow for unstable |
| 2.3 ➕ `@vectorize` | Make a ufunc for a smooth piecewise function; compare with `np.where` version. | easy | 🤝 | `assert_allclose` |
| 2.4 ➕ Typing error | Provoke and fix a `TypingError` (mixed-type list) with `typed.List`. | easy | 🤝 | runs |
| 3.1 ⭐ 🪤 Kargo-kult | Three "optimised" assistant snippets: `@njit` on `np.sin(x).sum()`; `multiprocessing.Pool` for 1000 calls of a 1 µs function; Cython without types. Measure each vs baseline; reject with evidence in a table. | easy | 🤝 | asserts: each "optimisation" ≥ 0.8× baseline (not faster) |
| 3.2 ⭐ `fastmath` a tolerance | `@njit` sum with/without `fastmath`; `==` fails, `assert_allclose(rtol=1e-12)` passes; write the correct test. | easy | 🚫 | asserts |
| 4.1 ⭐ Rozpočet 10× | Provided slow function (`slow_moments(points)` computing per-point neighbourhood statistics with Python loops, n=3000): make it ≥ 10× faster on the Codespace while `assert_allclose(rtol=1e-10)` holds vs the original; **justify each step with a profile** (markdown + screenshots/text); AI allowed with log. | hard | 🤝 | assert speedup ≥ 10 and allclose |
| 4.2 ➕ Knihovna nejdřív | Replace your 4.1 solution's core with `cdist`/`KDTree` (`scipy.spatial`) and compare. | medium | 🤝 | allclose |
| 5 🏆 Škálování grafu | From 12f: fit exponents for versions (2), (4), (5) vs n; which is asymptotically best and why. | hard | 🤝 | exponents within ±0.3 of expected |

Teacher notes: masters in `_solutions/Week_12/`; `Week_12/workload.py` (three hotspots) and `Week_12/tmp/run_workload.py` written by the notebook; `slow_moments` reference in the public lab with the solution in the master (vectorised + `cdist`/`KDTree`, ≈ 50×).

**Data files:** none (graphs/points generated with `rng`).
