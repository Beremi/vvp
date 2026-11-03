# Week 13 — Paralelismus, MPI a nativní kód; uzavření kurzu

**Work package:** WP7. **AI mode:** 🤖 (the binding-glue task is agentic; concept predictions 🚫).
**Prerequisites:** W12 (cost model, Numba, Cython, `bench`), W9 (sparse), W10 (modules, tests, uv). **Lecture:** 13a (30 min), 13b (15 min), 13c (20 min), 13d (20 min), wrap-up (5 min). **Lab:** `13_cviceni.ipynb` + project consultations. **Optional notebooks:** `13x_cython_openmp_volitelne.ipynb`, `13x_c_api_volitelne.ipynb`.

## Learning goals
- Reason about parallel speed-up: Amdahl's law, strong/weak scaling, efficiency, memory- vs compute-bound, oversubscription (BLAS/OpenMP/Numba thread pools, `threadpoolctl`), `os.process_cpu_count()`; the 2-core reality.
- Explain the GIL in 2026: default vs free-threaded CPython 3.14t (PEP 703/779), `sys._is_gil_enabled()`, subinterpreters (PEP 734); choose threads (I/O or nogil native code) vs processes (CPU-bound Python) vs native parallelism (`prange`, OpenMP) vs MPI (distributed).
- Use `concurrent.futures` (thread/process pools, `chunksize`), workers in modules with the `__main__` guard (3.14 `forkserver` default), pickling/IPC cost, `multiprocessing.shared_memory` with NumPy; Numba `prange` with reductions and **races** (and the test that catches them); float-order nondeterminism.
- Run an MPI program with mpi4py (rank/size, lowercase vs uppercase API, `bcast/scatter/gather/reduce/allreduce`, `Wtime`), in Codespaces (`--oversubscribe`, root env vars) and conceptually on IT4Innovations (Slurm).
- Call native code: ABI, compile a C function, `ctypes` with `ndpointer`, `cffi` (ABI mode with `from_buffer`; API mode mention), Cython `cdef extern`; the **boundary checklist** (dtype, contiguity, sizes, ownership/lifetime, error codes, GIL); the binding map (nanobind/pybind11, f2py, PyO3) — and review agent-generated glue.

## Reuse / fix notes
- `12a` → 13a rewritten (was 2 cells): Amdahl, scaling, memory-bound, free-threading, subinterpreters, `concurrent.futures`, oversubscription.
- `12b` → 13b: compute-bound example (distances), `set_num_threads(1)` vs max, `parallel_diagnostics` briefly, **race condition** example + test; cell order fixed (compile before timing).
- `12c` → optional `13x_cython_openmp_volitelne` with the **thread-count bug fixed** (`omp_get_num_threads()` inside the block) and used as a find-the-bug exercise; `-w` for warnings.
- `12d`: **fix** the `nogil` demo (LLVM folded `core()` to a constant; first-call timing included compilation) → use `np.sum(np.sin(x))` in `@njit(nogil=True)` with warm-up; add an I/O example with `ThreadPoolExecutor`; the race example is conceptual under the GIL (optional cell for 3.14t tagged `skip-execution`).
- `12e`: `ProcessPoolExecutor`; workers in a `.py` file (`%%writefile tmp/workers.py`); **fix** join-before-drain deadlock pattern; add `chunksize`, pickling cost, `shared_memory`; keep the threads-vs-processes CPU timing.
- `12f` → 13b/lab: **fix** `os.cpu_count()` + `set_num_threads` `ValueError` (use `numba.config.NUMBA_NUM_THREADS`/`os.process_cpu_count()`); no 8 threads on 2 cores; explain `sum_sq = sum_sq + …` vs `+=` in `prange` (reduction recognition).
- `13a` MPI: **fix** Codespaces launch (env vars in devcontainer + `--oversubscribe`, `{sys.executable}`); add `reduce/allreduce/gather`, uppercase/lowercase API, timing, a real computation, deadlock example, IT4I/Slurm context.
- `13b` ABI: keep; switch to `double`. `13c`: keep; `ffi.from_buffer`; API mode mention; per-call overhead. `13d`: merged into 12d/13d (no `importlib.reload` of extensions). `13e`: optional with **fixed** `m_size` text (−1 = keeps global state, no sub-interpreter support; modern = multi-phase init + `Py_mod_gil` slot) and `PyArray_ImportNumPyAPI()`.
- `13_ukoly`: keep the validation harness; **fix** the cffi header trap (provide `c/pruchod_grafem_cdef.h` without preprocessor directives, and explain why `cdef` cannot parse `#include`); fill or remove the empty "Referenční řešení" heading; `pruchod_grafem.c` now `#include`s its own header; document return semantics (0 = error; count may exceed capacity) in the header.

---

## `13a_paralelismus_koncepty.ipynb` — „Paralelismus: pojmy, GIL v roce 2026, `concurrent.futures`“ (~40 cells; runtime < 60 s)

1. **Amdahlův zákon** — `S(p) = 1 / ((1 − f) + f/p)`; plot for f = 0.5, 0.9, 0.99; on 2 cores max 2×; strong vs weak scaling; efficiency `S/p`; 🔮 "f = 0.9, p = 2 → S = ?" (1.82).
2. **Co omezuje** — compute-bound (scales with cores) vs memory-bound (bandwidth shared: `np.dot` on 2 threads ≈ same); oversubscription: BLAS (`threadpoolctl.threadpool_limits(1)`), Numba (`NUMBA_NUM_THREADS`), OpenMP (`OMP_NUM_THREADS`); `os.cpu_count()` vs `os.process_cpu_count()` (affinity/cgroups — the old 12f bug).
3. **GIL v roce 2026** — what the GIL protects; `sys._is_gil_enabled()`; free-threaded build `python3.14t` (officially supported, not default; NumPy/Cython support; Numba: check) — ⚠️ AI models often claim "Python cannot use multiple cores"; subinterpreters (`concurrent.interpreters`, `InterpreterPoolExecutor`) one cell; the three routes: threads (I/O, or native code that releases the GIL), processes (CPU-bound Python), native parallel code (Numba `prange`, OpenMP, MPI).
4. **Vlákna** — `ThreadPoolExecutor` for I/O (`time.sleep(0.5)` × 8 "downloads": 4 s → 1 s); CPU-bound pure Python with 2 threads: no speed-up (measured); `@njit(nogil=True)` on `np.sum(np.sin(x))` (warm-up first!) with 2 threads → ≈ 1.8× — the **fixed** demo; `Lock` and the race concept (why `counter += 1` is not atomic; demo cell for 3.14t tagged `skip-execution`), `queue.Queue` producer/consumer one cell.
5. **Procesy** — `ProcessPoolExecutor` with workers in `tmp/workers.py` (`%%writefile`) and `if __name__ == "__main__":`; 3.14 default start method `forkserver` (⚠️ notebook-defined functions are not importable by workers → module); threads vs processes timing on the CPU-bound task (keep; ≈ 2× on 2 cores); `map(..., chunksize=)`; pickling/IPC cost: sending a 100 MB array to a worker (measured) vs `multiprocessing.shared_memory` + `np.ndarray(buffer=shm.buf)`; Pool deadlock pattern (join before draining a queue) as a 🪤.
6. **Správnost paralelního kódu** — nondeterministic float reduction order (`assert_allclose`, not `==`), races found by running 20× and comparing, reference serial implementation always kept.
7. Shrnutí / Ověř se.

## `13b_numba_parallel.ipynb` — „Numba `prange`: paralelní smyčky a závody“ (~22 cells; runtime < 90 s)

1. `@njit(parallel=True)` + `prange` on the pairwise-distance loop (compute-bound; from 12e): compile, then `bench` with `numba.set_num_threads(1)` vs `numba.config.NUMBA_NUM_THREADS` → speed-up ≈ 1.7–1.9× on 2 cores; efficiency.
2. Reductions: `s += x[i]` in `prange` is recognised as a reduction (also `s = s + …`); `parallel_diagnostics(level=1)` reading (which loops were parallelised/fused).
3. 🪤 **Závod (race)**: parallelising the `k` loop of matmul (`C[i, j] += A[i, k]*B[k, j]` with `prange` over k) → wrong results nondeterministically; the test: run 10× vs `A @ B` with `assert_allclose`; parallelise `i` instead. Array-element reductions are not recognised — rule.
4. Memory-bound counter-example: `prange` norm ≈ `np.linalg.norm` (no gain) — explain with 13a §2.
5. `@vectorize(target="parallel")` one cell; `fastmath` + parallel reassociation → tolerances.
6. Shrnutí.

## `13c_mpi.ipynb` — „MPI s mpi4py“ (~24 cells; scripts via `%%writefile tmp/*.py`; run with `!mpirun --oversubscribe -n 4 {sys.executable} tmp/mpi_pi.py`; runtime guard: `if shutil.which("mpirun") is None: print("mpirun není dostupný")`)

1. **Model** — SPMD, `COMM_WORLD`, `rank`, `size`; point-to-point (`send/recv`, `Send/Recv`) vs collectives (`bcast`, `scatter`, `gather`, `reduce`, `allreduce`, `Barrier`); **lowercase = pickled Python objects, uppercase = buffers (NumPy, fast)**; `MPI.Wtime`.
2. **Hello** — `tmp/mpi_hello.py` printing rank/size; run with 4 ranks oversubscribed on 2 cores (explain the env vars set in the devcontainer: `OMPI_ALLOW_RUN_AS_ROOT*`, `OMPI_MCA_rmaps_base_oversubscribe`).
3. **Výpočet** — trapezoid integration of `∫₀¹ 4/(1+x²)` split by rank; `allreduce` of partial sums; compare with π; timing vs `-n 1, 2, 4` (oversubscription penalty visible at 4); Monte Carlo π with per-rank `default_rng(seed + rank)` (independent streams — `rng.spawn`).
4. **Pole** — `Scatterv`/`Gatherv` of a NumPy array (uppercase API) with `np.empty` receive buffers and matching dtypes (⚠️ dtype mismatch = garbage); ring `Sendrecv` (keep).
5. 🪤 **Uváznutí (deadlock)** — both ranks `Send` first with large messages → hang (described, not run; or run with a timeout wrapper tagged `skip-execution`); fix with `Sendrecv` or ordering.
6. **IT4Innovations** — Karolina/Barbora: `module load`, Slurm `sbatch`/`srun -n 64 python script.py`, the same mpi4py code; one markdown cell with a sample batch script; link to the IT4I docs.
7. Shrnutí / Ověř se.

## `13d_nativni_kod.ipynb` — „Nativní kód: ABI, ctypes, cffi, Cython, mapa bindingů“ (~34 cells; compiles with gcc into `tmp/`)

1. **ABI** — what a shared library exports; `double*`, `size_t`, row-major; `mat_vec.h/.c` (`void mat_vec(const double* A, const double* x, double* y, size_t rows, size_t cols)`), compile `gcc -shared -fPIC -O3 -Wall -Wextra -std=c11 -o tmp/libmatvec.so tmp/mat_vec.c` with each flag explained (keep from 13b); `double` instead of `float32` (NumPy default; mention the hidden copy/precision cost of `np.ascontiguousarray(..., dtype=np.float32)`).
2. **ctypes** — `np.ctypeslib.load_library`, `argtypes` with `ndpointer(dtype=np.float64, ndim=2, flags="C_CONTIGUOUS")` (checks!), `restype`; the unsafe `POINTER(c_double)` path (UB on wrong dtype — demonstrate with an int64 array: garbage, no error 🪤); per-call overhead ≈ µs (`bench`); validation helper.
3. **cffi** — ABI mode: `ffi.cdef("void mat_vec(...);")`, `ffi.dlopen`, `ffi.from_buffer("double[]", a)` (lifetime-safe; the old `ffi.cast` on `.ctypes.data` had no lifetime tie); API/out-of-line mode (`set_source` + `compile`) described in one cell as the recommended production path; ⚠️ `ffi.cdef` cannot parse preprocessor directives (`#include`, `#ifndef`) — provide a cdef-clean header or strip them.
4. **Cython `cdef extern`** — recap of 12d §6 in one cell (wrapper with shape checks).
5. **Mapa bindingů** — nanobind/pybind11 (C++; the modern default for new C++ code), `numpy.f2py` (Fortran — show a 10-line `tmp/trapz.f90` compiled with `f2py -c` since gfortran is in the image; applied-math legacy code), PyO3/maturin (Rust), raw C API (optional notebook: why you rarely write it by hand; refcounting; `Py_BEGIN_ALLOW_THREADS`), Limited API/abi3 one line.
6. **Checklist hranice** (`docs/review_checklist.md` section): dtype & itemsize, contiguity & order, shapes/sizes passed explicitly, ownership/lifetime (who frees; buffers kept alive), error codes/exceptions, GIL release for long calls, thread-safety; **"let the agent write the glue, you review the boundary"**.
7. Course wrap-up (markdown): what you can do now; project defence logistics; where to go next (IT4I courses, JAX/array API, free-threaded Python).

---

## `13_cviceni.ipynb` — „Cvičení 13: paralelně, nativně, s agentem“

Supporting files: `Week_13/c/pruchod_grafem.c` (now includes its header; return semantics documented), `c/pruchod_grafem.h`, `c/pruchod_grafem_cdef.h` (directive-free copy for cffi), `c/mat_vec.{c,h}`.

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Amdahl z měření | From 1- and 2-thread timings of the 13b distance kernel compute the parallel fraction f; predict the 4-core speed-up; markdown on what limits f. | easy | 🚫 | assert f in (0.8, 1.0]; prediction consistent with the formula |
| 1.2 ⭐ `prange` matmul | Parallelise over i, over j, over k; test each 10× against `A @ B`; which is wrong and why; efficiency table. | medium | 🤝 | assert i/j variants allclose; k variant flagged as racing (at least one mismatch in 10 runs **or** explained if it happens to pass — the check prints a warning rather than failing) |
| 1.3 ⭐ Monte Carlo π s procesy | `ProcessPoolExecutor` with a module worker, per-worker `default_rng(seed + i)`, `chunksize`; speed-up on 2 cores; error ∝ 1/√N (🧮 fit exponent ≈ −0.5). | medium | 🤝 | assert |π̂ − π| < 3σ; exponent within ±0.1 |
| 1.4 ➕ IPC vs sdílená paměť | Time sending a 10⁷-float array to a worker vs `shared_memory`. | medium | 🤝 | assert shared < pickled |
| 1.5 ➕ I/O vlákna | 8 simulated downloads with `ThreadPoolExecutor`; speed-up ≈ 8. | easy | 🤝 | assert elapsed < 1.5 s |
| 2.1 ⭐ MPI lichoběžník | `tmp/mpi_trapz.py`: integrate `∫₀² x² dx` over ranks with `allreduce`; run with 1, 2, 4 ranks; check vs 8/3; timing table. | medium | 🤝 | cell parses the script's printed result; `assert_allclose(8/3)` |
| 2.2 ➕ Uváznutí | Fix the provided deadlocking exchange with `Sendrecv`. | easy | 🤝 | run completes |
| 3.1 ⭐ Přelož a zavolej (ctypes) | Compile `c/pruchod_grafem.c` → `.so`; call `reachable_in_n_steps` via `ctypes` with `ndpointer(int32)`; validate with the given harness (`validate_solution`). | medium | 🤝 | harness assert |
| 3.2 ⭐ Špatné `argtypes` | Pass an int64 edge array to the raw-pointer version: observe garbage/crash risk; write the check that prevents it. | easy | 🚫 | assert raises `TypeError`/`ValueError` with ndpointer |
| 3.3 ⭐ cffi | Same call via cffi ABI mode using `c/pruchod_grafem_cdef.h` (explain why the original header fails: directives); `from_buffer`. | medium | 🤝 | harness |
| 3.4 ⭐ Cython wrapper | `%%cython -I c/` with `# distutils: sources = c/pruchod_grafem.c`, `cdef extern`, shape/dtype checks. | medium | 🤝 | harness |
| 3.5 ➕ f2py | Wrap a 10-line Fortran trapezoid; compare with `np.trapezoid`. | easy | 🤝 | `assert_allclose` |
| 4.1 ⭐ 🤖 Agent píše lepidlo | Let the agent generate a cffi **API-mode** wrapper for `mat_vec` with input validation; review it against the boundary checklist (write the review); run the provided tests (`tests_13/test_matvec.py`: dtype/contiguity errors raised, result equals `A @ x`, non-contiguous input handled); `AI_LOG.md`. | medium | 🤖 | tests pass; teacher reads the review |
| 4.2 ➕ Adversariální review hranice | Fresh session: "list five ways this wrapper could corrupt memory"; verify each claim. | easy | 🤖 | none |
| 5 ⭐ Konzultace projektu | 10 min per student: show tests + CI; agree the performance part. | — | — | — |

Teacher notes: masters in `_solutions/Week_13/`; `tests_13/test_matvec.py` public; `13x_cython_openmp_volitelne.ipynb` contains the fixed parallel block and a 🪤 version of the old bug (chunk by requested threads) with `OMP_THREAD_LIMIT=2` reproduction; `13x_c_api_volitelne.ipynb` is the corrected old 13e (multi-phase init shown, `PyArray_ImportNumPyAPI`, GIL release).

**Data files:** none beyond the C sources. **Infrastructure check (teacher, January):** `mpirun --oversubscribe -n 4` works in a fresh Codespace with the devcontainer env vars; `gfortran` present for f2py.
