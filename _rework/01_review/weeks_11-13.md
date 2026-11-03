# Review: Weeks 11–13 (performance, parallelism, linking C) + `.devcontainer/`

Reviewer scope: `Week_11/*`, `Week_12/*`, `Week_13/*` (incl. `pruchod_grafem.c/.h`), `.devcontainer/*`.
Method: every notebook read in full (markdown + code). In addition, **copies of all notebooks were executed** in a scratch directory with the repo's `.venv` (Python 3.14.7, NumPy 2.5.4, Numba 0.68.1, Cython 3.3.1, numexpr 2.14.2, mpi4py 4.1.2, cffi 2.1.1, OpenMPI 5.0.11). Each run was pinned to 2 CPU cores (`taskset`) to approximate a 2-core Codespace. The repository itself was not modified. Timings quoted below come from those runs. They are indicative only, because several runs shared the machine at once.

---

## 0. Executive summary

- **Overall quality is good, and the material is recent.** Everything targets Python 3.14, and the notebooks are consistently structured in Czech. All 21 lecture notebooks executed without errors apart from expected ones such as `NotImplementedError` placeholders. The strongest assets are the two "model problem" notebooks, **11f (pairwise distances)** and **11g (graph reachability)**. They teach *algorithm first, then representation, then vectorize, then JIT*, use a correctness check at every step, and run scaling plots. Keep them.
- **No notebook stores outputs.** Students never see expected numbers. For performance lectures this matters, because the "lesson" depends on what the hardware does.
- **Several demos tell the wrong story, especially on 2 cores:**
  - 12d: the Numba `nogil` threading demo is meaningless. LLVM folds `core()` to a constant (≈1 µs after compilation), so "2 threads" looks ~300× faster than "1 thread". The 1-thread `%time` also includes JIT compilation.
  - 11d: the first `%time` of `numba.jit(my_dot_python)` includes compilation. In our run Numba came out **slower** than pure Python (247 ms vs 144 ms), and this is never explained.
  - 12b/12c: the parallel examples (dot product, norm) are **memory-bound**. With 2 cores, the parallel Numba/Cython versions barely beat, or lose to, NumPy/BLAS. Serial Cython norm was 2.5 ms vs NumPy 0.6 ms, because without `-ffast-math` the reduction does not vectorise. None of this is explained.
- **Real code bugs and factual errors:**
  - 12c `with nogil, parallel()` block: the code silently **drops data** if OpenMP grants fewer threads than requested. Verified: with `OMP_THREAD_LIMIT=2` and `num_threads=4` it returned 707.1 instead of 1000.0.
  - 12f: `os.cpu_count()` combined with `numba.set_num_threads` raises `ValueError` whenever CPU affinity or cgroups limit the process. Verified under `taskset`.
  - 13e: misstates what `m_size = -1` means, and uses the private `_import_array()`.
  - 13d: `importlib.reload()` of a C extension is a no-op.
  - 13_ukoly: the cffi task title says "signature read from `.h`", but cffi **cannot parse** `pruchod_grafem.h` (`#ifndef`/`#include` → `CDefError`). Verified.
  - 11_ukoly: the diffusion formula is dimensionally wrong (λ/δt instead of λ·δt/h²).
- **Outdated practices:**
  - `python setup.py build_ext --inplace` everywhere; no `cythonize -i`, no pyproject/meson-python/scikit-build-core.
  - Old `np.ndarray[...]` buffer syntax instead of typed memoryviews; no `cython -a` annotation.
  - `nopython=True` (the default since Numba 0.59) instead of `@njit`.
  - GIL discussion with **no mention of free-threaded CPython** (PEP 703/779), subinterpreters (PEP 734, `concurrent.interpreters` in 3.14) or `concurrent.futures`.
  - No pybind11/nanobind/f2py, no GPU/JAX/array-API.
- **Codespaces risks:**
  - `mpirun -n 4` on a 2-core Codespace running as root will very likely fail. OpenMPI refuses root without `--allow-run-as-root` and refuses oversubscription without `--oversubscribe`. The devcontainer sets neither a non-root user nor `OMPI_*` env vars. This could not be reproduced locally (non-root, 64-core host); verify in a fresh Codespace.
  - Week 12 demos can show at most ~2× speedup.
  - Requirements are unpinned.
- **AI-era assessment:** every exercise in these three weeks would be solved **outright** by a current assistant. Exercises are open-ended "implement and time it" tasks with no prediction or interpretation component and (except 13_ukoly) no automated check. What still teaches something is *interpreting* profiles and scaling plots, *explaining* why a speedup is what it is, and *verifying* correctness of generated low-level code.
- **Weight:** 3/13 weeks (~23 %) on performance/parallel/C-linking is too much for applied-math students in its current breadth (10 tools, each shallow). Recommendation: **2 weeks**, built around a cost model and measurement methodology, with C-linking compressed to ~½ lecture plus an optional notebook (details in §5).

---

## 1. Week 11: profiling, NumExpr, Numba, Cython, model problems

### 1.1 Per-notebook table

| Notebook | Cells (md/code) | Topics in order | Depth | Style |
|---|---|---|---|---|
| `11a_venv_a_prostredi` | 7 (5/2) | why venv, create/activate, register kernel, print versions of line_profiler/numexpr/numba/Cython/scalene/snakeviz | superficial | instructions + 1 check cell |
| `11b_profilovani` | 23 (13/10) | profiling vs benchmarking; synthetic workload (`code_setup`); `cProfile.run` → `.prof`; snakeviz (comment only); `pstats`; `%prun`; `line_profiler` API (`LineProfiler.runcall`); `scalene run` + `scalene view --standalone` | solid | explanation + runnable examples |
| `11c_numexpr` | 15 (3/12) | motivation (temporaries); `a*b`; `exp(sin+cos)` with `allclose`; 14-term polynomial | superficial | almost only `%timeit` cells |
| `11d_numba` | 17 (4/13) | `jit` parameters (nopython, signature, parallel, fastmath, cache); dot product Python vs `jit` vs eager-signature jit; `@stencil`; stencil inside `@jit` | superficial–solid | examples, little text |
| `11e_cython` | 34 (15/19) | compiler prerequisites; hello `.pyx` + `setup.py` + `build_ext --inplace`; `cdef/cpdef`, `cimport numpy`, boundscheck/wraparound; `my_dot`/`my_norm` via `Extension(...)`; timing vs `np.dot`/`np.linalg.norm`; `%%cython` magic; "what next" | solid | explanation + examples |
| `11f_ukazka_body` | 59 (20/39) | N-body pairwise distances: pure Python → `%lprun` → symmetry → NumPy with loops (slower!) → partial vectorization → full broadcasting → scaling plot → Numba on both NumPy variants → Cython → final comparison | **deep** | worked case study, correctness check at every step |
| `11g_ukazka_graf` | 73 (31/42) | graph reachability in ≤ n steps: random graph; networkx + graphviz drawing; naive edge scan → `%lprun` → frontier + edge deletion → adjacency lists → CSR built by hand in NumPy → Numba on NumPy and on list/set versions → SciPy sparse CSR mat-vec → scaling benchmarks vs steps and vs graph size | **deep** | worked case study |
| `11_ukoly` | 11 (4/7) | see §1.3 | — | open tasks |

Measured runtime on 2 pinned cores: 11g ≈ 170 s (the largest benchmark goes up to 2^17 vertices with an O(n²) generator), 11e ≈ 70 s (compilation), 11f ≈ 45 s, the others < 25 s. This is acceptable for Codespaces.

### 1.2 Findings per notebook

**11a_venv_a_prostredi**
- Duplicates `Week_10/10d_venv.ipynb` and the README "Rychlý start". In Codespaces, `setup-venv.sh` already does everything shown. → **Drop**: move the version-check cell into 11b or a `00_env_check` notebook.

**11b_profilovani** (keep, rework)
- Valuable:
  - It states the *profile → change → benchmark* loop explicitly.
  - The workload is designed to contain three different kinds of hotspot: a pure-Python loop, NumPy transcendental functions, and a memory copy via `np.repeat(...).copy()`. Scalene distinguishes all three, and the final markdown tells students what to look for. Good design.
- Problems:
  - `%time`/`%timeit`/`%prun` were already taught in `Week_03/03c` and practised in `03_ukoly`. Benchmarking methodology itself (warm-up, repeats, `perf_counter`, min vs mean, noise, scaling plots) is **never taught**, even though the title says "a benchmarking". Later notebooks use single-shot `time.time()` (11f, 11g) or `min` of 3–5 runs (12c, 12f), with no consistency.
  - The `code_setup` workload is pasted twice (cell 3 and the `%%writefile` in cell 19). Write the file once and import it.
  - `!scalene` relies on the kernel's `PATH` containing `.venv/bin`. 13d/13e work around this explicitly; 11b does not. Prefer `{sys.executable} -m scalene`.
  - Missing: sampling profilers (`py-spy`, which attaches to running processes); Python 3.12's `-X perf` support; Python 3.15's new `profiling` package with a sampling profiler (PEP 799, check final status); memory profiling beyond one scalene run (`tracemalloc`).
  - Nothing in the notebook asks the student to *interpret* the output, so there is no question or prediction step.

**11c_numexpr** (shrink or drop)
- The heading "1.1 Jednoduchý výraz" is misplaced: it precedes the `exp(sin+cos)` example. The truly simple `a*b` example has no heading.
- In our run `ne.evaluate("a*b")` was *slower* than NumPy (334 vs 265 µs), `exp(sin+cos)` ~1.9× faster, and the polynomial ~8× faster. The 8× comes mostly from numexpr expanding integer powers, not just from "fewer temporaries"; the text implies the latter.
- Uses legacy `np.random.random`, while 11b uses `default_rng`.
- Missing: *why* it is faster (cache-sized blocks, no temporaries, multithreading via `ne.set_num_threads`); that `pandas.eval/query` uses numexpr (link to 09g); when it doesn't help.
- Verdict: as a stand-alone notebook it is too thin. Fold it into a "memory traffic / temporaries" section of a cost-model lecture (in-place ops `out=`, numexpr, fusion via Numba), or drop it.

**11d_numba** (rework)
- **Pedagogical bug:** `%time c = my_dot_numba(a, b)` is the first call, so it includes JIT compilation. In our run the Numba version took 247 ms vs 144 ms for pure Python, so the student's first impression is "Numba is slower". The eager-signature version (`my_dot_numba2`) compiles at decoration time and then appears ~150× faster. The notebook does not explain this difference. 11f does mention compile-on-first-call; 11d should, and should show a second call.
- **Outdated:** the text presents `nopython=True` as an option to "avoid falling back to object mode". Since Numba 0.59, `@jit` *is* nopython by default and object-mode fallback was removed. The idiom is `@njit`. The keyword `signature_or_function=` is unusual; normally the signature is passed positionally.
- `parallel=True` and `cache=True` are listed but never demonstrated (parallel comes in 12b).
- The stencil example pads with zeros, but `@stencil` already zero-fills borders by default, so the padding is redundant and that is not explained.
- Missing:
  - `@vectorize` / `@guvectorize`: making ufuncs is very relevant for applied maths.
  - `numba.typed.List/Dict`, and the reflected-list deprecation. 11g silently JITs a function taking a Python `list` of tuples.
  - Reading Numba typing errors, which is the #1 practical pain point.
  - `fastmath` semantics (reassociation, NaN assumptions).
  - Supported-features caveats.
  - GPU: `numba.cuda` has moved to the separate `numba-cuda` package.
- Free-threaded CPython: Numba's support for `3.14t` should be checked before any switch to a free-threaded image.

**11e_cython** (rework)
- Valuable: the full manual build cycle (`.pyx` → C → `.so` → import); `cdef/cpdef`; directives; `%%cython`.
- Outdated or problematic:
  - `python setup.py build_ext --inplace`: invoking setup.py directly has been deprecated by setuptools for years. For quick builds `cythonize -i file.pyx` is the one-liner; for packages use `pyproject.toml` with setuptools, **meson-python** or **scikit-build-core**. Week 10e also teaches `setup.py`, so this should be fixed course-wide.
  - Uses old buffer syntax `np.ndarray[np.float64_t, ndim=1]` plus `cimport numpy`. The recommended Cython 3 style is **typed memoryviews** (`double[::1] a`). They need no NumPy C headers and are faster to compile.
  - **Pure-Python mode** (`cython.double` annotations in `.py` files) is a natural link to Week 10 type hints and is not mentioned.
  - `cdef int n = a.shape[0]` and `cdef int i` overflow for arrays longer than 2³¹ elements; `Py_ssize_t` is idiomatic.
  - Two different `%load_ext` spellings across notebooks (`Cython` here, `cython` in 12c/12f). Both work, but pick one.
- **Missing the single most useful Cython teaching tool:** `%%cython -a` / `cython -a` annotation (the yellow lines showing Python interaction). Without it students cannot see *why* typing helps.
- Results are not discussed. In our run `my_dot` took 1.27 ms vs `np.dot` 0.21 ms, and `my_norm` 1.25 ms vs `np.linalg.norm` 0.10 ms, so the hand-written Cython is 6–12× **slower** than BLAS. That is a valuable lesson ("you will not beat BLAS; Cython is for loops NumPy can't express"), but the notebook leaves it unsaid.

**11f_ukazka_body** (keep: flagship)
- Valuable:
  - The progression algorithm (symmetry) → data structure → vectorization → JIT → AOT compilation, with `np.allclose` checks and log-log scaling plots.
  - The surprising result that "NumPy arrays inside Python loops are slower than lists".
  - The result that Numba prefers the *loop* version over the vectorised one.
- Problems and inconsistencies:
  - Cell 36 says the broadcasting version `dist_np3` "is the fastest". Cell 39 then says "the best pure NumPy variant so far is `dist_np2`". The benchmark actually shows a crossover: in our run np3 wins up to n≈128 and np2 wins from n≈256, because of the n×n×3 temporary. That is a perfect cost-model lesson (memory traffic of temporaries), but it is not drawn out.
  - The reason given for the slow `dist_np1` ("we still call NumPy operations inside Python loops") is imprecise. The cost is scalar indexing of ndarrays, which boxes each element into a NumPy scalar.
  - **Missing the obvious library answer:** `scipy.spatial.distance.pdist`/`cdist` (≈1.7 ms for n=1000 in our run, on par with the compiled versions, with zero effort). In the AI era, "first check whether SciPy already does it" is *the* lesson.
  - Benchmarks use single-shot `time.time()`. A shared `bench()` helper with `perf_counter` and repeats would make the plots reliable.
  - The unneeded `from mpl_toolkits.mplot3d import Axes3D` import is harmless. Plots have no `plt.figure()`, so they only work because the inline backend closes figures after each cell. With a non-inline backend, `plt.loglog` fails on the leftover `Axes3D`; we saw this when executing headless with `Agg`.

**11g_ukazka_graf** (keep: flagship, trim)
- Valuable:
  - Shows that **algorithmic/representation changes** (edge list → adjacency list → CSR) dominate: naive version 1.58 s, adjacency lists 0.87 ms.
  - Shows when Numba helps (CSR-in-NumPy: 6.7 ms → 51 µs) and when it doesn't or can't (`v3` with nested lists).
  - Links back to Week 8 sparse matrices; scaling in two parameters.
- Problems:
  - The text after the hand-built CSR NumPy version says it "brought no fundamental improvement". It is actually ~8× *slower* than `v3`, because it runs Python loops over NumPy scalars, the same lesson as 11f. Make that explicit.
  - `reachable_in_n_steps_v2` is JIT-compiled while taking a reflected Python list of tuples. It works (compile 2.2 s) but relies on reflected lists, which Numba has deprecated. Teach `typed.List` or pass arrays.
  - Missing library option `scipy.sparse.csgraph.breadth_first_order`, and `networkx` BFS is not timed either.
  - In the benchmark cell (1.12.1) the `print` omits `times_v3`, so console output and legend don't match. The benchmark cells are 4× copy-paste of the same timing loop; a helper function would halve the notebook.
  - Graphviz drawing needs the `dot` binary (installed in the Dockerfile; fails on bare local installs). Drawing with both networkx and graphviz is redundant.
  - At 73 cells it is too long for a lecture slot together with 11b–11e.

### 1.3 `11_ukoly` exercises

| # | Task (one line) | Difficulty | Check | AI solves outright? | Still teaches with AI? |
|---|---|---|---|---|---|
| 1.1 | `line_profiler` on Decimal π algorithms (Archimedes, Newton) at eps=1e-100, then benchmark for eps=1e-1…1e-100, log-log plot | easy–medium | none (visual) | trivial | Only if students must *interpret*: which lines dominate, how cost scales with digits, why. Currently not asked. |
| 1.2 | Same for `eratosthenes_sieve` vs `primes_test`, n=10…10⁶ | easy | none | trivial | Hidden gem: `primes_test` calls `np.sqrt` on scalars inside the loop, which the profiler should expose (`math.sqrt` or `p*p > i` is much faster). Make this an explicit "find and explain" question. |
| 1.3 | Accelerate both prime functions with Numba, repeat benchmark | easy | none | trivial | Little, unless students must explain compile time vs runtime and why the sieve gains less. |
| 1.4 | 2D diffusion with `numba.stencil` (scaffold + `NotImplementedError`) | medium | visual (imshow every 100 steps) | trivial | Moderate: stability condition, boundary handling. |

Issues:
- The diffusion formula reads u += (λ/δt) Σ (u_kl − u_ij). The correct explicit scheme is u += (λ·δt/h²) Σ(u_kl − u_ij). The formula also lacks parentheses around the sum term.
- The numbering in 1.4 starts at "2.".
- No task has an automated check or asks for a written interpretation.
- The kernel metadata says "Python 3", while the other notebooks say ".venv". This is cosmetic.

---

## 2. Week 12: parallelism

### 2.1 Per-notebook table

| Notebook | Cells (md/code) | Topics in order | Depth | Style |
|---|---|---|---|---|
| `12a_prehled_paralelizmu` | 2 (2/0) | GIL: what, why, consequences; three routes (processes incl. MPI, native code outside GIL, threads for I/O) | superficial | text only |
| `12b_numba_parallel` | 26 (7/19) | `parallel=True` + `prange` dot product vs `np.dot`; nested prange; `parallel_diagnostics`; serial vs parallel norm; `get/set_num_threads`; `parallel_chunksize` | solid | examples |
| `12c_cython_parallel` | 22 (8/14) | OpenMP via `with nogil, parallel()` (manual chunking with `omp_get_thread_num`) and `prange`; norm example; thread-scaling benchmark | solid | explanation + examples |
| `12d_threading` | 20 (8/12) | `Thread` create/start/join; CPU-bound pure-Python with 1 vs 2 threads; Numba `nogil` + threads; shared list; `Lock` counter; print with/without lock; `Barrier` | solid (API), superficial (concepts) | examples |
| `12e_multiprocessing` | 20 (9/11) | `Process` (explicit `fork` context, justified for 3.14); threads vs processes timing; `Queue`; `Pipe` incl. `poll`; `Barrier`; `Value/Array`; `Pool.map` | solid (API) | examples |
| `12f_ukazka_body_parallel` | 27 (10/17) | distances again: serial Numba vs Cython; `prange` in both; benchmark over sizes × thread counts | solid | case study |
| `12_ukoly` | 6 (3/3) | see §2.3 | — | open tasks |

### 2.2 Findings

**12a** (rewrite)
- Two markdown cells for the conceptual core of the whole week. It is correct for the default GIL build, but **silent on free-threaded CPython**. That build has been officially supported (not default) since 3.14 (PEP 779), with `python3.14t` and `sys._is_gil_enabled()`. It also says nothing about subinterpreters (PEP 734: `concurrent.interpreters`, `InterpreterPoolExecutor` in 3.14).
- Missing:
  - Amdahl's law / strong vs weak scaling.
  - Compute-bound vs memory-bound workloads; memory bandwidth as the real ceiling.
  - Oversubscription: BLAS/OpenMP/Numba thread pools, `OMP_NUM_THREADS`, `threadpoolctl`.
  - `os.process_cpu_count()` (3.13+) vs `os.cpu_count()`.
  - The `concurrent.futures` API, the modern entry point for both threads and processes.
- 12a is the right place for a small cost-model/roofline picture.

**12b_numba_parallel** (rework examples)
- The dot product and norm are memory-bound. On 2 cores in our run:
  - parallel dot: 522 µs vs `np.dot` 164 µs;
  - norm: serial 431 µs, NumPy 270 µs, parallel 205 µs;
  - chunked dot: 551 µs.
  The message students receive is "parallel Numba ≈ NumPy", and nothing explains why.
- Cell order: the `%timeit` of the parallel function runs **before** the "compilation happens on first call" cell.
- `numba.set_num_threads(2)` on a 2-core Codespace equals the default, so the demo shows nothing. Use `set_num_threads(1)` vs the maximum.
- `parallel_diagnostics(level=4)` is good, but its long output is not explained.
- Missing: race conditions in `prange`, i.e. writing to a shared scalar *without* a recognised reduction, or array-element reductions. This is exactly the bug class AI-generated code produces.

**12c_cython_parallel** (fix bug, simplify)
- **Bug (verified):** `my_norm_parallel_block` computes `chunk_size = n // num_threads` from the *requested* thread count and assumes every thread id 0…num_threads−1 runs. If OpenMP provides fewer threads (`OMP_THREAD_LIMIT`, `OMP_DYNAMIC`, nested regions), chunks are silently skipped. Test: `OMP_THREAD_LIMIT=2`, `num_threads=4`, `x = ones(10⁶)` → returns 707.1 instead of 1000. Fix: use `omp_get_num_threads()` inside the block, or just use `prange`. This could be turned into a nice "find the bug" exercise.
- Compiling the block emits `-Wmaybe-uninitialized` warnings into the student's output; 12f uses `-w`, 12c doesn't.
- Serial Cython norm (2.53 ms) is 4× slower than `np.linalg.norm` (0.6 ms). Strict IEEE semantics prevent vectorising the reduction; `-ffast-math` or `cython.cdivision` and similar would change this. With 8 threads on 2 cores, parallel Cython (1.4 ms) still loses to NumPy. This is an important lesson that is left implicit.
- `%timeit ..., 8` threads on a 2-core VM is oversubscription and should not be the default demo. The benchmark loop over `min(32, os.cpu_count())` gives only [1, 2] in Codespaces.
- OpenMP flags (`-fopenmp`) are GCC-specific. On macOS (clang without libomp) and Windows (MSVC `/openmp`) it fails. That is fine in Codespaces, but students running locally will hit it.

**12d_threading** (rework)
- **Broken demo (verified):** `core()` with `@jit(nogil=True)` is a pure arithmetic double loop that LLVM reduces to closed form. The second call takes ~1 µs. The single-thread measurement `%time res = core()` is the *first* call, so it measures ~0.4 s of compilation, while the two-thread run measures ~1 ms of thread overhead. Students will conclude that threads give a 300× speedup. Replace it with a non-foldable array workload, e.g. `np.sum(np.sin(x))` in `@njit(nogil=True)`, and warm up first.
- Claims threads are good for I/O but **never shows an I/O-bound example** (`time.sleep` or `urllib` with `ThreadPoolExecutor`).
- "Sdílená data": `list.append` is atomic, so the example shows only nondeterministic order, not a race.
- The `Lock` counter example only shows the correct result. It never shows the incorrect one without the lock, which under the GIL in ≥3.10 is hard to provoke anyway. Under **free-threaded 3.14t** the race becomes easy to show, which is a good motivation for introducing the free-threaded build.
- Missing: `concurrent.futures.ThreadPoolExecutor`, `queue.Queue` (producer/consumer), `Event`. `Condition`, `Semaphore`, `Timer` and `Event` are listed and never used.

**12e_multiprocessing** (modernise)
- Good: explicitly acknowledges that 3.14 changed the POSIX default start method to `forkserver`, and uses `get_context("fork")` so notebook-defined functions work.
- Problems:
  - `fork` in a multi-threaded process (the Jupyter kernel; anything after Numba/OpenMP has started thread pools) is officially unsafe; Python ≥3.12 emits a `DeprecationWarning`. It is Linux-only in practice. The robust teaching pattern is: workers in a `.py` module, default context, `if __name__ == "__main__"`.
  - The `Queue` and `Pipe` examples `join()` the children **before** draining the queue/pipe. This is the documented deadlock pattern ("joining processes that use queues"); it only works because the messages are tiny. `Queue.empty()` is documented as unreliable.
  - Missing:
    - `concurrent.futures.ProcessPoolExecutor`.
    - `chunksize` in `Pool.map`.
    - **Pickling/IPC cost** and when it kills speedup.
    - `multiprocessing.shared_memory` with NumPy arrays (the scientifically relevant way to share big arrays).
    - Interaction with BLAS threads (oversubscription).
- The threads-vs-processes timing (1.64 s vs 0.85 s for 2× work on 2 cores) is a clear, valuable demo. Keep it.

**12f_ukazka_body_parallel** (keep; fix)
- Valuable: continues the 11f thread, so students see the same problem across serial Numba, serial Cython, `prange`, threads × sizes. On 2 cores we measured Numba serial 1.98 ms → parallel 1.02 ms, and Cython serial 1.01 ms → parallel 0.62 ms. This is the one compute-bound parallel example of the week and the only one where parallelism visibly pays.
- **Bug (verified):** the benchmark builds thread counts from `os.cpu_count()` but calls `numba.set_num_threads(t)`, whose limit comes from the *affinity-aware* `NUMBA_NUM_THREADS`. Under `taskset`, a cgroup-limited container or a cluster job, this raises `ValueError: The number of threads must be between 1 and 2`. In a plain 2-core Codespace it happens to work, but then only `[2]` threads are tested. Use `numba.config.NUMBA_NUM_THREADS` or `os.process_cpu_count()`.
- Cython inner loop writes `sum_sq = sum_sq + diff*diff` instead of `+=`. That is deliberate: in-place operators inside `prange` are treated as reductions. It is a subtle point that is never explained.
- `%timeit ... 8` threads again oversubscribes on 2 cores.

### 2.3 `12_ukoly` exercises

| # | Task | Difficulty | Check | AI solves outright? | Still teaches with AI? |
|---|---|---|---|---|---|
| 1.1 | Naive matmul `matrix_multiplication(A,B,C)` in Numba; time at 1000×1000; compare with `np.dot` | easy | none | trivial | Only if students must explain the ~10–50× gap to BLAS (cache, SIMD, blocking). |
| 1.2 | Blocked ("chunk") matmul with 6 nested loops; compare | medium | none | trivial | Yes, *if* paired with prediction + measurement over block sizes and loop orders (i-k-j vs i-j-k). This is a real cache lesson. |
| 1.3 | Parallelise with `prange`; test which outer loop to parallelise | medium | none | trivial | Partially: choosing the loop without a race (parallelising `k` creates a race on `C[i,j]`) is a good correctness lesson, but only with a test that catches it. |

- No starter code, no correctness assertion, no expected outputs. The kernel metadata says 3.13.2, inconsistent with the rest (3.14).
- On 2 cores the parallel part gives ≤2×.

---

## 3. Week 13: MPI and linking C

### 3.1 Per-notebook table

| Notebook | Cells (md/code) | Topics in order | Depth | Style |
|---|---|---|---|---|
| `13a_mpi4py` | 8 (4/4) | MPI concepts (COMM_WORLD, rank, size); install notes (OpenMPI, MS-MPI); `scatter` (pickle-based); `Sendrecv` ring with NumPy buffers; run via `!mpirun -n 4` | superficial | short examples |
| `13b_prehled_linkovani_C` | 6 (3/3) | ABI concept; `const float*`, `size_t`, row-major indexing; write `.h`/`.c` for mat-vec; `gcc -shared -fPIC -O3 -Wall -Wextra -std=c11` with each flag explained | solid | explanation |
| `13c_Ctypes_a_cffi` | 9 (3/6) | `np.ctypeslib.load_library` + `ndpointer` argtypes; pure `ctypes` with `POINTER(c_float)`; `cffi` ABI mode (`cdef` + `dlopen` + `cast`) | solid | examples, input validation helper |
| `13d_cython` | 12 (3/9) | `%%cython -I .` with `# distutils: sources=`; `cdef extern from`; wrapper with shape checks; same via `.pyx` + `setup.py` | solid | examples |
| `13e_nativni_linkovani` | 11 (5/6) | CPython C API: `PyArg_ParseTuple`, `PyMethodDef`, `PyModuleDef`, `PyInit_*`; NumPy C API validation; build with `setup.py` | solid | explanation + full example |
| `13_ukoly` | 16 (8/8) | see §3.3 | — | tasks with automated validation |

### 3.2 Findings

**13a_mpi4py** (rework; decide on its role)
- **Codespaces risk (high, unverified locally):** the Dockerfile has no `USER`, and `devcontainer.json` sets no `remoteUser`/`containerUser`, so the Codespace runs as **root**. OpenMPI 5 (`prterun`) aborts as root unless `--allow-run-as-root` or `OMPI_ALLOW_RUN_AS_ROOT=1` plus `OMPI_ALLOW_RUN_AS_ROOT_CONFIRM=1` are set. In addition, `-n 4` on a 2-core VM exceeds the default slot count, so `--oversubscribe` is needed.
  - Locally (non-root, 64-core host, `taskset` to 2 cores) both examples ran fine. Neither condition could be reproduced, so **test in a fresh Codespace**.
  - Fix: add the two env vars to `containerEnv` (or create a non-root user) and use `mpirun --oversubscribe -n 4 {sys.executable} ...`.
- Too thin for the task it sets:
  - The exercise needs `reduce`/`gather`, which are **not shown**.
  - The crucial mpi4py convention (lowercase = pickled Python objects, uppercase = buffers/NumPy) is used but never explained.
  - No timing, no actual parallel computation (e.g. numeric integration or a Monte Carlo π), no `Barrier`/`Wtime`.
- Context: VŠB hosts **IT4Innovations** (Karolina, Barbora). For these students MPI is genuinely career-relevant, which argues for keeping a *conceptual* MPI lecture with one realistic example and a pointer to running it on IT4I (Slurm `srun`), rather than an API tour.

**13b_prehled_linkovani_C** (keep)
- A clear and correct ABI explanation; good flag explanations; sensible `size_t` portability note.
- `float32` is an unusual choice for an applied-math course, where NumPy defaults to float64. The hidden copy in `np.ascontiguousarray(..., dtype=float32)` deserves a sentence (cost and precision), or switch to `double`.

**13c_Ctypes_a_cffi** (keep, small fixes)
- Good: an input-validation helper; it shows `ndpointer` (safe, checks dtype/flags) vs raw `POINTER` (unsafe), and states that wrong `argtypes` give undefined behaviour.
- `ffi.cast("float *", arr.ctypes.data)` takes a raw address with no lifetime tie to the array. Modern cffi practice is `ffi.from_buffer("float[]", arr)`.
- Only cffi **ABI mode** is shown. The cffi docs recommend **API/out-of-line mode** (`set_source` + `compile`) for real use, and that is not even mentioned.
- No performance note: per-call overhead of ctypes (~µs), which matters for small calls.

**13d_cython** (merge into 11e or shorten)
- Works, but the output contains `-Wsign-compare` warnings caused by the notebook's own `vector.shape[0] != cols` (npy_intp vs size_t).
- `importlib.reload(mvp_cy)` (cell 10) **does nothing for C extension modules**: they cannot be reloaded, and after rebuilding you must restart the kernel. As written it suggests otherwise.
- `# cython: language_level=3` is redundant in Cython 3. `from libc.stddef cimport size_t` is unnecessary.
- Uses buffer syntax again; with memoryviews, `&matrix[0, 0]` works the same and needs no `cimport numpy`.
- The `setup.py` path repeats 11e almost verbatim.

**13e_nativni_linkovani** (demote to optional reading)
- A carefully written example with full validation; correct reference counting (nothing to leak here).
- **Factual error:** the markdown says `m_size = -1` means "the module does not use per-interpreter state". Per the CPython docs, −1 means the module *keeps global state and does not support sub-interpreters* (legacy single-phase init).
  - The modern approach is multi-phase init (`PyModuleDef_Init` + slots).
  - On free-threaded builds a module without the `Py_mod_gil` slot **re-enables the GIL** on import, with a warning.
  - Both are relevant in 2026.
- Uses the private `_import_array()`. The public API is the `import_array()` macro or, in NumPy ≥2.0, `PyArray_ImportNumPyAPI()`.
- Doesn't release the GIL (`Py_BEGIN/END_ALLOW_THREADS`) around the C loop, which is a missed link to Week 12.
- Missing: the Limited API / stable ABI (`abi3`).
- For applied-math students, hand-written C API code is rarely the right tool. pybind11/**nanobind** (C++), Cython, `numpy.f2py` (Fortran, which is very relevant for numerical legacy code and absent from the course), or PyO3/maturin (Rust) are what they would actually use. **Recommendation:** keep one short "what a binding generator does for you" overview and leave 13e as optional reading.

**`pruchod_grafem.c/.h`** (good)
- Compiles cleanly with `-Wall -Wextra -Wpedantic -std=c11`. It computes the expected result: 7 vertices, with `-1` sentinel padding.
- Defensive: overflow check, allocation failure handling, capacity truncation that still returns the full count.
- Minor issues:
  - The `.c` does not `#include "pruchod_grafem.h"`, so the compiler cannot check the prototype against the definition.
  - The seven-fold repeated `free` block would read better with a single `goto cleanup`.
  - "Return 0 means error" and "count may exceed capacity" are not documented in the header or the exercise text.
- It mirrors the 11g algorithm (CSR + frontier masks), which gives nice continuity.

### 3.3 `13_ukoly` exercises

| # | Task | Difficulty | Check | AI solves outright? | Still teaches with AI? |
|---|---|---|---|---|---|
| 1.1 | mpi4py: sum 1..n split over m ranks, gather at rank 0 | easy | none (heading "1.1.1 Referenční řešení" over an **empty** cell, apparently a stripped solution) | trivial | Little; better to time it and discuss communication vs compute, or do something non-trivially parallel. |
| 1.2.1 | Compile `pruchod_grafem.c` to `.so` | easy | implicit | trivial | — |
| 1.2.2 | Call via `ctypes` | easy–medium | `validate_solution` assert vs expected vector ✔ | trivial | Mapping `int32_t*`/`size_t` correctly; good if paired with "what happens with wrong argtypes / int64 input". |
| 1.2.3 | Call via `cffi` "signature read from `.h`" | medium | assert ✔ | trivial (after the trap) | **Trap (verified):** `ffi.cdef(open("pruchod_grafem.h").read())` raises `CDefError: Directives not supported`. Either intended (then say so) or fix the instruction (strip directives, or provide a cdef-clean header). |
| 1.2.4 | Cython wrapper with same signature | medium | assert ✔ | trivial | Moderate. |

- This is the only exercise notebook in the three weeks with a real automated check, which is good.
- Every task is pure plumbing that an assistant writes in seconds.

---

## 4. `.devcontainer/` (as it affects weeks 11–13)

| Item | Status | Comment |
|---|---|---|
| `FROM python:3.14-slim` | OK for 2026 | Floating tag (3.14.x). Python 3.15 is out (Oct 2026). **Do not** move to 3.15 until Numba wheels exist; Numba typically lags new CPython by months. Pin `python:3.14.x-slim-trixie` for reproducibility. Consider *also* offering `3.14t` (free-threaded) for a GIL demo, if NumPy/Cython support it (they do) and Numba is not needed in that kernel. |
| apt: `build-essential`, `libopenmpi-dev`, `openmpi-bin`, `graphviz`, `pkg-config` | needed | Correct for Cython/OpenMP/cffi/mpi4py/graphviz. |
| apt: `texlive-*`, `dvipng`, `ffmpeg` | heavy | Not used in weeks 11–13; texlive-fonts-extra and similar add GBs and slow Codespace creation. Consider prebuilds or dropping `texlive-fonts-extra`. |
| No `USER` / `remoteUser` | **risk** | Runs as root, which breaks `mpirun` (see 13a). Add `containerEnv: {OMPI_ALLOW_RUN_AS_ROOT: "1", OMPI_ALLOW_RUN_AS_ROOT_CONFIRM: "1"}` or a non-root user, and `OMPI_MCA_rmaps_base_oversubscribe=1` (or `--oversubscribe` in the notebook). |
| `hostRequirements.cpus: 2` | limiting | All Week 12 demos are capped at 2×. Either recommend a 4-core machine for weeks 12–13 (costs 2× quota), or design demos to make the point on 2 cores: 1 vs 2 threads, memory-bound vs compute-bound contrast, oversubscription penalty. |
| `requirements-week11.txt` | naming + pinning | The name says "week 11" but it is the whole-course environment (README says so). Fully **unpinned**, so any Numba/NumPy/Cython release can break notebooks mid-semester. Rename to `requirements.txt` and pin, or use a `uv.lock`/constraints file refreshed once per semester. `setuptools` is needed only because of `setup.py` usage. `pybind11`/`nanobind`/`meson-python` are absent if those get added. |
| `setup-venv.sh` | OK | Runs on both `onCreateCommand` and `updateContentCommand`, which means a full reinstall each update; acceptable. `pip install --upgrade pip setuptools wheel` is fine; consider `uv` for speed. |
| `devcontainer.json` `"dockerFile"` key | legacy | Still accepted; current schema is `"build": {"dockerfile": "Dockerfile"}`. |
| `!python`, `!scalene`, `!mpirun ... python` in notebooks | fragile | Depends on the kernel's `PATH`. 13d/13e patch `PATH` manually; 11b, 11e and 13a don't. Use `{sys.executable} -m ...` consistently. |
| `.gitignore` entries `Week_13/mpi_sum.py` etc. | leftovers | Generated artefacts from removed examples. Harmless. |

---

## 5. Overall assessment for weeks 11–13

### 5.1 Pedagogical line as it stands

```
W11  measure (cProfile/line_profiler/scalene)
       → tools: numexpr → numba → cython
       → case studies: distances (11f), graph reachability (11g)
W12  GIL overview (2 cells)
       → shared-memory parallel: numba prange, cython OpenMP
       → threading → multiprocessing
       → case study: distances in parallel (12f)
W13  MPI (2 examples)
       → C ABI → ctypes/cffi → Cython wrapper → raw C API
```

- **Strengths:**
  - The *same problems recur* across tools: dot/norm in 11d, 11e, 12b, 12c; distances in 11f and 12f; the graph algorithm in 11g and the 13 C exercise. This makes comparisons possible.
  - The case studies teach "algorithm first", which is the most transferable lesson.
  - The ABI explanation in 13b/13c is clear.
- **Weaknesses:**
  - **Tool tour, little theory.** There is no explicit cost model anywhere: interpreter overhead per element, NumPy call overhead, memory bandwidth vs FLOPs, caches, SIMD, compile time. Students observe surprising numbers (NumPy loops slower than lists; Cython 6× slower than BLAS; parallel slower than serial NumPy) without a framework to explain them.
  - **Benchmarking methodology is not taught**: warm-up/JIT, repeats, `perf_counter`, noise, log-log slopes as complexity estimates. It is used inconsistently.
  - **Correctness of optimised code** (races, reductions, float reassociation, dtype/precision changes) is barely addressed, yet this is exactly what matters once an AI writes the low-level code.
  - **12a is two cells** for the conceptual core of parallel computing (no Amdahl, no scaling, no memory-bound discussion).
  - **Breadth over depth:** roughly 10 tools in 3 weeks (numexpr, numba, cython, threading, multiprocessing, numba-parallel, cython-OpenMP, MPI, ctypes, cffi, C API), most at "hello world" depth.

### 5.2 Gaps (ordered by importance for applied-math students)

1. **Cost model / "why is it fast"**: Python object overhead, vectorisation, temporaries and memory traffic, cache/blocking, SIMD and `fastmath`, compute- vs memory-bound, a roofline-lite.
2. **Benchmarking methodology**: `timeit` correctly, JIT warm-up, variance, scaling plots and fitting the exponent, a reproducible benchmark helper.
3. **"Use the library first"**: `scipy.spatial.distance.pdist`, `scipy.sparse.csgraph`, BLAS. The case studies never benchmark the library one-liner.
4. **Modern concurrency API and Python changes**: `concurrent.futures`; free-threaded 3.14t (PEP 703/779); subinterpreters (PEP 734); the 3.14 `forkserver` default (already noted in 12e); `os.process_cpu_count()`; oversubscription and `threadpoolctl`.
5. **Verification of optimised/parallel code**: reference implementation plus property tests, `allclose` tolerances, race detection by repeated runs, float-order nondeterminism in parallel reductions.
6. **Numba idioms**: `@njit`, `vectorize`/`guvectorize`, typed containers, reading typing errors, `cache=True`.
7. **Cython idioms**: memoryviews, pure-Python mode (linking to Week 10 type hints), `cython -a`.
8. **Modern build/bindings**: `cythonize -i`, pyproject with meson-python/scikit-build-core; pybind11/nanobind; **f2py** (Fortran!).
9. **Accelerators / array ecosystem** (an overview only): JAX (`jit`, `vmap`, autodiff, which is very relevant for applied maths), CuPy, PyTorch tensors as arrays, the array-API standard; `numba-cuda`. Codespaces has no GPU, so this would be a conceptual or Colab demo.
10. **MPI in context**: reductions, collective vs point-to-point, timing, Slurm on IT4I.

### 5.3 Overlaps and redundancy

- 11a ↔ 10d ↔ README (venv): drop 11a.
- 11b `%time/%timeit/%prun` ↔ 03c and 03_ukoly 4.2: build on Week 3 rather than re-introduce.
- 11e ↔ 13d: the Cython build cycle is taught twice. Merge, with 13d becoming a 10-line "wrap an existing C function" section of the Cython lecture.
- 11e/12c/13d/13e/10e: `setup.py` appears five times. Modernise once, centrally.
- 12b ↔ 12c: the same norm example in two parallel tools; keep one tool in depth.
- 11g: networkx and graphviz both used for drawing the same graph.

### 5.4 Keep / rework / drop

| Item | Verdict | Notes |
|---|---|---|
| 11a venv | **drop** | Fold the version check into an env-check cell. |
| 11b profiling | **keep, rework** | Add a benchmarking-methodology section and "interpret this profile" questions; de-duplicate the workload code; scalene stays (it shows Python vs native vs memory). |
| 11c numexpr | **drop as notebook** | 1–2 cells inside a "temporaries & memory traffic" section. |
| 11d numba | **rework** | `@njit`, compile-time demo, `vectorize`, typed containers, typing-error example. |
| 11e cython | **rework, shorten** | Memoryviews, `cython -a`, `cythonize -i`/pyproject, pure-Python mode; explicitly discuss "BLAS wins". |
| 11f distances | **keep (flagship)** | Add `pdist`, explain the np2/np3 crossover, a shared bench helper. |
| 11g graph | **keep, trim** | Single benchmark helper, add `csgraph`, cut drawing redundancy; maybe move half to an exercise. |
| 11_ukoly | **rework** | Keep the π/primes material but ask for interpretation and prediction; fix the diffusion formula; add checks. |
| 12a GIL overview | **rewrite** | Amdahl, memory- vs compute-bound, free-threading, subinterpreters, `concurrent.futures`, oversubscription. |
| 12b numba parallel | **keep, rework** | Compute-bound example; correct cell order; a race-condition example. |
| 12c cython OpenMP | **drop or optional** | Fix the parallel-block bug if kept; one shared-memory tool (Numba) suffices for this audience. |
| 12d threading | **rework, shorten** | Fix the nogil demo; add an I/O example and `ThreadPoolExecutor`; a free-threaded race demo. |
| 12e multiprocessing | **rework** | `ProcessPoolExecutor`, module-level workers, `shared_memory`, IPC cost; fix the join-before-drain pattern. |
| 12f distances parallel | **keep** | Fix the `cpu_count` bug; make it the "Amdahl/speedup" measurement lab. |
| 12_ukoly matmul | **keep idea, rework** | Prediction → measurement → explanation; a correctness test that catches the `k`-loop race. |
| 13a mpi4py | **rework** | Fix the Codespaces launch; add reduce/allreduce, a real parallel example, the uppercase/lowercase API, timing; IT4I context. |
| 13b ABI | **keep** | Consider float64. |
| 13c ctypes/cffi | **keep, condense** | `from_buffer`, mention API mode, call overhead. |
| 13d cython wrap | **merge** | Into the Cython lecture; remove `reload`. |
| 13e C API | **optional reading** | Fix the `m_size` text and `import_array`; add a binding-generator overview (pybind11/nanobind/f2py). |
| 13_ukoly | **keep validation harness; rework tasks** | Fix the cffi header trap; give the MPI task a check; consider a "review this AI-generated wrapper for ABI bugs" task. |
| `pruchod_grafem.c` | **keep** | Include its own header; document return semantics. |

### 5.5 Is three weeks the right weight? Minimum essential core

For applied-math students who will mostly write NumPy/SciPy code and occasionally run on IT4I, and who will have AI assistants that write Numba/Cython/ctypes boilerplate on demand, the scarce skill is no longer *writing* the fast code. It is:
- **knowing where time goes**,
- **predicting** what an optimisation can achieve,
- **measuring** honestly,
- **verifying** that the faster code is still correct.

**Recommended: 2 weeks (≈15 %), plus optional material.**

- **Week A: "Performance = measurement + a cost model"**
  1. Benchmarking done right: `timeit`, warm-up, variance, log-log scaling and the complexity exponent.
  2. Profiling: cProfile + line_profiler + scalene (on one workload).
  3. Cost model: interpreter vs NumPy vs compiled; temporaries/memory bandwidth; cache (matmul blocking as a 10-minute demo).
  4. Hierarchy of fixes: algorithm/data structure → existing library (SciPy) → vectorisation → JIT (Numba `@njit`, `vectorize`) → Cython (with `-a`), the last as a short "when you need it".
  5. Case studies 11f/11g, condensed.
- **Week B: "Parallelism and native code"**
  1. Concepts: Amdahl, strong/weak scaling, memory- vs compute-bound, oversubscription.
  2. GIL in 2026: default vs free-threaded builds, subinterpreters.
  3. `concurrent.futures` (threads for I/O, processes for CPU) and `shared_memory`.
  4. Numba `prange` with a race-condition pitfall.
  5. MPI concept + `allreduce` example + how it maps to Slurm on IT4I.
  6. ~30 minutes on native code: ctypes on an existing `.so` and a one-slide map of binding options (Cython / pybind11 / nanobind / f2py / PyO3). Cython-OpenMP, cffi API mode and the raw C API become optional notebooks.

This frees one week. Candidates are an accelerator/array-ecosystem lecture (JAX: `jit`/`vmap`/`grad`; array API; GPU concepts) or a cross-cutting "working with AI assistants on numerical code" lab.

### 5.6 Exercise design in the AI era (for these topics)

Every current task is "implement X with tool Y and time it", which an assistant does instantly. Formats that still teach something:

- **Predict, then measure, then explain.** Before running: "What speedup do you expect from `prange` on 2 cores for (a) the norm and (b) the distance matrix? Why?" Grade the reasoning against the measurement, not the code.
- **Find the bug in plausible optimised code.** Provide AI-style code with a planted bug: the 12c thread-count bug, a `prange` race on `C[i,j]` when parallelising `k`, a float32 copy that silently loses precision, wrong `argtypes` (`c_int` for `size_t`), forgetting to warm up a JIT before timing. Students write the test that exposes it.
- **Profile interpretation on unseen code.** Hand out a profile or scalene report, not the code, and ask where the time goes and what to change.
- **Scaling and complexity estimation.** Fit log-log slopes from measurements and compare with the theoretical complexity (11g has this naturally).
- **Fixed budget optimisation with a written justification.** "Make it ≥10× faster on the Codespace, keep `allclose` against the reference, and justify each step with a profile." The AI can help write the code; the justification and the measurement evidence are what gets graded.
- Keep the **automated validation harness** pattern of 13_ukoly and extend it to all exercise notebooks: reference result, tolerance, and a timing guard.

### 5.7 Quick-fix list (if only minimal changes are possible for the next run)

1. 12d: replace `core()` with a non-foldable workload; warm up before timing.
2. 11d: add a second `%time` after compilation and one sentence on JIT compile cost; `@njit`.
3. 12c: use `omp_get_num_threads()` in the parallel block, or remove the block variant.
4. 12f/12c: use `os.process_cpu_count()` / `numba.config.NUMBA_NUM_THREADS` instead of `os.cpu_count()`; don't default to 8 threads.
5. 13a + devcontainer: `OMPI_ALLOW_RUN_AS_ROOT*` env vars and `--oversubscribe`; `{sys.executable}` instead of `python`; show `reduce`/`gather` before the exercise needs it.
6. 13_ukoly: fix the cffi "read from .h" instruction (or provide a cdef-clean header); remove or fill the "Referenční řešení" heading.
7. 11_ukoly: fix the diffusion formula (λ·δt/h², parentheses) and the "2." numbering.
8. 13e: correct the `m_size=-1` explanation; `import_array()`. 13d: remove `importlib.reload`.
9. 12e: drain the queue/pipe before `join()`.
10. 11f: reconcile the "np3 fastest" vs "np2 best" text and add `pdist`.
11. Pin `requirements` and rename to `requirements.txt`; align kernel metadata (12a and 12_ukoly say 3.13.2).
