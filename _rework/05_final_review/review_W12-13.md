# Review log · W12–W13 (performance, parallelism, MPI, native code)

Scope: `Week_12/` (12a–12f, `12_cviceni`, `workload.py`), `Week_13/` (13a–13d, both `13x_*`, `13_cviceni`, `c/`, `tests_13/`), `_solutions/Week_12/`, `_solutions/Week_13/`.
Env: Python 3.14.7, NumPy 2.5.4, Numba 0.68.1, Cython 3.3.1, OpenMPI 5, gfortran, meson/ninja in `.venv/bin`. Every run was pinned to 2 cores (`taskset -c 0,1`, `OPENBLAS_NUM_THREADS=2`). All notebooks were executed with saved outputs, and every number and performance statement in the prose was compared with the printed output. The machine is a 64-core desktop, so its memory bandwidth is higher than a Codespace's. I phrased statements as expectations with a reason wherever the result depends on hardware.

## Opraveno

### Correctness / technical claims
- **12a §4.2 💡 (`ebdc17fa`)**: the line count was "8 dávek × **4000** řádků × 150". The workload has 500 rows per batch, so it is now 8 × 500 × 150 = 600 000 (this matches the `%lprun` hits).
- **12a §4.1 💡 (`aa1ee982`) and §4.3 💡(b) (`ecb09a1d`)**:
  - The old text said `compute_signal` has a small `tottime` *because* the ufuncs do the work and show up as separate rows. That is backwards. `cProfile` records only Python functions and builtin functions/methods. Ufunc objects are not recorded, so their time goes into the caller's `tottime`; the measured `tottime ≈ cumtime` for `compute_signal` shows this.
  - Also replaced the claim that `np.sin` "is called directly from C".
- **12a §1 (`0d4fa67d`)**: the text claimed that W2–6 had already shown "loop over ndarray slower than list" and "`np.sin` on a scalar slower than `math.sin`". Neither is shown before W12. It now references what W5–6 actually show (05a §1 vectorisation 50–200×, 06b §7 `np.vectorize`) and says the other two are this week's surprises.
- **12a §2.3**: "U JIT bude rozdíl tisícinásobný" replaced by a reasoned statement (compile time of hundreds of ms, several orders of magnitude).
- **12b §6 (`f502755b`)**: the arithmetic intensity of the distance matrix ignored the n² output ("8n² flop na 24n bajtů"). Rewritten: about 8 flop plus a sqrt per pair, 8 B written per pair, about 1 flop/B. That makes it compute-bound in practice, consistent with 13b's ≈2× on 2 threads.
- **12b §2 💡 (`9f0ff0c2`)**: "`float + np.float64` jde přes pomalejší cestu ufunc" is imprecise. NumPy scalar math is not the ufunc path. The new text says NumPy scalar arithmetic is ≈2–3× slower than `float` (measured 35 vs 13.5 ns) and explains why.
- **12b roofline (`f32773e9`) and 13a/13b Shrnutí**: "více jader nepomůže / nezrychlí" softened to "pomůže jen málo (podle stroje)". I could not verify how many cores it takes to saturate bandwidth on Codespaces.
- **12b Ověř se 3**: the temporaries answer now mentions temporary elision correctly: 2 temporaries plus the result, 2–3 × 800 MB newly allocated.
- **12b 🧮 crossover**: "pole kratší než ~100 prvků" changed to "desítky až nízké stovky", because the measured crossover is 300 elements. Also: "Codespace 1,5–3× slower" (unverifiable number) → "bývají vyšší".
- **12c §1.1 `cache=True` demo (`d9d0a34d`, `d61c29c6`, `31a5d86f`)**:
  - The demo was misleading. A stale cache from earlier runs persisted in `tmp/`, so the "first" run was already warm. The single total time (0.33 vs 0.25 s) also hid the effect.
  - The script now times import and first call separately, and the cell deletes old `cache_demo*.nb[ci]` first.
  - The text now explains honestly that the cache saves only compilation (225 → 134 ms here). The one-time Numba initialisation per process remains.
- **12c §2 (`be2e4e59`)**: the quoted error "`Cannot determine Numba type of <class 'dict'>`" is not what Numba 0.68 prints. Replaced with the actual `non-precise type pyobject` / `During: typing of argument`.
- **12c §5 boundscheck demo (`d4ec0053`)**: the off-by-one read happened to return 0.0, so the output was the *correct* 1000.0 and contradicted the lesson. Now `a` is a view into a larger array: the result is deterministically 501501 instead of 500500, and the text explains it.
- **12c §2**: the awkward "`print` s formátováním f-řetězců má omezení" inside the "Nepřeloží" list was rephrased.
- **13a §2.2 (`992fdc68`)**:
  - Clarified that `os.process_cpu_count()` sees CPU *affinity* (taskset, Slurm, `--cpuset-cpus`), but neither function sees a cgroup CPU quota (`--cpus`).
  - Pointed at the measured `numexpr` = 16 threads under `taskset` as the example of a library that ignores affinity.
  - 13b Ověř se 4 now says "afinitou přidělená 2 jádra" (with a quota, `set_num_threads(64)` would *not* raise).
- **13c §4 ⚠️ dtype mismatch (`d02be5f7`)**: "MPI nic nekontroluje… nesmysly bez chyby" was only half true. Verified:
  - float64 → int64 receive gives silent garbage;
  - float64 → float32 receive raises `MPI_ERR_TRUNCATE`.
  
  The text now says this.
- **13c §3.1 (`d87eff6d`)**:
  - "2 ranky zhruba poloviční čas" is not what happens. Measured 0.146 → 0.101 s, because each rank builds large temporaries and the task is partly memory-bound. Reworded as an expectation with the reason.
  - "mpirun trvá kolem sekundy": measured 1.8 s → "sekundu i déle".
  - Lab 13 master note 2.1 changed the same way.
- **13d §4 Cython wrapper (`27f7439e`)**: memory-safety bug. For `A` of shape `(r, 0)` it returned `np.empty` (uninitialised memory). It now gets the `else: y[:] = 0.0` branch, as in 12d.
- **13x OpenMP (`6fd669e1`)**: added `malloc` NULL checks (`MemoryError`) in both hand-written parallel blocks.
- **12f §7 (`16f87525`)**:
  - "BFS projde komponentu kolem k ≈ 15–20, protože fronta se zdvojnásobí" was wrong reasoning. Measured: eccentricity 16, the frontier grows ≈2–3× per step and holds most vertices by k ≈ 8–9.
  - Added that `CSR (Python)` grows sub-linearly in n (exponent 0.4–0.5, interpreter overhead dominates), and that sparse/csgraph can exceed 1 once data leave the cache.
- **Lab 12 2.1 (master `69250465`, task `cc8ab9ca`, note `5a4bffff`)**:
  - The reference `matmul_blocked` was **5× slower** than i-k-j (51 vs 10 ms), not "about as fast" as the note claimed.
  - Cause, found by experiment: with the inner loop `range(jj, …)`, Numba keeps the negative-index (wraparound) check and LLVM does not vectorise. A `uintp` index or a row view with a loop from 0 restores SIMD.
  - The master now uses `C[i, jj:je]` with a loop from 0 (≈1.3–1.5× slower than i-k-j on this large-cache machine). The task text gets a 💡 hint about the trap, and the teacher note explains both.
- **Lab 12 3.2 master comment**: "chyba ≤ n·eps·sum; 1e-12 s rezervou" was wrong (n·ε = 1e-10 > 1e-12). It now gives the worst case n·ε and the typical √n·ε, and says why 1e-12 passes and still catches 1e-9.
- Prose speed claims made hedged or consistent with measurements:
  - 12b "10–30×" → "desetinásobný i větší" (measured 31×);
  - 12c "dva až tři řády" → "zhruba dva řády" (110–190×);
  - 12d "několikrát" → "několikrát až o řád" (8.6× / 12×);
  - 12e "dvojnásobné" → "2–3×" (measured 2.7×), "srovnatelná s cdist" → "(nebo i rychlejší)";
  - 13a §2.1 and §5, 13b §1, 13x §4 are now worded as expectations with reasons;
  - lab 12 notes (sieve under Numba ≈ 1×, i-j-k 20–50×).

### Removed references to the "old course" (students never saw it)
- 13a §4.3 🕰️ box "Starší ukázka v tomto kurzu…" → a ⚠️ box about the general benchmarking pitfall (an 🕰️ box is for API versions).
- 13d §1: "Starší verze kurzu měla `float`" → a hypothetical "Kdyby funkce brala `float`…".
- 13x C API: "(a ukázka v minulé verzi kurzu)" → "(a často i asistenti)".

### Conventions / structure
- **Lab headers** (coordinator item): added `**Týden 12 · cvičení · ~90 min**` and `**Týden 13 · cvičení · ~90 min** (z toho asi 30 min konzultace k projektu)` in the masters, then regenerated the public labs.
- **13d §6** (coordinator item): the checklist now points to `docs/review_checklist.md` §11 in the course repo (`kurz/docs/…` in the student's repo).
- **12e, 12f**: had no `## Shrnutí`.
  - 12e: "## 10. Co si odnést" was split into "## 10. Když ani rychlá matice nestačí" (containing the 🤖 prompt exercise) and "## Shrnutí" (the table and takeaways).
  - 12f: "## 8. Co si odnést" → "## Shrnutí".
- **13x_cython_openmp, 13x_c_api**: added `## Ověř se` (3 questions each, answers in `<details>`). In 13x_c_api, `## Shrnutí` was split into its own cell.
- 12a Shrnutí "vs" → "vs.". 12d: "ať si nezaneseme import" → "aby se modul nenačetl do tohoto jádra".
- `tests_13/test_matvec.py` ran through `ruff format` (pre-commit would reformat it anyway); master and public copies are identical.

### Lab load (⭐ ≈ 60–70 min)
- Lab 12 estimate ≈ 90 min of ⭐. **1.2 Profil π v `Decimal` → ➕**. Profiling is still core via 1.3 and 4.1. Estimate now ≈ 80 min.
- Lab 13 estimate ≈ 80 min of ⭐ plus consultations. **3.4 Obal v Cythonu → ➕**. `cdef extern` is already done in 12d §6 and 13d §4.

### Old-review bug list (`01_review/weeks_11-13.md`), each confirmed
- **Fixed and verified:**
  - nogil demo: 13a §4.3 uses a data-dependent `np.sin` loop with warm-up; measured 1.00× with GIL, 1.97× with nogil.
  - First-call JIT timing: 12c §1 and a 🪤 trap.
  - Memory-bound parallel examples explained: 12d §5, 13b §4, 13x §4.
  - OpenMP thread-count bug: a deliberate 🪤 in 13x, reproduced as 707.1 vs 1000 with `OMP_THREAD_LIMIT=2`.
  - `os.cpu_count()` + `set_num_threads`: 13b uses `NUMBA_NUM_THREADS`; verified under taskset (64 vs 2).
  - `m_size = -1` text and `PyArray_ImportNumPyAPI`: correct in 13x.
  - `importlib.reload`: removed; ⚠️ boxes in 12d and 13x.
  - cffi header: a 💥 `CDefError` demo plus `pruchod_grafem_cdef.h`.
  - Diffusion formula: λ·δt/h².
  - `setup.py`: only in 🕰️ boxes. Buffer syntax → memoryviews. `nopython=True` → `@njit` (🕰️).
  - GIL / free-threaded / subinterpreters / `concurrent.futures` added. NumPy in a subinterpreter verified to raise `ImportError`.
  - Join-before-drain deadlock: a 🪤 with timeout; reproduced (alive after 2 s).
  - np2/np3 crossover explained: np3 faster for n ≤ 256, np2 from 512. `pdist`/`cdist` added.
  - 11g legend mismatch: single helper. Reflected list → `typed.List` (a `NumbaPendingDeprecationWarning` demo).
  - The empty "Referenční řešení" heading is gone.
  - `pruchod_grafem.c` includes its header, has `goto cleanup`, and its return semantics are documented.
  - `prange` race: 13b §3 (9–10/10 mismatches).
  - MPI: reduce/gather/uppercase API, the deadlock (`timeout 10` returns 124, cell is `skip-execution`), IT4I/Slurm.
  - float32 → double; `ffi.cast` → `from_buffer`; `-w` for Cython-generated C; `{sys.executable} -m scalene`.
  - `s = s + …` vs. `+=` in Cython `prange` explained (13x §3).
- **f2py path**: runs with meson from `.venv/bin` (the docstring prints and the result matches `np.trapezoid`), not only the `bind(C)` fallback.
- **MPI as root**: simulated with `unshare -r` (uid 0). Without the env vars `prterun` refuses. `13c` and the lab master both pass when started as namespace-root *without* preset `OMPI_*` vars, because the notebooks' own guards set them.

### Verification (final state)
- `taskset -c 0,1 OPENBLAS_NUM_THREADS=2 tools/run_notebooks.py Week_12 Week_13 _solutions/Week_12 _solutions/Week_13 --check-clean`: 16/16 OK, 177 s total. Max 24.7 s (lab master 12), all lectures ≤ 18 s.
- `strip_solutions.py --check`: OK for W12 and W13.
- `ruff check`: clean.
- `pytest Week_13/tests_13`: collects; it skips until a student builds `matvec_cffi`, and the lab master builds it and passes.
- `git status --ignored`: no artefacts outside `tmp/`.

## Ponecháno záměrně
- **Hard-coded `ne.set_num_threads(2)` in 12b**: this is the Codespace setting and is explained in the ⚠️ box. On this host numexpr would otherwise start 16 threads on 2 cores, which is the very point.
- **Single-shot `perf_counter` timings** where they are intentional:
  - first-call/JIT demos and the 🪤 `time.time()` trap (12c);
  - thread/process/pool timings that include pool start-up (13a, lab 3.1 Pool);
  - `slow_moments` (≈1 s) and the MPI `Wtime`.
  
  Everything else uses `vvp.bench`.
- **12b §1 table**: NumPy call overhead "0,1–1 µs". Measured `np.sin(float)` is 84 ns and `np.add` on 10 elements 244 ns, so the order of magnitude holds.
- **13b `matmul_prange_k` race**: shown on 120×120, 9/10 mismatches. Lab 1.2 prints a warning instead of failing when the race does not show, as the outline asked.
- **13x C API**: the ASCII-only `PyErr_Format` message is correct (the format must be ASCII).
- **Lab 12 3.1 threshold** (`t_opt ≥ 0.5·t_base`, outline said 0.8): untyped Cython gives 1.2×, so 0.8 could fail spuriously.
- **12f/12e numbers in tables** ("řády rychlejší", "10–100×"): consistent with the measured 500× and 12×.
- **`mpi4py` `--oversubscribe`**: kept although it is redundant with the devcontainer env var. It makes the cells work outside Codespaces too.

## Pro jiné rozsahy
- None blocking. Cross-references from W12/W13 into W02, W03, W05, W06, W08, W09 and W10 were all checked: 03c §5, 05a §1, 05b §6, 05d, 06a, 06b §7, 08a §4.2, 09a §2.2/§4/§8, 10b, `docs/review_checklist.md` §11. They point to the right content.
- (FYI, infra) `ruff format --check` in CI covers only `src tools tests`, but pre-commit `ruff-format` will reformat `Week_*/**/*.py` on commit. I formatted `tests_13/test_matvec.py` now; `Week_12/workload.py` was already formatted.

## Rozhodnutí pro vyučujícího
1. **⭐ → ➕ demotions**: lab 12 task 1.2 (Decimal π profile) and lab 13 task 3.4 (Cython wrapper). Lab 12 core is still ≈ 80 min by my estimate. If that is too much, 3.1 (cargo cult) could also become ➕, since 12b already has the 🪤 with the same lesson.
2. **Codespace check in January**: run 13a/13b/13c and both labs once in a fresh Codespace. I verified root `mpirun` only through a user namespace, and Codespace timings could not be measured. All prose is now phrased as expectations, but the master check thresholds assume roughly 2 real cores: lab 13 1.1 `0.8 < f`, lab 12 4.1 ≥ 10×, lab 12 1.3 ≥ 3×.
3. **Free-threaded Numba**: 13a deliberately says "podporu ostatních balíků (včetně Numby) si před přechodem ověř". Update it if you want a concrete statement for the Numba version in January 2027.
