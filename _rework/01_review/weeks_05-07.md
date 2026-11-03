# Review: Weeks 05–07 (NumPy and Matplotlib)

Scope: `Week_05/` (4 notebooks), `Week_06/` (5 notebooks + `DU3.ipynb`), `Week_07/` (7 notebooks + `DU4.ipynb`). Everything was read in full. The lecture notebooks were also executed on copies in a scratch directory, with NumPy 2.5.3, Matplotlib 3.11.2, h5py present and the Agg backend. Reference environment: `.devcontainer/requirements-week11.txt` has no version pins, so students get the latest NumPy and Matplotlib.

**Global facts for all 18 notebooks**
- No notebook has stored outputs (0 outputs everywhere). Students see bare code until they run it. DU3 is 76 kB only because of an embedded `image.png` attachment.
- Heading style is consistent ("# 1. …", "## 1.x"), all in Czech, in a neutral, terse tone. Most notebooks follow the pattern "one-sentence explanation, then a code cell". There are few "why" explanations and almost no motivating applied-math examples.
- Every random-number call uses the **legacy `np.random` API** (`rand`, `randn`, `randint`, `random`, `random_sample`, `import numpy.random as random`). Weeks 08 and 11 already use `np.random.default_rng` in places, so the course is inconsistent with itself.
- None of the exercise notebooks (`05_ukoly`, `06_ukoly`, `07_ukoly`) has any checking: no asserts, no tests, no expected outputs. The DU notebooks have no automated checks either.
- About 80 % of the tasks in `05_ukoly` and `06_ukoly` come almost verbatim from Rougier's *numpy-100* (linked in 06d). Solutions are public and certainly in LLM training data.

---

## Week 05 – NumPy basics

### 05a_ndarray.ipynb (29 cells: 12 md / 17 code)
**Topics, in order:**
1. Why NumPy, at a superficial level (3 bullets).
2. `help(np.ndarray)` and the raw `np.ndarray(shape=…)` constructor.
3. Attributes `ndim`, `shape`, `size`, `dtype`, `itemsize`, `nbytes`, `strides` and `data` (solid list, little interpretation).
4. C- vs F-order through strides (superficial).
5. Dtypes: int/float/complex/bool sizes, plus `float128`/`complex256` guarded with `hasattr` (solid).
6. `datetime64` (superficial).
7. Structured dtypes, including truncation in `'S5'` (solid, a nice example).
8. `astype` vs `view(np.float64)` reinterpretation (solid).

**Style:** reference-manual style, attribute-by-attribute.

**Valuable, keep:**
- The `astype` vs `.view()` contrast, which shows that the same bits mean a different value.
- The structured dtype example with string truncation.
- The idea that strides depend on memory order. This is a good hook for the view/copy topic in week 6, but it is never connected to it.

**Problems:**
- Dtypes are demonstrated with `np.ndarray(shape=(1,), dtype=…)`, i.e. **uninitialised memory**, so the printed values are garbage and differ on every run. This distracts from the point, which is `itemsize`. Use `np.zeros(…, dtype=…)` or `np.empty` with an explicit warning.
- `help(np.ndarray)` and `dir(A)` produce hundreds of lines of output, which has low value in a lecture.
- `print(A.data)` prints `<memory at 0x…>`, which is meaningless for students.
- **Missing, and important for applied mathematicians:**
  - floating-point precision (`np.finfo`, machine epsilon, `0.1+0.2`);
  - integer overflow and wrap-around (`np.iinfo`, `np.int8(127)+1`);
  - `nan` and `inf` semantics;
  - type promotion rules, which **changed in NumPy 2 (NEP 50)**, e.g. `np.float32(3) + 3.0` now stays `float32`;
  - the NumPy 2 scalar repr (`np.float64(3.5)` instead of `3.5`), which shows up in every later notebook (e.g. `np.linalg.det` in 06c prints `np.float64(3.5)`);
  - unsigned ints, and the `'U'` vs `'S'` string dtypes.

  The overflow, NaN and float-equality topics only appear later as trick questions in `06_ukoly` 1.4.4–1.4.5, without ever being taught.

### 05b_vytvareni_poli.ipynb (58 cells: 22 md / 36 code)
**Topics:**
1. `np.array` from list, tuple, set and dict. Set and dict produce 0-d object arrays, but this is not explained, only shown.
2. `arange`, including a float step.
3. `linspace` and `logspace`.
4. `ones`, `zeros` and `full`.
5. `meshgrid`, `mgrid` (including the complex-step `3j` trick) and `ogrid`. This part is solid.
6. Random arrays: 3 legacy calls, superficial.
7. `diagflat`, `diagonal`, `triu` and `tril` with `k`.
8. `concatenate`, `vstack` and `hstack`.
9. `repeat` and `tile`.
10. `reshape` with `-1`, `flatten` and `ravel`.
11. `newaxis` / `None`.
12. A matplotlib teaser (`plot`, `imshow`).

Overall depth: broad but shallow.

**Valuable:**
- The mgrid/ogrid/meshgrid trio with the `3j` notation.
- `newaxis`, which is the seed of broadcasting.
- The set/dict pitfall, if it gets explained.

**Problems:**
- The legacy random API is used, with no seed, no reproducibility and no mention of `default_rng`.
- **The exercises require functions that are never shown:**
  - `np.eye`/`identity` (05_ukoly 1.2.5);
  - `np.pad` (1.2.8);
  - `diagflat(..., k=-1)` (1.2.9; `k` is shown only for `triu`/`tril`);
  - `linspace(endpoint=False)` (1.2.12);
  - `zeros(dtype=bool)` / `full(..., True)` (1.2.3, only implicit).
- `arange` with a float step is shown without the classic warning that the endpoint and length are unreliable and that `linspace` should be used instead.
- The `reshape`/`flatten`/`ravel` section is **duplicated almost verbatim in 06b** (same `m1`, same `n, m = m1.shape; print(m,n)` cell, where the variables print in swapped order).
- Missing: `zeros_like`/`empty_like`, `np.stack` and `np.split`, `np.fromfunction`.
- The matplotlib section 1.8 is a 4-cell teaser that duplicates week 7. It could stay as motivation, but it currently explains nothing (`plt.plot(x, y)` with no `show`, no labels).

### 05c_numpy_prace_se_soubory.ipynb (28 cells: 12 md / 16 code)
**Topics:**
1. Text files: `%%file`, `genfromtxt`, `loadtxt`, `savetxt` with `fmt`, and a size comparison with `%ls -l`.
2. NPY: `save` and `load`.
3. HDF5 via `h5py`: create datasets, read with `[:]`, and an intentional error when reading from a closed file.
4. A lazy-loading remark.

All of it is superficial to solid.

**Valuable:**
- The text vs binary size comparison.
- The HDF5 "dataset is a handle until you slice it" point, together with the intentional closed-file error. The executed error is `RuntimeError: Unable to synchronously get dataspace`, which is acceptable.

**Problems:**
- `genfromtxt` is shown with no arguments only. `delimiter`, `skip_header`, `usecols`, `names=True`, `missing_values` and `filling_values` are never shown, yet `05_ukoly` 1.3.1 asks students to load a CSV **with missing values**, which requires `delimiter=','` and an understanding of NaN filling.
- Missing: `np.savez`/`savez_compressed` (multiple arrays, the natural NPY follow-up), `np.memmap`, HDF5 groups and attributes (metadata is the main reason to use HDF5), compression, and when to use pandas (`read_csv`, week 9) instead.
- `%less` (pager) and `%ls -l` are IPython magics that are POSIX-specific or render poorly in VS Code; `print(open(...).read())` or `pathlib` would be more portable.
- Running the notebook writes `ascii_data_*.txt`, `.npy` and `.h5` files into the repo folder, and there is no `.gitignore` note.
- The `%conda`, `%pip` and `!pip` install cells are obsolete with the devcontainer.

### 05_ukoly.ipynb (51 cells, 25 empty code cells; no checks)
| # | Task | Diff. | AI |
|---|---|---|---|
| 1.1.1 | Memory size of an array for several dtypes (`nbytes`) | easy | trivial |
| 1.1.2 | ndim/shape/size | trivial | trivial |
| 1.1.3 | dtype/itemsize | trivial | trivial |
| 1.1.4 | Same-shape array with dtype float32 | trivial | trivial |
| 1.1.5 | `astype(float32)` | trivial | trivial |
| 1.1.6 | datetime64 array | trivial | trivial |
| 1.1.7 | Structured dtype (`int32`, **`string_`** of length 10). **Broken:** `np.string_` was removed in NumPy 2.0 (AttributeError), so it should be `np.bytes_`/`'S10'` or `'U10'` | easy | trivial |
| 1.1.8 | Fill with tuples | easy | trivial |
| 1.1.9 | Modify a field of one record | easy | trivial |
| 1.2.1 | 3×3 ones | trivial | trivial |
| 1.2.2 | Vector 10..49 | trivial | trivial |
| 1.2.3 | 3×4 all-True bool | trivial | trivial |
| 1.2.4 | 3×3 with values 0..8 | trivial | trivial |
| 1.2.5 | Identity 3×3 (not taught) | trivial | trivial |
| 1.2.6 | 3×3×3 random | trivial | trivial |
| 1.2.7 | 1 on the border, 0 inside (numpy-100 #15) | easy | trivial |
| 1.2.8 | Zero padding (`np.pad`, not taught) | easy | trivial |
| 1.2.9 | Sub-diagonal 1..4 (`diagflat(k=-1)`) | easy | trivial |
| 1.2.10 | Checkerboard via slicing | easy | trivial |
| 1.2.11 | Checkerboard via `tile` | easy | trivial |
| 1.2.12 | 10 values in (0,1), both ends excluded | easy | trivial |
| 1.2.13 | Structured array of x,y over [0,1]² (numpy-100 #46; the grid resolution is unspecified) | medium | trivial |
| 1.3.1 | Read a CSV with missing values (`%%writefile` content differs slightly from the shown text; harmless) | medium | trivial |
| 1.3.2 | Save 3 random 5×5 matrices to HDF5 | easy | trivial |
| 1.3.3 | Load them and print shapes | easy | trivial |

**Assessment:** this is a recall and API drill. Every task is a one-liner that Copilot autocompletes from the markdown alone. Only these still teach something when AI is available:
- 1.2.10 and 1.2.11, *if* the task demands an explanation of why `Z[1::2, ::2] = 1` works;
- 1.3.1, *if* students must justify how missing values are treated.

---

## Week 06 – Indexing, views, linear algebra, array functions

### 06a_indexovani_rezani.ipynb (37 cells: 18 md / 19 code)
**Topics:**
1. 1D/2D indexing and slicing.
2. Dropping an index gives a lower-dimensional result.
3. Assignment into slices: scalar and array.
4. Negative indices and step.
5. Integer-array (fancy) indexing: repeats, negative indices, out-of-range (intentional error).
6. Paired 2D fancy indexing (intentional shape-mismatch error).
7. Boolean masks: full shape, and 1D along an axis.

Depth: solid basics.

**Valuable:** the intentional-error cells, which are clearly marked, and the point that `m[[0,1,2],[1,2,0]]` returns a vector of pairs rather than a submatrix.

**Problems:**
- "Slicing in NumPy works the same as for lists" is misleading: list slices copy, NumPy slices are views. It needs at least a forward reference to 06b.
- "Index arrays must therefore have the same length" is imprecise. They must be **broadcastable**, and the actual error message says exactly that ("could not be broadcast together"). This is a missed opportunity to connect to broadcasting.
- Missing:
  - combining masks with `&`, `|` and `~`, together with the operator-precedence pitfall (`a > 2 & a < 5`);
  - `np.where` and `np.nonzero`;
  - `np.ix_` for submatrix selection (the obvious next question after the pair-indexing example);
  - `...` (Ellipsis);
  - assignment through masks (`a[a<0] = 0`), the most common real use.

### 06b_view_a_copy.ipynb (15 cells: 6 md / 9 code)
**Topics:**
1. A slice is a view, and modifying it changes the original.
2. `flags`, `OWNDATA` and `base`.
3. A `np.shares_memory` table for slice, mask, fancy indexing, `np.diag` and `np.triu`. This is a good cell.
4. `reshape`/`ravel`/`flatten` and `base` (duplicated from 05b).
5. `None`-axis view.

Depth: solid but short.

**Valuable:** the `shares_memory` comparison cell is the best teaching cell in week 6. Keep it, and expand it into a prediction exercise.

**Problems:**
- `np.diag(a)` returns a **read-only** view. This is not mentioned in the lecture, yet `06_ukoly` 1.2.7 asks "change the first element of `d`, how does `a` change?". In NumPy 2.x this raises `ValueError: assignment destination is read-only`, which is a surprise that is never set up.
- "masking/fancy indexing typically returns a copy": it *always* returns a copy.
- Missing:
  - fancy-index *assignment* modifies in place, while chained `a[idx][0] = …` silently does not;
  - in-place `+=` vs rebinding `a = a + 1`;
  - function arguments are mutable arrays (side effects);
  - the connection to strides from 05a, e.g. why the transpose is a view and when `reshape` must copy (non-contiguous input). The latter is the key conceptual point and is absent.
- The `id(...)` printing (cell 6) is redundant next to `is`.

### 06c_linearni_algebra.ipynb (46 cells: 15 md / 31 code)
**Topics:**
1. Why vectorise (one paragraph).
2. Scalar ops.
3. Elementwise ops.
4. **Broadcasting: one example (`m1 * v1`) plus a doc link.** This is superficial.
5. `np.dot` and `@`.
6. Transpose, which is a view.
7. Complex numbers: `conjugate`, `real`/`imag`, `angle`, `abs`.
8. `linalg.inv`, `det`, `eig` and `svd`, one call each.

Depth: superficial for both the linear algebra and the broadcasting.

**Valuable:** the PEP 465 `@` mention and the "transpose is a view, conjugate is not" contrast.

**Problems:**
- **Misplaced and insufficient broadcasting.** It is the single most important NumPy concept for vectorised numerics and gets one cell inside "linear algebra". There are no rules (right-aligned shapes, size-1 stretching), no failing example, and no outer-product or pairwise-distance pattern, yet the exercises (Cauchy matrix, outer product via `newaxis`, distances) depend on it.
- `m1 = np.array([[n + m*10 for n in range(5)] for m in range(5)])` builds a matrix with a nested Python list comprehension, in a section titled "why vectorise". It is the perfect place to show `np.arange(5) + 10*np.arange(5)[:, None]`.
- `U, S, V = np.linalg.svd(M)` names the third output `V`, but NumPy returns **Vᴴ**. This is a factual trap for maths students who will reconstruct `U @ diag(S) @ V.T` and get it wrong. There is also no `full_matrices=False`.
- Comment on `np.dot(m1, v1)`: "vector and matrix multiplication", but it is matrix·vector.
- `np.angle(C+1)` comment: "values were purely complex" should be "purely imaginary".
- **Missing linear algebra that applied-math students need:**
  - `np.linalg.solve`, and the rule "don't compute `inv` to solve a system";
  - `norm`, `cond`, `matrix_rank` (needed by `06_ukoly` 1.3.7!), `lstsq`, `qr`, `cholesky`;
  - `eigh` for symmetric matrices;
  - batched `@` on 3D arrays, and `einsum`;
  - `np.allclose` instead of eyeballing "this should be the identity";
  - an ill-conditioned example (e.g. Hilbert matrix) to show rounding error. The current `inv(m2) @ m2` happens to give an exact identity, which teaches the wrong intuition.
- The note "for advanced linalg use SciPy" is fine, but `scipy.linalg` vs `numpy.linalg` is never revisited in week 8 (out of scope here, but worth checking).

### 06d_funkce_nad_poli.ipynb (49 cells: 16 md / 33 code incl. 1 empty)
**Topics:**
1. `sort`, `unique`, `argsort`.
2. `mean`, `std`, `var`, `min`, `max`, `sum`, `prod`.
3. `axis` for `sum` only.
4. `trace`, `cumsum`, `cumprod`.
5. Iteration over arrays.
6. Vectorising a scalar function: `np.vectorize` vs a rewrite with comparisons, plus `%timeit`. This part is solid and good.
7. `any`/`all` in `if`.
8. `np.add.at` vs a Python loop, with 1e6 iterations.

Depth: superficial to solid.

**Valuable:**
- The Heaviside example, `np.vectorize` (a convenience, not a speed-up) vs real vectorisation, with timing.
- `np.add.at` with an explanation of repeated indices. This is a genuinely non-obvious, applied-relevant topic (FEM assembly, histogramming).

**Problems:**
- `axis` is shown only for `sum`. `keepdims`, `argmax`/`argmin`, `np.where`, `np.clip`, the nan-aware functions (`nanmean`), `np.isclose`/`allclose` and `np.bincount` (the faster alternative to `add.at` for 1D) are all missing.
- `np.std` and `np.var` are shown without `ddof`. Population vs sample variance is relevant to students who take statistics.
- The concept of a **ufunc** (elementwise, broadcasting, `out=`, `.reduce`/`.accumulate`/`.at`) is never named, although `np.add.at` is a ufunc method. Naming it would unify the whole lecture.
- The `np.add.at` loop vs vectorised comparison has no timing, unlike the Heaviside one. `np.heaviside` exists and could be mentioned.
- Legacy random API in 3 places, and a trailing empty cell.

### 06_ukoly.ipynb (70 cells, 35 empty code cells; no checks)
| # | Task | Diff. | AI |
|---|---|---|---|
| 1.1.0 | Create `a` = 1..10 and a 3×3 `b` | trivial | trivial |
| 1.1.1–1.1.9 | 3rd–4th element, even numbers, reverse, 2nd row, diagonal, set element, `>5`, mask `<3`, apply mask | trivial | trivial |
| 1.2.1–1.2.4 | Row slice `b`, modify it, explicit copy `c`, modify it, observe `a` | easy | trivial |
| 1.2.5 | Do `b` and `c` share memory? | easy | trivial |
| 1.2.6–1.2.7 | `d` = diagonal of `a`, modify it. **Raises ValueError (read-only view)**, which the lecture does not prepare for | easy | trivial (an AI would explain it) |
| 1.2.8 | Transpose: view or copy, via `base` | easy | trivial |
| 1.3.1 | 5×3 @ 3×2 | trivial | trivial |
| 1.3.2 | Cartesian to polar for 10×2 (numpy-100 #44) | easy | trivial |
| 1.3.3 | Cauchy matrix (numpy-100 #47) | easy–med | trivial |
| 1.3.4 | "Distance for each point" in (100,2). **Ambiguous:** the original numpy-100 #52 means *pairwise* distances, but the Czech wording reads as distance from the origin | easy/med | trivial |
| 1.3.5 | Verify (AB)ᵀ = BᵀAᵀ empirically | easy | trivial |
| 1.3.6 | Outer product via `newaxis`, check with `np.outer` | easy | trivial |
| 1.3.7 | Rank of a 5×6 matrix filled with 0..29, **and explain why** (answer: 2) | medium | partially (the explanation can be generated, but it is a good oral question) |
| 1.4.1–1.4.2 | min/max of 10×10, mean of 30 | trivial | trivial |
| 1.4.3 | Which of `Z**Z`, `Z<-Z`, `Z<Z>Z`… are valid (numpy-100 #27) | medium | trivial |
| 1.4.4 | NaN/inf/0.3==3*0.1 results (numpy-100 #8-ish) | medium | trivial |
| 1.4.5 | `0/0`, `0//0`, `nan.astype(int)` (gives an undefined value such as −9.2e18 plus a RuntimeWarning) | medium | trivial |
| 1.4.6 | Common values (`intersect1d`, not taught) | easy | trivial |
| 1.4.7 | In-place `((A+B)*(-A/2))` via `out=` (numpy-100 #35, requires ufunc `out=`, not taught) | medium | trivial |
| 1.4.8 | Sort a random vector | trivial | trivial |
| 1.4.9 | +1 at repeated indices (`add.at`/`bincount`). The text says "take the given vector", but no vector is given | medium | trivial |

**Assessment:** 1.2.x (view/copy prediction), 1.3.7 (rank reasoning), 1.4.4–1.4.5 (float semantics) and 1.4.9 still teach something *if* they are converted to "predict first, then run, then explain". As written, they are copy-from-AI one-liners.

### DU3.ipynb (11 cells; graded 10 b + 2 b bonus)
**Part 1: integer spiral** (counter-clockwise, 1 in the centre).
- A loop-based reference `integer_spiral(n)` is given; its counter-clockwise direction was verified correct.
- The student must write `integer_spiral_numpy(n)` under strict constraints: one loop, exactly 4 slice assignments per ring, `np.arange`, step `-1`, a zero border trimmed at the end.
- Then compare speed with `%timeit` at n = 101, 1001 and 10001.
- Difficulty: medium. It requires careful index bookkeeping and exercises exactly the week's skill (slice assignment with negative steps).
- **AI:** partially to trivially solvable. A current LLM produces a correct ring-based version in one shot, and the constraints are checkable by reading. The constraints still make an oral defence meaningful.
- **Issues:**
  - The reference runs at about 0.34 s for n = 1001, so **about 35 s per call for n = 10001**. `%timeit` with default repeats then takes about 4 minutes, and a 10003² float64 array is about 800 MB per call. This is heavy for Codespaces, so `-n1 -r1` should be prescribed or n = 10001 dropped.
  - The reference returns floats (`np.zeros` default) for an "integer" spiral.
  - No equality check is provided, so students must write their own `np.array_equal`.

**Part 2: Mandelbrot set** with `mgrid`/`meshgrid`, vectorised complex iteration, a `divergence_matrix` of iteration counts, and `imshow`.
- Difficulty: easy to medium.
- **AI: trivial.** It is one of the most common example programs in existence.
- **Issues:**
  - The naive implementation overflows (`RuntimeWarning: overflow`/`invalid` as |z|→inf). Masking or clamping diverged points is not mentioned, although it is a real numerical lesson.
  - The template calls `plt.imshow(divergence_matrix)` without `extent` or `origin`, and `mgrid` index order often leads to a transposed or flipped image. The "should look like the picture" criterion encourages fiddling rather than understanding the axis convention.

**Bonus:** Julia set (trivial given Mandelbrot), Ulam prime spiral (easy given part 1 plus a sieve).

**Admin text:**
- It mentions "Bard", which is outdated.
- The AI policy is "you may use it, but must understand; inability to answer may lead to 0 b".
- The submission repo `vvp-DU` **must be public**, so every student's solutions are visible to all others.

---

## Week 07 – Matplotlib

### 07a_graf_funkce.ipynb (28 cells: 15 md / 13 code)
**Topics:**
1. What Matplotlib can do.
2. The object model: Figure / Axes / Line2D / Text.
3. `fig.add_axes`.
4. pyplot `plt.plot` shortcut.
5. `plt.subplots`, multiple series.
6. Multiple x,y pairs in one call.
7. Column-matrix plotting with `tile`/`hstack`.
8. Axis labels and title.
9. Text objects (`set_fontsize`, `set_color`, `set_fontname`).
10. `savefig` to PNG/SVG/PDF with `dpi`, `bbox_inches`, `transparent`.
11. `IPython.display.Image`.

Depth: solid introduction.

**Valuable:**
- Introducing the object model first, and showing that `plot` returns `Line2D` objects and `set_title` returns a `Text`.
- The `savefig` variants.
- The column-wise plotting cell, which links back to NumPy shapes.

**Problems:**
- The OO and pyplot interfaces are taught **in parallel, with every example duplicated** ("the same via `plt`"), but it never says which to prefer or why (the Matplotlib docs recommend explicit `fig, ax = plt.subplots()`). This duplication repeats through 07c and 07d.
- The first example uses `fig.add_axes((0.1,0.1,0.8,0.8))`, which is the least common way to start.
- `set_fontname('Noto Sans')` and `fontname='Nimbus Roman'` are platform-specific fonts and give `findfont` warnings on systems without them.
- `import math` is unused here and only used elsewhere for `math.pi`, mixed inconsistently with `np.pi`.
- Writes `filename*.png/svg/pdf` into the repo directory.

### 07b_vice_grafu_a_os.ipynb (15 cells: 8 md / 7 code)
**Topics:** inset axes via `add_axes`, `subplots(1,3)` in a loop with `tight_layout`, `subplot2grid`, `twinx`, `twiny`. Depth: solid but short.

**Valuable:** the inset axes, and `twinx` with coloured labels.

**Problems:**
- In the `subplot2grid` cell, the comments describe `rowspan=2` for `ax1`, but the code has only `colspan=3`. Comment and code disagree.
- `GridSpec` is linked but not shown.
- Missing:
  - `sharex`/`sharey`;
  - `layout="constrained"` (the modern replacement for `tight_layout`);
  - `plt.subplot_mosaic` (Matplotlib ≥3.3, the clearest way to make complex layouts);
  - `fig.suptitle`;
  - iterating `axes.flat` for 2D grids, which is needed by `07_ukoly` 1.2.1.
- `fig = plt.figure()` followed by `plt.subplot2grid` mixes the interfaces again.

### 07c_formatovani_grafu.ipynb (31 cells: 15 md / 16 code)
**Topics:**
1. `set_xlim`/`set_ylim` and `axis('tight')`.
2. Log scales, each one shown via OO and via pyplot.
3. `figsize`/`dpi`.
4. Font family, style and weight.
5. Mathtext `$…$` and raw strings, with an intentional broken-escape example.
6. `usetex`, guarded by `shutil.which("latex")` and restored afterwards (good).
7. `plt.rc` global parameters.

**Valuable:**
- The **raw-string / escape-sequence demonstration** (`"\alpha"` vs `r"\alpha"`), which teaches Python as well as plotting.
- The `usetex` guard with state restore.

**Problems:**
- The log-scale examples plot `x**2 - 1` over `x ∈ [-1, 5]` right after saying that "only positive values make sense". Negative and zero values are silently dropped, with no comment, which is confusing.
- **Global-state leak:** cell 29 sets `plt.rc('lines', linestyle=':')`, a gray axes facecolor, green labels and so on, and **never resets them**. Cell 30 and anything else run in the same kernel inherit them. The fix is `with plt.rc_context({...}):` or `mpl.rcdefaults()`, which is also the right lesson to teach.
- `ax.legend(loc=2)` uses the legacy numeric code; the string form should be preferred.
- Redundant pyplot duplicates (cells 6 and 13).
- No `plt.style.use` / `plt.style.available`, although this is the natural place for it.

### 07d_barvy_a_styly.ipynb (30 cells: 18 md / 12 code)
**Topics:**
1. Format strings (`'b.-'`).
2. `color` by name or hex, and `alpha`.
3. Line width and style, `set_dashes`, markers and marker colours (one big showcase cell).
4. `set_xticks`/`set_xticklabels` with LaTeX labels.
5. Legend via `label` vs `legend(labels=…)`, and `loc` including a tuple.
6. Grid styling.
7. `ax.text` in data coordinates.

Depth: solid reference.

**Valuable:** the line/marker showcase cell, which is a good visual cheat-sheet, and the LaTeX tick labels.

**Problems:**
- The **README promises "styly a barevné mapy" (styles and colormaps), but there is no colormap content at all.** Colormaps appear only incidentally in 07e and 07f, mostly as `cmap="jet"`. There is no discussion of sequential, diverging and qualitative maps, perceptual uniformity or colour-blind safety, which is important for scientific figures.
- The comment lists `'steps'` as a linestyle. It is a *drawstyle*. The comment also contains typographic quotes and an en-dash (`‘-‘, ‘–’`), pasted from the web, and these are not valid style strings.
- Legend labels `"x^2"` are not wrapped in `$…$`, so they render literally, which is inconsistent with 07c.
- `set_xticks` + `set_xticklabels` should use the modern single call `ax.set_xticks(ticks, labels=…)` (≥3.5).
- `fig.add_axes((0,0,1,1))` puts axes edge-to-edge, so tick labels are cut off on `savefig` without `bbox_inches='tight'`.
- Missing: `ax.annotate` with arrows, and `transform=ax.transAxes` for text placed relative to the axes.

### 07e_dalsi_2d_grafy.ipynb (23 cells: 12 md / 11 code)
**Topics:**
1. `scatter`, `step`, `bar`, `fill_between` in one row.
2. `hist`.
3. Polar spiral.
4. Field z = f(x,y): `pcolormesh`, `pcolor` with `vmin`/`vmax`, `imshow` with `extent`.
5. `imshow` vs `pcolormesh` on a non-uniform grid (good).
6. `contour`, `contourf`, `clabel`.

Depth: solid overview.

**Valuable:** the non-uniform-grid comparison (imshow vs pcolormesh), and contour combined with contourf and clabel.

**Problems:**
- `import numpy.random as random` shadows the stdlib `random` name and uses the legacy API. `n` is reused for both an index array and the random data.
- `cmap="jet"` is used repeatedly (4×). Matplotlib itself discourages it, and it should be used as the counter-example, not the default.
- **The `imshow(Z, extent=(3,5,1,4))` cell is misleading:**
  - there is no `origin='lower'`, so the image is vertically flipped relative to the `pcolormesh` of the same `Z` just above it;
  - the extent is arbitrary and does not match the data domain [0,6]².

  The row-0-at-top convention is the most common imshow bug (it also hits DU3 Mandelbrot) and should be taught explicitly.
- `fig, ax = plt.subplots()` followed by `plt.imshow` / `plt.colorbar` mixes the interfaces.
- **Missing plots that matter for science:**
  - `errorbar`;
  - `semilogy`/`loglog` for convergence plots (very relevant to numerical-methods students);
  - `quiver`/`streamplot` for vector fields and ODEs;
  - `matshow`/`spy` for matrices (sparse in week 8);
  - box/violin plots.

### 07f_3d_grafy.ipynb (22 cells: 13 md / 9 code)
**Topics:** `projection='3d'`, `plot_surface` with `rstride`/`cstride`/`cmap` and a colorbar, `plot_wireframe`, a backends list, `%matplotlib widget` with try/except fallback, an interactive 3D example, and links to Plotly, Bokeh, HoloViews and PyViz. Depth: superficial.

**Valuable:** the `%matplotlib widget` demo, since interactive rotation of 3D is the main reason to show it. `ipympl` is in the devcontainer requirements.

**Problems:**
- **Broken cell:** `print(matplotlib.rcsetup.all_backends)` gives `AttributeError` on Matplotlib 3.11. It was deprecated in 3.9 and has been removed. Replacement: `matplotlib.backends.backend_registry.list_all()` or `list_builtin()`. This was confirmed by executing the notebook.
- `Z = Z.T` after `meshgrid` transposes the data so that it no longer corresponds to `X, Y`; the plot shows f(y, x). It only "works" because the grid is square. This is a factual error that teaches the wrong mental model of meshgrid indexing.
- `from mpl_toolkits.mplot3d import Axes3D` is imported twice and has been unnecessary since 3.2.
- `rstride`/`cstride` are legacy; `rcount`/`ccount` are preferred.
- `cmap="jet"` and `cmap='hot'`.
- `%matplotlib widget` switches the backend for the rest of the session, and switching back is not shown.
- The "3.1 Vzhled grafů" heading has no content.
- Missing: `view_init`, parametric 3D curves (`ax.plot(x,y,z)`, e.g. a helix or ODE trajectory), `scatter` in 3D, `plot_trisurf`, and **animation (`FuncAnimation`)**, which is the most useful extra for simulation-oriented students. Seaborn is installed (requirements) but never mentioned.

### 07_ukoly.ipynb (23 cells, 9 empty code cells; no checks)
**Structural bugs:**
- Task 1.1 has an **empty markdown cell** (cell 2) where a code cell should be.
- Task 1.2.2 has **no answer cell at all**.

| # | Task | Diff. | AI |
|---|---|---|---|
| 1.1.1 | sin on [−2π,2π], red lw=3, 10×5 in, labels, title, save `graf.pdf` tight | easy | trivial |
| 1.2.1 | n×n grid; subplot (i,j) plots sin(i·x) against sin(j·x). These are Lissajous figures, but this is not said; the wording is confusing | medium | trivial |
| 1.2.2 | sin(x) and 100^sin(x) on twin y-axes | easy | trivial |
| 1.3.1 | x², x³ on [1,10], limits, log x, size, monospace labels 15 pt. The labels "čas [s]" and "amplituda [m]" are copy-pasted nonsense for x²/x³ | easy | trivial |
| 1.4.1 | sin (red) and e^{−x} (blue dotted), legend upper-right, grid, π-multiple ticks with LaTeX labels | easy–med | trivial |
| 1.5.1 | Gaussian scatter, small markers, alpha 0.1, varying N | easy | trivial |
| 1.5.2 | Polar rose r = 2 sin 3θ. A negative r is a subtle point that is not mentioned | easy | trivial |
| 1.5.3 | `pcolormesh` of sin x sin y plus 5 contours | easy | trivial |
| 1.5.4 | Histogram of random data | trivial | trivial |
| 1.6.1 | Wireframe of sin(r)/r. **0/0 at the origin** for even grids, which is a good numerical pitfall that is not mentioned | easy | trivial |
| 1.6.2 | Surface of cos(r) | easy | trivial |

**Assessment:** every task is a specification-to-code translation, which is exactly what AI assistants do best. Plots cannot be checked automatically in the current form. What still teaches something: 1.2.1 (if the student must explain the shapes), 1.5.1 (overplotting and why alpha helps), and 1.6.1 (handling the singularity).

### DU4.ipynb (7 cells; graded 10 b + 2 b bonus)
**Part 1: "Spinograf"** (the correct name is **Spirograph**; in Czech, "spirograf". The misspelling is consistent throughout.)
- Plot the hypotrochoid for (R,r,d) = (10,3,1) and (7,2,5) as a closed curve with a thin blue line.
- The full derivation of the parametric equations is given in the text and is mathematically correct (φ = −θ(R−r)/r).
- The only thinking left is the closure period: θ ∈ [0, 2π·r/gcd(R,r)]. The text also assumes integer radii without saying so.
- Difficulty: easy. **AI: trivial.**

**Part 2: "Prvočíselná spirála"**, sunflower (Vogel) points using the golden angle π(3−√5), then only the prime-indexed points.
- Difficulty: easy, plus a small sieve.
- **AI: trivial.**
- **Ambiguity:** "first N primes" vs "the primes among the first N points".
- **Naming clash:** DU3 bonus 2 is *also* called "prvočíselná spirála" but means the Ulam spiral.

**Bonus:** epitrochoid (rolling outside, which is a sign change and trivial) and rolling around a regular n-gon. The n-gon case is genuinely non-trivial geometry: piecewise straight segments plus pivoting at corners. It is the only item in DU4 that an AI does not reliably get right in one shot. **AI: partially.**

**General:** there are no checks and the grading is visual. The homework barely uses week-7 skills beyond `plot`/`scatter` and `set_aspect`, and it does not test layouts, colormaps or labelling.

---

## Overall assessment for weeks 05–07

### Pedagogical progression
ndarray object and dtypes (05a) → creation (05b) → file I/O (05c) → indexing (06a) → view/copy (06b) → arithmetic, broadcasting and linalg (06c) → reductions and vectorisation (06d) → Matplotlib basics, layout, formatting, styling, 2D field plots and 3D (07a–f).

The order is reasonable as an *API tour*. However:
- **There is no unifying numerical thread.** Nothing in weeks 5–7 is computed for an applied-math reason: no discretisation, no error plot, no convergence study, no linear system from a real problem.
- **Conceptual cores are under-taught and API surface is over-taught.** Broadcasting gets 1 cell. Float precision gets 0 cells. The memory model (strides → views → contiguity) is spread over 05a, 06b and 06c without being connected. Meanwhile there are ~15 cells on fonts, dashes and marker colours.
- File I/O (05c) interrupts the NumPy core between creation and indexing. It would fit better after indexing, or next to pandas in week 9.

### Gaps (by priority for an applied-math audience)
1. **Broadcasting:** rules, failure cases, and the outer/pairwise patterns (distance matrices, Cauchy, Vandermonde).
2. **Floating point and dtypes:** eps, rounding, `isclose`/`allclose`, overflow, NaN propagation, NEP 50 promotion, and the NumPy 2 scalar repr.
3. **Numerical linear algebra:**
   - `solve` vs `inv`, `norm`, `cond`, `lstsq`, `eigh`, `matrix_rank`;
   - the correct SVD outputs (Vᴴ);
   - an ill-conditioned example;
   - batched `@` and `einsum`.
4. **Modern randomness:** `np.random.default_rng(seed)`, reproducibility, and Generator methods. This should be used course-wide; weeks 8 and 11 already partly do.
5. **ufuncs** as a concept (`out=`, `reduce`, `accumulate`, `at`), plus `where`, `argmax`, `keepdims`, `bincount`.
6. **Masks with `&`, `|`, `~`, and assignment through masks; `np.ix_`.**
7. **Scientific plotting:** errorbar, log-log convergence plots, quiver/streamplot, colormap choice (viridis vs jet, diverging maps), `imshow` origin/extent conventions, `constrained` layout, `subplot_mosaic`, `rc_context`/style sheets, animation.
8. Reproducible figure workflow: a function that takes data and returns `fig`, `savefig` for papers, closing figures.

### Overlaps and redundancy
- `reshape`/`flatten`/`ravel` with the identical `m1` cells appear in 05b and again in 06b.
- The matplotlib teaser in 05b §1.8 duplicates 07a.
- In 07a, 07c and 07d, each example is duplicated in pyplot and OO style. This could be about 25 % shorter with one interface plus one comparison cell.
- The "prvočíselná spirála" name is used for two different things (DU3 bonus Ulam, DU4 sunflower primes).
- `meshgrid` appears in 05b, 07e and 07f. This is fine, but the indexing convention (`indexing='xy'` vs `'ij'`) is never explained, which causes the `Z = Z.T` bug in 07f and the orientation trouble in DU3.

### Errors and outdated items (fix list)
| Where | Issue | Fix |
|---|---|---|
| 05_ukoly 1.1.7 | `np.string_` removed in NumPy 2 | `np.bytes_` / `'S10'` or `'U10'` |
| 07f cell 12 | `matplotlib.rcsetup.all_backends` → AttributeError (Matplotlib ≥3.11) | `matplotlib.backends.backend_registry.list_all()` |
| 07f cell 5 | `Z = Z.T` breaks X/Y/Z correspondence | remove |
| 06c cell 45 | `U, S, V = svd(M)`: third output is Vᴴ | rename to `Vh`, show reconstruction with `allclose` |
| 06b / 06_ukoly 1.2.7 | `np.diag` gives a read-only view; the task raises ValueError unannounced | explain `flags.writeable`, or use `np.diagonal(a).copy()` vs slicing `a.flat[::n+1]` |
| 06a | "same as lists" (slicing), "index arrays must have same length" | views; broadcastable shapes |
| 07c cell 29 | `plt.rc` global changes never reset | `plt.rc_context` |
| 07c log-scale cells | negative data on log axes silently dropped | use positive data or explain `nonpositive` |
| 07e cell 16 | `imshow` without `origin='lower'`, arbitrary extent | fix and use it as a teaching point |
| 07b cell 10 | comment/code mismatch (`rowspan=2`) | fix comment |
| 07d cell 10 | `'steps'` listed as linestyle, smart quotes | drawstyle; ASCII quotes |
| 06c cells 33, 20 | "čistě komplexní" → "ryze imaginární"; "vektoru a matice" → "matice a vektoru" | wording |
| everywhere | legacy `np.random.*`, `cmap="jet"`, `Axes3D` import, `rstride`, `loc=2`, `set_xticklabels` | `default_rng`, viridis/cividis, rcount, string loc, `set_xticks(…, labels=)` |
| 07_ukoly | missing code cells (1.1, 1.2.2); nonsense axis labels in 1.3.1 | restructure |
| DU3 | `%timeit` at n=10001 ≈ 4 min and 800 MB | `-r1 -n1` or cap n at 2001 |
| DU4 | "spinograf" → "spirograf"; prime-spiral ambiguity | wording |
| DU3/DU4 header | "Bard" | update the AI policy text |
| 05c, 07a, 07c | notebooks write output files into the repo | write into `tmp/` or `outputs/`, or add a `.gitignore` |

### Recommended keep / rework / drop
**Keep (with minor edits):**
- 05a structured dtype and `astype` vs `view`;
- 05b grid constructors (meshgrid/mgrid/ogrid);
- 06a intentional-error cells;
- 06b `shares_memory` table;
- 06d Heaviside vectorisation with timing, and `np.add.at`;
- 07a object model and `savefig`;
- 07b inset and `twinx`;
- 07c raw-string/mathtext demo and the `usetex` guard;
- 07d line/marker showcase (as a cheat-sheet);
- 07e non-uniform-grid imshow vs pcolormesh, and contour + clabel;
- 07f widget backend demo;
- DU3 Part 1 (constrained slice-assignment spiral);
- 06_ukoly 1.3.7 (rank reasoning).

**Rework:**
- 05a: replace uninitialised `np.ndarray` demos with a dedicated "floating point and dtypes" section, including NumPy 2 promotion.
- 06c: split into (a) **broadcasting** as a full lecture with rules, diagrams and pairwise patterns, and (b) **numerical linear algebra** (solve, norm, cond, lstsq, eigh, SVD done right, conditioning demo). Move the complex-number material to 05a or 06d.
- 06d: frame it around ufuncs and reductions with `axis`/`keepdims`, and add `where`/`argmax`/`isclose`/`bincount`.
- 06b: connect it to strides and contiguity, and add the chained-indexing and in-place pitfalls.
- Week 7: choose the OO API as the default and show pyplot once. Merge 07c and 07d into "anatomy of a publication-quality figure". Add a real colormap section. Add errorbar, log-log convergence and quiver to 07e. Add a 3D parametric curve and a short `FuncAnimation` to 07f.
- 05c: add `savez`, `genfromtxt` options and HDF5 attributes/groups. Consider moving it to the end of week 6 or to week 9 with pandas.
- Exercise notebooks: convert to "predict → run → explain" format with `assert`-based self-checks (e.g. `np.testing.assert_allclose`) and hidden or extended tests for the graded parts.

**Drop or shrink:**
- `help(np.ndarray)`, `dir(A)`, `print(A.data)`, the `%pip`/`%conda` install cells, `%less`;
- duplicated reshape cells;
- pyplot/OO duplicate cells;
- the font-name demos (platform-specific);
- `subplot2grid` (replace with `subplot_mosaic`);
- the numpy-100 trivia (1.4.3 operator validity) unless it is turned into an explanation task;
- the empty "3.1 Vzhled grafů" heading.

### Notes on the homework and exercise system (weeks 5–7)
- **Exercise notebooks** are ungraded drill lists without feedback. With AI assistants they are effectively solved by tab-completion. Most are numpy-100 items with public solutions. Recommended changes:
  - give each task a self-check (`assert`/`np.testing`) so students get feedback;
  - replace a third of the tasks with "predict the output / shape / whether memory is shared, then verify" items, where the learning is in the prediction;
  - add "here is AI-generated code with a subtle bug (view vs copy, broadcasting shape, `imshow` origin, `inv` instead of `solve`); find and fix it" tasks. These directly train the skill students need with AI.
- **DU3/DU4** are graded by a human reading a public GitHub repo the day before class, with no automated tests.
  - The public-repo requirement makes copying trivial.
  - The "you must be able to explain it" clause is the only AI safeguard and is not operationalised (when, how many students, which questions?).
  - Mandelbrot, Spirograph and the sunflower/prime plot are fully AI-solvable from the given formulas.
  - The constrained spiral (DU3 Part 1) and the polygon-rolling bonus (DU4) are the only parts with resistance.
- **Suggestions for the redesign:**
  - grade with a **pytest/CI check** on functions with specified signatures (e.g. `integer_spiral_numpy(n)` equals the reference for many n, plus a timing threshold);
  - add a **short written reflection** or **in-class oral check** on one design decision;
  - use tasks whose correctness needs a *numerical judgement*, e.g. "plot the error of your iteration vs n on log-log axes and estimate the order", "explain why your Mandelbrot code emits overflow warnings and fix it", or "solve this ill-conditioned system with three methods and compare residuals";
  - consider private Classroom repos instead of a public `vvp-DU`.
- There is no homework in week 5. DU3 (week 6) mixes NumPy (spiral) and visualisation (Mandelbrot `imshow`) *before* Matplotlib is taught in week 7. DU4 (week 7) tests almost none of week 7's distinctive content (layouts, colormaps, twin axes, 2D fields). Aligning each DU with its week, or making one combined NumPy+Matplotlib project across weeks 6–7, would be cleaner.
