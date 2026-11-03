# Review: Week_08 – Week_10 (SciPy, SymPy, pandas, code quality / tooling)

Scope: every notebook and source file in `Week_08/`, `Week_09/` and `Week_10/`, including `DU5.ipynb`, the data files (`butterfly_noise.wav`, `aku.csv`, `imdb_top_10000.txt`), `Week_10/mujbalik/` and `Week_10/ukol_jednotkove_testy/`.

Method: I read all cells. I also ran **copies** of the lecture notebooks in a scratch directory against the repo `.venv` (Python 3.14.7, NumPy 2.5.4, SciPy 1.18.1, SymPy 1.14.0, pandas 3.1.0, pytest 9.2.0, mypy 2.4.1, Sphinx 9.2.0). The repository itself was not modified. All lecture notebooks in weeks 8–9 run end to end without exceptions. The findings below come from reading the cells and from those runs.

---

## 0. Inventory at a glance

| Notebook | Cells | Topic | Depth | Outputs stored |
|---|---|---|---|---|
| 08a_scipy_uvod | 4 | What SciPy is, `dir(sp)`, list of modules for the week | superficial | no |
| 08b_special | 10 | `scipy.special`: list of functions, Bessel values, plot, `jn_zeros` | superficial | no |
| 08c_sparse | 27 | Sparse formats (COO/CSR/CSC/LIL), conversion, duplicate summing, `diags`, `spsolve`, `splu`, triangular solves, `eigsh` | solid | no |
| 08d_fftpack | 13 | Synthetic signal + noise, FFT spectrum, threshold denoising, `Audio` | solid (one example) | no |
| 08e_optimize | 11 | `fmin`, `fminbound`, `minimize` with bounds, `fsolve`, `root_scalar` with bracket | superficial | no |
| 08f_interpolate | 15 | `interp1d` linear/cubic on noisy data, `np.polyfit` | superficial | no |
| 08g_integrate | 15 | `quad` (finite, infinite limits), `odeint` on the linear pendulum compared with the analytic solution | superficial–solid | no |
| 08_ukoly | 39 | 13 exercise tasks over all modules | — | no |
| DU5 | 11 | Graded: assemble a 2D grid adjacency (Laplacian-like) sparse matrix, solve, eigenvectors; bonus: vectorised assembly | solid | no |
| 09a_sympy_symboly | 13 | `Symbol`, assumptions, `symbols` | superficial | no |
| 09b_sympy_vyrazy | 22 | SymPy number types, `Expr`, printing, `subs`, `evalf`/`N` | solid | no |
| 09c_sympy_upravy | 18 | `expand`, `factor`, trig/log expand, `simplify`, role of assumptions | solid | no |
| 09d_sympy_derivace_a_integraly | 14 | `diff` (incl. mixed), `integrate` (indefinite, definite, improper with a positive parameter) | superficial | no |
| 09e_sympy_rovnice | 18 | `Eq`, `solve`, systems, `solveset`, parametric solutions, P1 basis function on a triangle | solid | no |
| 09f_sympy_generovani_kodu | 20 | `lambdify` (+`cse`, `modules`), `inspect.getsource`, `codegen` to F95/C/Octave, large camera-projection example | solid | no |
| 09g_pandas | 61 | IMDB top-10000: `read_csv`, cleaning, indicator columns, `describe`, seaborn plots, masks, aggregation, `groupby`, per-genre histogram grids | solid (but dated idioms) | no |
| 09_ukoly | 15 | 14 SymPy tasks + 3 pandas tasks | — | no |
| 10a_type_hints | 43 | Annotation syntax, builtins, `typing` (`Union`, `Optional`, `Literal`, `Annotated`), aliases, `TypeVar`, `NDArray`, runtime annotations, forward references | solid | no |
| 10b_navyky | 33 | PEP 8 naming, 4 docstring styles, DRY, KISS (naming, decomposition, nesting, comments), YAGNI, LoD | solid (but example-light at the end) | no |
| 10c_jednotkove_testy | 23 | `unittest` on `Auto` (red → green), the same tests in `pytest`, VS Code testing, `mypy` | superficial–solid | no |
| 10d_venv | **1** | `python -m venv`, activate/deactivate, VS Code interpreter selection | superficial | — |
| 10e_baliky | **3** | Project layout, `__init__.py`/`__all__`, `setup.py`, `pip install .`, `twine upload` | superficial | — |
| 10f_sphinx | 20 | Full scripted Sphinx workflow: clean, venv, quickstart, apidoc, `conf.py`, `.rst`, build | solid (procedural) | no |
| 10_ukoly | 34 | 11 typing tasks, 5 refactoring ("habits") tasks, 1 unit-test task | — | no |
| mujbalik/ | 4 .py + test + examples.ipynb (19 cells) + README | Demo "library" package (books, readers, loans) | — | no |
| ukol_jednotkove_testy/statistiky.py | 16 lines | Buggy `prumer`, `median`, `rozptyl` for the test task | — | — |

Cross-cutting observations:
- **No notebook in scope has stored outputs.** This suits a live session, but on GitHub students who read later see no plots, no rendered LaTeX (SymPy), no tables and no test runs. The DU instructions, by contrast, ask students to submit *with* outputs.
- Kernel metadata is mixed (3.11.8 in `examples.ipynb`, 3.13.2 and 3.14.2 elsewhere), which suggests partial re-saves.
- **Import aliases clash between weeks.** `sp` means `scipy` in week 8 but `sympy` in week 9. `spi` means `scipy.interpolate` in 08f and `scipy.integrate` in 08g (and again in 08_ukoly).
- Czech and English are mixed. Code comments, plot labels and some prose are in English: 08c LU part, 09f camera example, 09g plots, 10a `Literal` example.
- Tone throughout: short Czech explanations, then a code demo. Explanation is thin; the notebooks are essentially annotated API tours. There are no in-lecture exercises, no "predict the output" prompts and no discussion of when a method fails.

---

## 1. Week 08 – SciPy

### 08a_scipy_uvod (4 cells)
- Content: a one-line description of SciPy, `import scipy as sp`, `dir(sp)`, and the list of modules for the week.
- Value: almost none on its own. It could be merged into 08b or into a "SciPy map" cell.
- Problems:
  - It lists `scipy.fftpack` as *the* Fourier module, which is legacy (see 08d).
  - It omits the submodules most relevant to applied math: `scipy.linalg`, `scipy.stats`, `scipy.signal`, `scipy.spatial`, `scipy.ndimage`.
  - `dir(sp)` output is noise.

### 08b_special (10 cells)
- Content: a list of 12 common special functions, Bessel `jn`/`yn` values, a plot of J₀…J₉, `jn_zeros` with a residual check.
- Value: the residual check (evaluating the function at the computed zeros) is a good habit worth keeping. Vectorised ufunc evaluation is shown nicely.
- Problems:
  - **Factual error:** the list gives `legendre(n, x)` and `chebyt(n, x)`. The real signatures are `legendre(n, monic=False)` and `chebyt(n, monic=False)`, which return a polynomial object. Following the listed signature silently returns the *monic* polynomial: `legendre(2, 0.5)` → `x² − 0.3333`. The evaluating functions are `eval_legendre(n, x)` and `eval_chebyt(n, x)`.
  - `jn` is just an alias of `jv`. Current docs use `jv` and `yv` (or `spherical_jn`).
  - No link to *why* these functions matter: Bessel functions as solutions of the Laplace/wave equation in a cylinder, Legendre roots as Gauss quadrature nodes. 08_ukoly task 4.2 is in fact P₅ (see below), but nothing connects the two.
  - The notebook is very thin for a full lecture slot. `scipy.special` could be a 10-minute aside.

### 08c_sparse (27 cells) — strongest SciPy notebook
- Content:
  - Formats with their internal arrays (`data/indices/indptr`), conversion, LIL for incremental fill.
  - **Summing of duplicate COO entries, with an FEM motivation.** This is excellent and directly applied-math.
  - Tridiagonal `diags`, `spsolve`, `splu`, extraction of L, U and the permutation, a reconstruction check, two triangular solves, `lu.solve`, and `eigsh`.
- Value: the internal-format view, FEM-style assembly, the "factorise once, solve many" pattern and partial spectra are core skills to keep.
- Problems:
  - **Outdated API.** The whole notebook uses `csr_matrix`/`coo_matrix`/`lil_matrix` and `.todense()`, which returns `np.matrix`. Since SciPy 1.8, and as the recommended path in SciPy ≥1.14/1.15, the array API is `csr_array`, `coo_array`, `lil_array`, `sparse.eye_array`, `sparse.diags_array` and `.toarray()`. The `*` operator semantics differ between matrix and array, which deserves an explicit warning.
  - **`sparse.diags([-1, 2, -1], …)` emits a FutureWarning in SciPy 1.18** ("Input has data type int64, but the output has been cast to float64…"). Students see a warning in the first real cell of section 2.
  - **Markdown error:** section 1.5 says `sp.eye(n)` and `sp.diags(...)`, but `sp` is `scipy`, which has neither attribute (verified). It should be `sparse.eye`/`sparse.diags`, or better `eye_array`/`diags_array`. That section also has no code cell.
  - **The LU reconstruction is mathematically incomplete.** The notebook builds a single `P` from `perm_c` and checks `Pᵀ L U P = A`. SuperLU actually computes `Pr A Pc = L U`, with separate `perm_r` (row pivoting) and `perm_c`. The check passes only because, for this symmetric tridiagonal matrix, `perm_r == perm_c` (verified: both `[0 1 3 2 4]`). On a small nonsymmetric matrix the same recipe fails (verified). The triangular-solve demo has the same flaw. Either use both permutations, as in the SciPy docs, or state the restriction.
  - It never shows a *timing or memory* comparison against dense storage, which is the whole motivation for sparse matrices.
  - Iterative solvers (`cg`, `gmres`) are listed but never demonstrated, and there is nothing on preconditioning, `spy` plots or fill-in. For applied mathematicians, CG on the 2D Laplacian (which DU5 builds anyway) is the natural example.
  - Comments are in English in the LU part.

### 08d_fftpack (13 cells)
- Content: a synthetic 3-harmonic signal plus Gaussian noise, played with `IPython.display.Audio`; full two-sided magnitude spectrum; hard-threshold denoising (`|F| > 200`); inverse transform; replay.
- Value: hearing the signal is engaging and memorable, and the notebook explicitly calls the method "demonstrational". Keep the audio idea.
- Problems:
  - **`scipy.fftpack` is legacy.** The SciPy docs say new code should use `scipy.fft`. The notebook admits this but keeps fftpack "for continuity", which is not a reason in a redesign. The API is nearly identical, so migration is trivial.
  - It plots the full two-sided spectrum, including negative frequencies, without explaining them. `rfft`/`rfftfreq` and `fftshift` are not shown. Amplitude normalisation (N/2) is not explained, which is why the threshold `200` is a magic number that depends on N = 8000.
  - Uses legacy `np.random.randn`, whereas 08f uses `default_rng(42)`. There is no seed, so the plots differ on every run.
  - Missing for applied math: sampling theorem and aliasing, leakage and windowing, convolution theorem, `scipy.signal` (proper filters such as `butter` + `sosfiltfilt`, `welch`), and FFT for solving PDEs/convolutions.
  - The file and topic name "fftpack" should be renamed.

### 08e_optimize (11 cells)
- Content: a 1D multimodal function `10 sin x + 0.1x + 0.1x²`; `fmin` from two starting points (local minima); `fminbound`; `minimize(bounds=…)`; `fsolve`; `root_scalar(bracket=…)` after a plot-based search for a bracket.
- Value: "the starting point decides which local minimum you get" and "find a bracket visually first" are good messages.
- Problems:
  - **Only 1D.** `minimize` is "primarily for multivariate functions" but is never used on one. Missing:
    - `method=` choice;
    - gradients and Hessians (`jac=`), which pairs naturally with SymPy in week 9;
    - the `OptimizeResult` fields (`success`, `nfev`, `message`);
    - constraints;
    - global methods (`differential_evolution`, `basinhopping`, `shgo`).
  - **`curve_fit` / `least_squares` (parameter fitting) are absent from the entire course** (verified by grep). For applied-math students, nonlinear least squares is arguably the single most used `scipy.optimize` feature.
  - `fmin` (Nelder–Mead wrapper) and `fminbound` are old-style. Modern teaching uses `minimize_scalar` and `minimize(method="Nelder-Mead")`. `fsolve` versus `root`/`root_scalar` is not discussed.
  - No convergence or tolerance discussion: `xtol`, the residual printed as `-9.1e-13`, number of evaluations. Printing `x_min` gives `[...]` arrays, which is cosmetic.

### 08f_interpolate (15 cells)
- Content: `interp1d` linear and cubic through *noisy* samples of `sin`, then `np.polyfit` of degree 2.
- Problems:
  - **`interp1d` is marked "legacy"** in SciPy (verified in the 1.18 docstring). Modern equivalents are `np.interp`, `CubicSpline`, `make_interp_spline`, `PchipInterpolator` and `Akima1DInterpolator`; for 2D/ND, `RegularGridInterpolator` and `griddata`.
  - **Conceptual muddle.** It *interpolates noisy data*, which is exactly the case where interpolation is the wrong tool, and never says so. Then it fits a degree-2 polynomial to a sine on [0, 9] (a poor model) without comment. The interpolation-versus-approximation distinction is the key lesson here but is left implicit.
  - Uses `np.poly1d`/`np.polyfit`. NumPy recommends `np.polynomial.Polynomial.fit`, which is better conditioned through domain scaling.
  - Missing:
    - Runge phenomenon / Chebyshev nodes (a classic for applied math, and it connects to 08b);
    - spline boundary conditions;
    - smoothing splines (`make_smoothing_spline`);
    - extrapolation behaviour;
    - error versus h (convergence order).

### 08g_integrate (15 cells)
- Content: `quad` on ∫x and on the Gaussian over ℝ, with the error estimate; `odeint` on the *linearised* pendulum compared with the analytic cosine.
- Value: comparing against an analytic solution is the right habit. The `(val, abserr)` pattern is good.
- Problems:
  - **`odeint` is legacy.** Its own docstring says "For new code, use `solve_ivp`". The notebook acknowledges `solve_ivp` but does not use it.
  - The `f(y, t)` argument order of `odeint` is the opposite of `solve_ivp`'s `f(t, y)`, a classic trap that is not mentioned. **`solve_ivp` is not demonstrated anywhere in the course.**
  - The linear pendulum is too easy. There is no nonlinear pendulum (the obvious next step: the linearisation error grows with amplitude), no stiffness example (`Radau`/`BDF`/`LSODA`), no `rtol`/`atol` discussion, no events, and no measured error or convergence order.
  - Several functions are named but never used: `dblquad`/`tplquad`/`nquad`, sample-based `trapezoid`/`simpson`/`cumulative_trapezoid`. Gaussian quadrature is not linked to Legendre roots (08b, 08_ukoly, 09_ukoly).
  - `ylabel('Poloha')` (position) for an angle is a minor mislabel.

### 08_ukoly (39 cells, 13 tasks) — no checks anywhere (no asserts, no tests, no reference values)

| # | Task | Difficulty | Check | AI solves |
|---|---|---|---|---|
| 1.1.1 | Euler–Mascheroni γ via `digamma`, compare with the limit for n = 100, 1000, … | easy | none (true γ known) | trivial |
| 1.1.2 | Plot Beta(x, y) on [1,2]² | easy | visual | trivial |
| 1.2.1 | Build a given 4×4 CSR matrix from index/value lists | easy | none | trivial |
| 1.2.2 | `splu` once, solve for two right-hand sides | easy | none | trivial |
| 1.2.3 | Largest eigenpair (`eigsh`) | easy | none | trivial |
| 1.3.1 | Denoise the real recording `butterfly_noise.wav` (mono, 44.1 kHz, 7 s) by thresholding the FFT, then listen | medium | by ear | partially: code is trivial, but choosing the threshold and judging the result requires listening |
| 1.4.1 | Global maximum of `exp(−x²) − 1.1 exp(−(x−2)²)` | easy | plot | trivial |
| 1.4.2 | All roots of `7.875x⁵ − 8.75x³ + 1.875x` on [−1, 1] | easy–medium | none | trivial |
| 1.5.1 | Linear and cubic interpolation of 4 points + plot | easy | visual | trivial |
| 1.5.2 | Degree-2 least-squares polynomial for the same points | easy | visual | trivial |
| 1.6.1 | `quad` of x² on [1, 2] | trivial | analytic 7/3 | trivial |
| 1.6.2 | `quad` of e^(−x) on [0, ∞) | trivial | analytic 1 | trivial |
| 1.6.3 | Radioactive decay ODE with `odeint` | easy | analytic e^(−λt), not requested | trivial |

Notes:
- 1.4.2 is exactly 8·P₅/… (the roots are the Legendre P₅ roots ±0.906, ±0.538, 0), and 09_ukoly 1.1.5 asks for the roots of P₅ symbolically. This is a perfect hidden cross-link that is never made explicit.
- The FFT task loads data via `sp.io.wavfile` after only `import scipy as sp`. This works thanks to SciPy lazy loading, but `import scipy.io.wavfile` would be explicit.
- What still teaches with AI: the audio denoising (a judgement call), and possibly root finding *if* rephrased to "prove you found all roots" (bracketing, sign changes, verification). Everything else is a one-liner for any assistant. The exercises practise API recall, which is exactly the skill AI makes cheap.

### DU5.ipynb (graded, 10 + 2 bonus points)
Content: assemble the n²×n² matrix `I + ε·L`, where L is the 4-neighbour graph Laplacian of an n×n grid. The matrix is well specified, with a figure (attachment present) and an explicit n = 3 reference matrix.

| Task | Content | Difficulty | Check | AI solves |
|---|---|---|---|---|
| Úkol 1 | Assemble with `lil_matrix` in a double loop; print and plot for n = 3, plot for n = 100 | easy–medium | n = 3 reference matrix to compare by eye; no assert | trivial |
| Úkol 2 | Solve `A x = b` (b = central square), plot as grid; 3 eigenvectors for the largest eigenvalues, plot as grids | medium | visual only | trivial |
| Bonus | Vectorised COO/CSR assembly from index arrays (skeleton with TODO placeholders) | medium–hard for students | none ("compare with Úkol 1") | trivial |

Strengths:
- It is a genuine applied-math object: a discrete diffusion operator / implicit Euler step.
- The FEM-style assembly mindset (loop versus vectorised index arithmetic) is valuable.
- The reference matrix for n = 3 is good.

Problems:
- The notebook never says *what* the matrix is (a discrete Laplacian / implicit heat-equation step). Making that explicit would turn an index exercise into a modelling exercise.
- "Plot it as an image" for n = 100 invites `imshow(A.todense())`, a 10⁴×10⁴ dense array of 800 MB. It should suggest `plt.spy`.
- Eigenvectors for the **largest** eigenvalues of I + εL are the most oscillatory (checkerboard-like) modes. The *smallest* (smooth modes) are more instructive. They require `which='SA'` or shift-invert (`sigma=0`), which is a good lesson that is currently missed.
- **The bonus cell contains syntax errors by design** (`horizontal_up_idx = # TODO`). A student who skips the bonus but keeps the cell cannot satisfy "restart kernel and verify the notebook runs fully". The bonus skeleton is also so detailed (it prescribes `data_horizontal`, the `T.flatten()` trick and per-edge subtraction comments) that little design thinking remains.
- Uses the legacy `lil_matrix`/`csr_matrix` API.
- There are no automated checks. Easy invariants that students (or tests) could verify:
  - symmetry;
  - **every row sum equals 1** (diag 1 + kε minus k·ε);
  - nnz = n² + 4n(n−1);
  - five diagonals;
  - loop and vectorised versions agree.
- AI exposure: an assistant produces Úkol 1, Úkol 2 and the bonus in one prompt each. The disclaimer ("AI allowed but you must understand it, otherwise 0 b") relies entirely on oral spot checks.

---

## 2. Week 09 – SymPy and pandas

### 09a_sympy_symboly (13 cells)
- Content: `init_printing`, `Symbol`, assumptions (`real`, `positive`), `.is_real`, `.is_negative`, `b > 0`, `symbols`.
- Value: assumptions are introduced early, which pays off in 09c and 09d.
- Problems: very short. It overlaps 09b, which re-imports, re-initialises printing and re-defines `x`. `b > 0` evaluates to `True` only because of the assumption; that is worth saying explicitly. 09a and 09b could be merged.

### 09b_sympy_vyrazy (22 cells)
- Content: `Integer`, `Rational`, `sqrt(2)`, `pi`, `E`, `Float`, automatic sympification, the `Expr` hierarchy, the four printing modes (`print`/`pprint`/`display`/`latex`), `subs` (single and dict), `N`/`evalf`.
- Value: `latex()` output is useful for students who write LaTeX theses. Exact versus floating rationals is a core CAS concept.
- Problems:
  - It does not show the classic trap `x + 1/3`: Python evaluates `1/3` to a float before SymPy sees it, versus `sp.Rational(1, 3)` or `sp.S(1)/3`. This is the most common SymPy bug.
  - It does not show `==` (structural) versus `simplify(a − b) == 0` / `.equals()`.
  - `sp.Float(3.14)` without a precision argument hides float-to-decimal artefacts.

### 09c_sympy_upravy (18 cells)
- Content: `expand`/`factor`, trig expand, `expand(..., force=True)` for log/exp, `simplify`, and how assumptions change the result.
- Value: "simplify is heuristic, check the result" is the right message.
- Problems: no `trigsimp`/`powsimp`/`cancel`/`apart` (partial fractions, which matter for integration and Laplace transforms), no `collect`. The positive-assumption example produces `log(b^(−a)·x) + e²`, which is arguably *less* simple. Saying so would reinforce the message.

### 09d_sympy_derivace_a_integraly (14 cells)
- Content: `diff` (single and mixed third derivative), `integrate` (indefinite, definite, Gaussian with a positive parameter).
- Value: the output of ∫ sin(xy)cos(x) dx is a `Piecewise` with the special cases y = ±1. This is a great teaching moment about why CAS results branch, but the notebook does not comment on it.
- Problems:
  - Missing: `limit`, `series` (Taylor), `Derivative`/`Integral` unevaluated objects with `.doit()`.
  - Missing: **`dsolve`** (symbolic ODEs, the natural partner of 08g) and the gradient/Jacobian/Hessian (`Matrix.jacobian`, `hessian`). The latter would connect directly to 08e (supplying `jac=` to `minimize`/`root`).
  - The integral cases do not mention when SymPy fails or returns an unevaluated `Integral`.

### 09e_sympy_rovnice (18 cells)
- Content: `Eq` + `solve`, a nonlinear trig system, `solveset` for infinitely many solutions, a parametric `solveset` with an `a ≠ 0` condition, and a linear P1 basis function on a triangle (FEM).
- Value: the triangle-basis example is excellent and genuinely applied; keep it and connect it to DU5/08c assembly. The `solveset` output with conditions is also good.
- Problems:
  - **The trig system result is shown without comment and is incomplete:** `solve` returns `[(0, 0), (π/2, π/2), (π/2, π/2)]`. That is a *duplicate* entry and no periodic families. A student learns nothing about `solve` returning only principal solutions. This is precisely the "verify the tool's output" lesson students need when AI also gives answers confidently.
  - Missing: `linsolve`/`nonlinsolve`, `Matrix` linear systems, `nsolve` (numeric fallback), and a symbolic-to-numeric workflow (for example a symbolic Jacobian fed to Newton).

### 09f_sympy_generovani_kodu (20 cells)
- Content: `lambdify` (NumPy backend), `inspect.getsource` of the generated function, `cse=True`, `codegen` to Fortran/C/Octave, and a ~70-line camera-projection model (robot arm + lens) lambdified with CSE.
- Value: high. Symbolic derivation leading to fast numeric code is the main reason an applied mathematician uses SymPy, and showing the generated source demystifies it. Connects to week 13 (C/Fortran linking) and week 11 (Numba: `lambdify` output can be `@njit`ed).
- Problems:
  - The camera example is an unexplained wall of code with English comments and domain jargon (TCP, Sip). Nothing in the notebook explains the geometry, so it reads like pasted research code. Either explain it or replace it with a math-native example, for example the Jacobian of a nonlinear system lambdified and used in `scipy.optimize.root`, or symbolic FEM element matrices.
  - `sympy.utilities.codegen` is a low-level, little-maintained API. `sp.ccode`/`sp.fcode`/`sp.octave_code` (printers) are simpler for single expressions.
  - No benchmark of `cse=True` versus `cse=False`.

### 09g_pandas (61 cells)
- Content, adapted from Harvard CS109 (2013): load the IMDB top-10000 tab-separated file (2011 data); `dropna`; clean `runtime` with a list comprehension; split `genres` into 24 boolean columns with a loop; strip the year from the title; `describe`; detect `runtime == 0` and set it to NaN; matplotlib/seaborn histograms and scatter plots; boolean masks; column sums; `groupby` by decade (mean, std, fill-between); iterate over groups; three 4×6 per-genre histogram grids.
- Value: a realistic messy dataset, a full clean → explore → aggregate → visualise loop, and the "runtime = 0 makes no sense" sanity check. Runs cleanly on **pandas 3.1** with no warnings.
- Problems:
  - **Dated, non-idiomatic pandas.** The list comprehension for `runtime` should be `data.runtime.str.split().str[0].astype(float)` or `str.extract`. The genre loop should be `data.genres.str.get_dummies('|')`. The title stripping should use `str.replace(r' \(\d{4}\)$', '', regex=True)`. Students learn Python loops over a DataFrame, which is the anti-pattern pandas exists to avoid.
  - `"%i" %` formatting, `!head` (a Unix shell command, which fails on Windows outside WSL), and English plot labels.
  - It never systematically covers `.loc`/`.iloc`, dtypes, `merge`/`join`, `pivot_table`/`melt`, time series (`DatetimeIndex`, `resample`), missing-data strategies beyond `dropna`, writing files, or **pandas 3 changes**: Copy-on-Write is default, a string dtype is default, and chained assignment no longer works. CoW in particular changes what students' AI-produced code does.
  - **`read_csv(sep=';', decimal=',')` is never shown, yet 09_ukoly requires it** (`aku.csv` uses `;` and Czech decimal commas). This is either a deliberate trap (good, if intended) or a gap.
  - Dataset: a 781 kB IMDB dump from 2011, with no scientific or applied-math flavour. For this audience, measurement data, sensor time series or simulation output would fit better. The dataset's licence or provenance is not stated.
  - 61 cells in one notebook paired with six SymPy notebooks in the same week is a heavy, thematically incoherent week (CAS + dataframes).
  - Polars, the main modern alternative, is not mentioned. That is acceptable for this course, but a one-line mention is useful.

### 09_ukoly (15 cells: 14 SymPy tasks + 3 pandas) — no checks

| # | Task | Difficulty | Check | AI solves |
|---|---|---|---|---|
| 1.1.1 | Define `a`, `b`; `c`, `d` real positive | trivial | none | trivial |
| 1.1.2a | Build two expressions | trivial | none | trivial |
| 1.1.2b | Print as LaTeX | trivial | none | trivial |
| 1.1.2c | Substitute a = π, b = 2, evaluate to 10 digits | trivial | none | trivial |
| 1.1.3a | `expand((a+b)^5)` | trivial | none | trivial |
| 1.1.3b | `factor(a^6 − b^6)` | trivial | none | trivial |
| 1.1.3c | Simplify the sin⁶ + … + cos⁶ expression (= (sin²+cos²)³ = 1) | easy | known answer 1 | trivial |
| 1.1.4a | Derivative w.r.t. `a` | trivial | none | trivial |
| 1.1.4b | ∫_{−∞}^{t} e^{−x²} dx (→ √π(erf t + 1)/2) | easy | none | trivial |
| 1.1.4c | Double integral over the reference triangle (= 1/6) | easy | none | trivial |
| 1.1.5a | Solve a quadratic | trivial | none | trivial |
| 1.1.5b | Solve a 2×2 linear system | trivial | none | trivial |
| 1.1.5c | Roots of Legendre P₅ via `sp.legendre` | easy | none | trivial |
| 1.1.6 | `lambdify` sin(a) + cos(b) and plot on [0, 2π]² | easy | visual | trivial |
| 1.2.1 | Load `aku.csv`, show 6 rows | easy (the `sep`/`decimal` trap) | none | trivial |
| 1.2.2 | `describe` | trivial | none | trivial |
| 1.2.3 | seaborn histograms of A5 and A100 | easy | visual | trivial |

- Note: `aku.csv` (86 rows × 8 columns A5…D100) has no description of what it measures (battery capacity at C/5 and C/100?). The task asks for no analysis or question about the data, only `head`/`describe`/`hist`.
- With AI, essentially nothing here teaches beyond recognising functions. The tasks are one-API-call each, and the pandas part is three lines.

---

## 3. Week 10 – Software engineering practices

### 10a_type_hints (43 cells) — the best-prepared notebook in week 10
- Content, in order:
  - syntax;
  - builtin types and generics (`list[int]`);
  - custom classes and IDE help;
  - `Union`, `Optional`, `X | Y`;
  - `Literal`;
  - `Annotated` with metadata;
  - type aliases (mentions the 3.12 `type` statement);
  - `TypeVar`, unconstrained and constrained;
  - `numpy.typing.NDArray[np.float64]`;
  - `__annotations__` / `inspect.get_annotations` / 3.14 `annotationlib`;
  - forward references (with the 3.14 deferred-evaluation note).
- Value: up to date in most details (`typing.List` deprecated, 3.14 behaviour). `NDArray` is the right choice for this audience.
- Problems:
  - **No type checker is ever run inside the notebook.** Every "the static checker will report…" comment is unverifiable in class. mypy is in the requirements; only 10c runs it, on `mujbalik`.
    - I checked the claims with mypy 2.4.1: the `float`-for-`int` argument, the `int8` array passed to `NDArray[float64]` and the `TypeVar` mismatch *are* reported. Behaviour differs between checkers (pyright/pylance, which students see in VS Code), and that is worth showing.
    - A `%%writefile` + `!mypy` cell, or `nbqa mypy`, would make the lesson concrete.
  - Missing:
    - `collections.abc` (`Sequence`, `Iterable`, `Mapping`, `Callable`). "Accept a Sequence[float], return list[float]" is the most practical rule for numeric code. Callables are essential for SciPy-style APIs (`f: Callable[[float], float]`).
    - `Protocol`.
    - `typing.Self` (3.11), which is the right answer for 10a §1.8 and for the 10_ukoly `Zlomek` task.
    - PEP 695 generics syntax (`def f[T](x: list[T]) -> T`), which matters given that the notebook already references 3.12/3.14.
    - `@dataclass` as typed records.
    - `TypedDict`.
    - `NDArray` limitations (no shape typing; jaxtyping mentioned as an option).
  - Re-assigning `input_array` (annotated `NDArray[float64]`) to an `int8` array means a checker flags the *assignment*, not the call the comment points to. This is a minor inaccuracy.

### 10b_navyky (33 cells)
- Content: PEP 8 naming; four docstring styles (plain, reST, Google, NumPy) with "plain + type hints is the course's preferred variant"; DRY (BMI); KISS (naming, decomposition, the Newton π example, flattening nesting, commenting); YAGNI and LoD as text only.
- Value: the before/after pairs are clear, and the Newton π decomposition is a nice math-flavoured example (verified: it gives π to about 1e-9).
- Problems:
  - **NumPy-style docstring example uses Czech section headers** ("Parametry", "Návratové hodnoty") with mismatched underline length. numpydoc and `sphinx.ext.napoleon` (enabled in 10f!) only recognise the English section names, so this example will not render as parameters. The style is "NumPy" only if the headers are `Parameters` / `Returns`.
  - **Policy inconsistency:** the course "prefers plain-text docstrings", but 10f configures `napoleon` (Google/NumPy parser), and the scientific ecosystem (NumPy/SciPy/pandas) uses NumPy style. Pick one, probably NumPy style for an applied-math course, and use it in `mujbalik`.
  - The DRY "good" version changes behaviour (`int()` truncation becomes `round(..., 1)`), so it is not a pure refactor. That is a subtle bad example for a refactoring lesson, since refactoring must not change behaviour. Tests (next notebook) would catch this, which is a missed bridge.
  - The KISS nesting example computes `|x| + |y|`. The truly simplest version, `abs(x) + abs(y)`, is not mentioned.
  - The LoD explanation drifts into "god objects" (that is SRP); it has no code example. YAGNI has no example either.
  - **No tooling at all:** no formatter or linter (ruff/black), no pre-commit, and no IDE configuration. The devcontainer still installs `flake8` and `autopep8` extensions; ruff has largely replaced both.
  - Missing habits that matter for scientific code:
    - error handling (specific exceptions, not bare `Exception`; 10c does the opposite);
    - logging versus print;
    - avoiding magic numbers (10_ukoly has a task on this, the lecture does not);
    - reproducibility (seeds, recording versions);
    - notebook-versus-module discipline (moving code from notebooks into `.py`);
    - reviewing code you did not write.

### 10c_jednotkove_testy (23 cells)
- Content: an `Auto` class with bugs, `unittest` tests (red), fixed implementation (green), the same tests in pytest, `pytest -vv`, VS Code Testing panel, `mypy mujbalik/mujbalik/`.
- Value: the red → fix → green cycle is the right shape, and showing that `unittest` and pytest coexist is useful. In my run, `!python auto_test.py` gives 4 failures, then OK after the fix; `pytest test_auto_pytest.py` gives 4 passed; mypy on `mujbalik` gives "no issues in 4 files".
- Problems:
  - **`!pytest -vv .` (cell 18) fails with a collection error** when run from `Week_10/`. It collects `mujbalik/tests/test_mujbalik.py`, where `from mujbalik import Knihovna` resolves to the *outer* `Week_10/mujbalik/` directory as a namespace package: `ImportError: cannot import name 'Knihovna' from 'mujbalik' (unknown location)`. (Running pytest *inside* `mujbalik/` works.) This exposes the root cause: the package is not installable (see mujbalik below).
  - **Python 2 relics:** `# -*- coding: utf8 -*-`, `from __future__ import division`, `class Auto(object)`.
  - **Bad testing practice is modelled:**
    - The code raises bare `Exception` and the tests assert `assertRaises(Exception)` / `pytest.raises(Exception)`. Such a test also passes on a `TypeError` caused by a typo. It should be `ValueError` plus `match=`.
    - Float results are compared with exact `==` (`assert 10 == nadrz1 - nadrz2`). It works by luck here; **`pytest.approx` / `np.testing.assert_allclose` are never shown, which is the single most important testing tool for numerical code.**
  - The fixed `ujed` uses recursion to drive the remaining distance, which is clever but unnecessary (a KISS violation right after the KISS lecture).
  - The `%%file` cells write `auto.py`, `auto_test.py` and `test_auto_pytest.py` into the course folder, which pollutes the student's repository.
  - Missing:
    - fixtures;
    - `@pytest.mark.parametrize`;
    - test organisation (`tests/`, `conftest.py`);
    - coverage (`pytest-cov`);
    - doctest;
    - property-based testing (Hypothesis, a perfect fit for math invariants);
    - **testing numerical code** (tolerances, analytic solutions, convergence-order tests, invariants such as symmetry and conservation);
    - regression tests;
    - TDD as a workflow;
    - CI (GitHub Actions), which is natural since homework already lives on GitHub.
  - The mypy section is one cell on someone else's code and has no example of mypy catching an error.

### 10d_venv (1 markdown cell)
- Content: create/activate/deactivate `venv`, VS Code interpreter selection, an optional "Python Environment Manager" extension.
- Problems:
  - It is a stub. There is no `pip freeze`/`requirements.txt`, no explanation of what activation does, and no `python -m pip` versus `pip` pitfall.
  - Nothing on **`uv`**, which by 2026 is the de-facto fast tool for venv, dependency and lock management (`uv venv`, `uv add`, `uv run`, `uv.lock`). Nothing on conda/mamba/pixi either, which still matter for compiled scientific stacks such as MPI or CUDA used in weeks 12–13. Nothing on lock files or reproducibility.
  - The "Python Environment Manager" extension recommendation should be re-checked; Microsoft now ships its own "Python Environments" extension.
  - **Overlaps `Week_11/11a_venv_a_prostredi.ipynb`**, which repeats venv creation plus `ipykernel` registration in more practical detail. The devcontainer already creates `.venv` automatically, so students in Codespaces never need either notebook.

### 10e_baliky (3 markdown cells)
- Content: project tree, `__init__.py` with `__all__`, a minimal `setup.py`, `pip install .`, `twine upload dist/*`.
- Problems:
  - **Outdated:** it says "`setup.py`: … in this course we use this approach". The standard since PEP 517/518/621 is a declarative **`pyproject.toml`** (`[project]` table plus a build backend such as hatchling or setuptools); `setup.py` is legacy. `uv init --package` / `uv build` / `uv publish` are the modern shortcut.
  - **Missing step:** `twine upload dist/*` without ever building `dist/` (`python -m build` / `uv build`). There is also no TestPyPI warning. Uploading course packages to real PyPI should be discouraged.
  - It does not explain import package versus distribution package, editable installs (`pip install -e .`), the `src/` layout (which would have prevented the 10c import failure), version pinning versus ranges in dependencies, or entry points beyond a mention.
  - **It contradicts its own demo:** `mujbalik/` has *neither* `setup.py` *nor* `pyproject.toml`. `pip install .` fails ("Neither 'setup.py' nor 'pyproject.toml' found"; verified), even though `mujbalik/README.md` tells students to run it.

### 10f_sphinx (20 cells)
- Content: a fully scripted bash workflow inside `Week_10/mujbalik`:
  1. **`rm -rf` everything** except `mujbalik/`, `README.md`, `examples/`, `tests/`;
  2. create a *nested* `.venv` and `pip install sphinx sphinx-rtd-theme`;
  3. `sphinx-quickstart` + `sphinx-apidoc`;
  4. overwrite `conf.py` (autodoc, napoleon, viewcode, `autodoc_typehints='description'`, RTD theme);
  5. hand-written `index.rst`, `quickstart.rst`, `modules.rst`, `mujbalik.rst`;
  6. `make clean html`.
- I reproduced steps 3–7 in scratch with the repo's Sphinx 9.2 (alabaster theme, since `sphinx-rtd-theme` is not in the devcontainer). It builds cleanly with no warnings, and the quickstart snippet matches the real API.
- Value: a reproducible end-to-end build. `autodoc_typehints='description'` nicely shows type hints feeding documentation, which links 10a → 10f.
- Problems:
  - A destructive `rm -rf` cell inside the student's repository. Safe only as long as the directory list is right, and a bad habit to model.
  - It creates a second, nested venv and needs network access, although Sphinx is already in the devcontainer requirements. `sphinx-rtd-theme` is missing from those requirements.
  - It is **Linux/macOS-only** (`%%bash`, `source`), with no Windows path.
  - It is purely procedural: 7 shell steps, no explanation of reST/MyST syntax, cross-references, doctest, or how docs get published (GitHub Pages / Read the Docs). The `sphinx-apidoc` output is immediately overwritten by hand-written files, which is confusing.
  - Priority: for a 13-week applied-math course, a 20-cell Sphinx lecture is heavy relative to the missing testing depth. Alternatives:
    - MkDocs + mkdocstrings (simpler, Markdown);
    - Sphinx + MyST + `pydata-sphinx-theme` (still what NumPy/SciPy use);
    - Jupyter Book / Quarto for notebook-centric reports.

    Generated API docs are rarely what applied-math students produce; good docstrings, a README and executable examples matter more.

### mujbalik/ (demo package) and examples.ipynb (19 cells)
- Code quality is decent: type hints everywhere, docstrings, `__all__`, a `ValueError` for invalid operations, `_private` helpers, a pylint pragma. It works as a "realistic small package".
- Problems:
  - **Not installable:** there is no `pyproject.toml`/`setup.py` (see 10e). `examples.ipynb` and the tests only work when run from the right working directory.
  - **Bug, a good test target that is currently undetected:** `Knihovna.vratit_knihu` calls `kniha.vrat()` (decrementing the loan count) *before* `ctenar.vratit_knihu()`, which raises from `list.remove` if this reader never borrowed the book. The library state becomes inconsistent. Verified: after a failed return by the wrong reader, `pocet_vypujcek` is 0 while reader 1 still holds the book. The exception type also leaks a raw `list.remove` message.
  - Missing spaces in `__str__` (`"kusů: 1,vypůjčeno: 0"`, the same in `Ctenar`) from implicit string concatenation.
  - The `__init__` docstring lists a module `kniha` that does not exist (it is `literatura`).
  - It uses `typing.List` together with `X | Y`, contradicting 10a ("List is deprecated").
  - The examples identify books by (title, year) but construct new objects for lookup. Fine, but `__eq__`/dataclass would be the idiomatic route.
  - **The test file models anti-patterns:**
    - a module-level shared `knihovna`, with tests that depend on execution order (`test_vraceni_knih` only works after `test_vypujcky_knih`);
    - two of the four tests contain **no assertions** (they only check that nothing raises);
    - no fixtures, no parametrisation.

    Running a single test (`pytest -k vraceni`) fails. This is exactly the kind of test suite an AI agent generates and a student should learn to reject.
  - The domain (library loans) is generic CS, not applied math. A small numerical package (quadrature rules, ODE steppers, a sparse-assembly helper from DU5) would serve the course better and enable numerical tests.

### 10_ukoly (34 cells) — no checks anywhere

| # | Task | Difficulty | Check | AI solves |
|---|---|---|---|---|
| T1 | Annotate 3 variables | trivial | none | trivial |
| T2 | `add(x, y)` hints | trivial | none | trivial |
| T3 | `list[int] -> float` average | trivial | none | trivial |
| T4 | `str -> bool` | trivial | none | trivial |
| T5 | `dict[str, str], str -> str` | trivial | none | trivial |
| T6 | Generic nth element (`TypeVar`) | easy | none | trivial |
| T7 | Homogeneous list of int/float/str × int (constrained `TypeVar`) | easy–medium | none | trivial |
| T8 | `int, str \| None = None` | trivial | none | trivial |
| T9 | `Any -> type[Any]` | easy | none | trivial |
| T10 | `Literal` so that type-correct input never raises | easy | comment says "checker should flag", never run | trivial |
| T11 | Annotate the `Zlomek` class (forward reference / `Self`) | easy | none | trivial |
| T12 | Annotate tuple / mixed list / homogeneous list | easy–medium (`list[int] \| list[float]`) | none | trivial |
| H1 | Refactor the falling-body simulation (naming, constants) | easy | none | trivial |
| H2 | Refactor the obscure Newton sqrt `fnc(a, b, c)` | easy | none | trivial |
| H3 | Refactor the hand-duplicated VAT dict | easy | none | trivial |
| H4 | Flatten the nested if-chain | easy | none | trivial |
| H5 | Replace the `3.14` magic number / DRY in circle/sphere formulas | trivial | none | trivial |
| U1 | Write pytest tests for `statistiky.py` (spec given), find and fix the bugs | medium | the student's own tests | trivial for an AI (tests + fix in one prompt) |

Notes:
- The typing tasks are never validated: no `mypy`/pyright run is required, so a wrong annotation goes unnoticed. With AI, they are pure busywork.
- The habits tasks have no acceptance criterion. Any AI rewrite "looks clean"; the student is not asked to prove behaviour is preserved, which would tie habits to tests.
- **U1 (`statistiky.py`) is the most valuable task in the week**, and its spec hides real design questions:
  - `median` uses a float index `n / 2`, so it raises `TypeError` for all inputs, and even-length handling is missing.
  - `prumer([])` raises `ZeroDivisionError`, but the spec wants `None`. Returning `None` for an empty input is debatable (`statistics.mean` raises), which makes a good discussion.
  - `rozptyl` uses `n − 1` (sample variance), but the spec values (`[1..5] → 2`, `[5] → 0`) require **population** variance. The spec silently demands a definitional change and never says "population". This is a nice trap if discussed, confusing if not.
  - The spec compares floats with exact values (`→ 2`, `→ 2.5`), which is again a spot to teach `pytest.approx`.
  - Nothing checks test quality. No reference test suite, no mutation testing, no coverage threshold.

---

## 4. Overall assessment of weeks 8–10

### 4.1 Pedagogical line
- **Week 8 (SciPy)** is a breadth tour: six modules in one week, each shown with one or two calls. Only sparse matrices get real depth.
- **Week 9** pairs two unrelated libraries: a careful but basic SymPy tour (six small notebooks) and a long, dated pandas case study.
- **Week 10** switches to software engineering: typing, habits, tests, venv, packaging, Sphinx. Typing and habits are solid; testing is basic; venv and packaging are stubs; Sphinx is over-weighted.
- The implied arc "numerical tools → symbolic tools → data → engineering the code" is reasonable. The weeks do not build on each other, however: no SymPy result feeds SciPy, no week-8 code gets tested in week 10, and DU5 is never revisited.

### 4.2 Gaps (for applied-math students)
1. **`solve_ivp` (modern ODE solving), stiffness, tolerances.** Mentioned, never taught.
2. **`curve_fit` / `least_squares`.** Absent from the whole course.
3. **Numerical accuracy and error analysis:**
   - floating point, conditioning (`np.linalg.cond`), residual checks;
   - convergence order of quadrature, interpolation and ODE methods;
   - verifying against analytic solutions in a systematic way.

   08b and 08g make a first gesture; nothing is systematic.
4. **`scipy.linalg`, `scipy.stats`, `scipy.signal`, iterative sparse solvers (CG/GMRES + preconditioning)** are missing.
5. **The symbolic → numeric pipeline:** symbolic Jacobian → `lambdify` → `scipy.optimize.root`/`solve_ivp(jac=…)`. All pieces exist in separate notebooks and are never joined.
6. **`dsolve`, `series`, `limit`, `Matrix` calculus** in SymPy.
7. **Modern pandas:** vectorised `.str`, `get_dummies`, `merge`, `pivot_table`, time series, pandas 3 Copy-on-Write; reading locale-specific CSVs (needed by the exercise).
8. **Testing numerical code:** `approx`/`assert_allclose`, parametrize, fixtures, property-based testing, coverage, CI.
9. **Tooling:** ruff (lint + format), pre-commit, `pyproject.toml`, `uv`, lock files, GitHub Actions.

### 4.3 Overlaps and inconsistencies
- 09a ⟷ 09b (symbols and printing set up twice).
- 10d ⟷ 11a (venv twice) ⟷ the devcontainer, which makes both moot in Codespaces.
- 10a ⟷ 10_ukoly ⟷ `mujbalik` (`typing.List` used where 10a says it is deprecated).
- 10b ("plain docstrings preferred") ⟷ 10f (napoleon for Google/NumPy) ⟷ 10b's broken Czech NumPy-style example.
- 10e (`setup.py`, `pip install .`) ⟷ `mujbalik` (no build file at all) ⟷ 10c (`pytest .` collection error).
- Aliases: `sp` = scipy/sympy, `spi` = interpolate/integrate.
- Random numbers: `np.random.randn` (08d) versus `default_rng` (08f).
- Legendre P₅ appears in 08_ukoly and 09_ukoly without cross-reference. Hidden links that should be made explicit are a missed opportunity, not a defect.

### 4.4 Outdated APIs and practices (summary)

| Current | Recommended | Where |
|---|---|---|
| `scipy.fftpack` | `scipy.fft` (+ `rfft`, `scipy.signal`) | 08a, 08d, 08_ukoly |
| `*_matrix`, `.todense()` → `np.matrix` | `*_array`, `eye_array`, `diags_array`, `.toarray()` | 08c, 08_ukoly, DU5 |
| `interp1d` (legacy) | `np.interp`, `CubicSpline`, `make_interp_spline`, `PchipInterpolator` | 08f, 08_ukoly |
| `odeint` (legacy) | `solve_ivp` | 08g, 08_ukoly |
| `fmin`, `fminbound` | `minimize`, `minimize_scalar` | 08e |
| `np.polyfit`/`poly1d` | `np.polynomial.Polynomial.fit` | 08f |
| `np.random.randn` | `np.random.default_rng(seed)` | 08d |
| `legendre(n, x)` (wrong signature) | `eval_legendre(n, x)` | 08b |
| pandas loops / list comprehensions over columns | `.str` accessor, `get_dummies`, regex `replace` | 09g |
| `typing.List` | `list` | mujbalik |
| `setup.py` | `pyproject.toml` (+ `uv build`/`python -m build`) | 10e |
| `venv` + `pip` only | add `uv` (and mention conda/pixi for compiled stacks) | 10d |
| bare `Exception`, exact float `==` in tests | specific exceptions + `match=`, `pytest.approx`, `assert_allclose` | 10c |
| Python 2 headers (`coding`, `__future__ division`, `(object)`) | remove | 10c |
| flake8 + autopep8 (devcontainer) | ruff | devcontainer |

### 4.5 Keep / rework / drop

| Item | Verdict | Reason / direction |
|---|---|---|
| 08a | **Drop / merge** | Fold into a one-cell SciPy map at the top of week 8 |
| 08b special | **Shrink** | Keep the residual-check idiom; fix the `legendre` error; connect to Gauss quadrature |
| 08c sparse | **Keep, modernise** | Switch to the sparray API; fix the LU permutation; add CG/GMRES and dense-versus-sparse timing |
| 08d FFT | **Keep, rework** | `scipy.fft`, `rfft`, normalisation, aliasing/windowing; keep the audio |
| 08e optimize | **Rework, expand** | Multivariate `minimize`, gradients (from SymPy), `curve_fit`/`least_squares`, result inspection |
| 08f interpolate | **Rework** | Interpolation versus fitting made explicit; modern classes; Runge/Chebyshev; error versus h |
| 08g integrate | **Rework** | `solve_ivp` (nonlinear pendulum, stiffness, tolerances); quadrature convergence |
| 08_ukoly | **Rework** | Fewer API-recall tasks; add verification tasks (prove all roots found, convergence plots) |
| DU5 | **Keep the core, rework** | Name the operator; add invariant checks/tests; smallest eigenmodes; `spy`; possibly solve the heat equation with it |
| 09a + 09b | **Merge** | One "symbols and expressions" notebook, with the `1/3` trap and `.equals` |
| 09c, 09d | **Keep, expand** | Add `series`, `limit`, `dsolve`, Jacobian/Hessian; comment on `Piecewise` |
| 09e | **Keep** | Comment on the incomplete/duplicated `solve` output; keep the FEM triangle example |
| 09f codegen | **Keep, rework** | Replace or explain the camera example; build the symbolic → numeric pipeline into SciPy |
| 09g pandas | **Rework heavily or move** | Idiomatic pandas 3; a scientific dataset; `read_csv` locale options; possibly its own week or merged with plotting |
| 09_ukoly | **Rework** | Tasks requiring interpretation and verification, not single calls |
| 10a typing | **Keep, tighten** | Run a checker in class; add `collections.abc`, `Callable`, `Self`, PEP 695; drop rarely used `Annotated` metadata |
| 10b habits | **Keep, rework** | Fix the NumPy docstring; add ruff/pre-commit; habits verified by tests |
| 10c tests | **Rework and expand (top priority)** | pytest-first; approx/allclose, parametrize, fixtures, Hypothesis, coverage, CI; numerical tests |
| 10d venv | **Rework and merge with 11a** | `uv` + `pyproject` + lock file; one environment lecture, not two |
| 10e packaging | **Rework** | `pyproject.toml`, src layout, editable installs, build; make `mujbalik` installable |
| 10f Sphinx | **Shrink / make optional** | Short docs lecture (docstrings → API docs, MkDocs or Sphinx+MyST); no destructive cells |
| mujbalik | **Replace or fix** | A small *numerical* package with `pyproject.toml`, proper tests and CI as the running example |
| statistiky.py task | **Keep, sharpen** | Make the variance definition explicit; grade the tests (mutation testing / hidden buggy variants) |

### 4.6 Homework system (as seen from DU5 and the weekly exercises)
- DU1–DU5 sit in weeks 3, 4, 6, 7 and 8. **There is no graded homework after week 8**, so weeks 9–13, including all of software engineering, are ungraded practice. The skills most important for AI-assisted work are never assessed.
- Submission is via a **public** GitHub repo `vvp-DU`. This makes copying trivial and solutions persist across years. Private repos via GitHub Classroom would avoid this and enable autograding with Actions.
- **No automated checks anywhere:** zero `assert`s in DU5 and in all three `XX_ukoly` notebooks. Grading is manual and visual. The only AI safeguard is "you must be able to explain it, or get 0 points".
- Notebook-only submission cannot exercise the week-10 skills (packages, tests, CI). The final weeks' homework should be a small repository, not a notebook.
- DU5's intentionally broken bonus skeleton conflicts with the "notebook must run fully" rule.

### 4.7 Software engineering in the AI-agent era: how well does week 10 prepare students?
When students use AI agents, writing code becomes cheap and **specifying, verifying and integrating code becomes the core skill**. Tests are the specification an agent can be held to. Type hints and a type checker are the cheapest automatic review of generated code. A reproducible environment (`pyproject.toml` + lock file) is what lets an agent, a classmate or a CI runner run the code at all. Linters and CI are guardrails that do not get tired. Week 10 *names* most of these topics but does not yet prepare students for this:

- **Testing is too shallow and models bad habits.** The demo tests use bare `Exception`, exact float equality, shared global state and assertion-free tests. Those are the typical weaknesses of AI-generated test suites, presented as examples. There is no numerical testing (tolerances, analytic references, convergence order, invariants), which is precisely how an applied mathematician should check an agent's numerics.
- **There is no verification loop.** Typing tasks are never type-checked, habits tasks have no behaviour-preservation criterion, and the unit-test task does not grade test quality. Students are never asked "how do you know this code (yours or the AI's) is correct?"
- **Environment and packaging are stubs and partly broken.** The demo package cannot be installed, and `pytest .` fails on import. If an agent opened this folder it would hit the same wall: a perfect teachable moment that is currently an accident.
- **There is no CI, no ruff, no pre-commit and no git workflow** (branches, PRs, review) despite GitHub-based submission. These are the mechanisms that make agent output safe to accept.
- **The documentation lecture (Sphinx) gets disproportionate time.** Meanwhile project-level context (README, docstrings, type hints, and an agent instruction file such as `AGENTS.md`/`CLAUDE.md`) is what both humans and agents actually consume.

**Suggested direction for a reworked week 10 (or 10 + part of 11):**
1. One running *numerical* mini-package, for example `quadrature/` or `odesolvers/` (or DU5's assembly), with `pyproject.toml`, src layout, a `uv`-managed environment and a lock file.
2. pytest in depth: `approx`/`assert_allclose`, parametrize, fixtures, a convergence-order test, and property-based tests with Hypothesis (symmetry, row sums, conservation).
3. ruff + mypy/pyright + pytest wired into pre-commit and a GitHub Actions workflow. Students see a red CI on a planted bug.
4. An "AI-review" exercise: students receive agent-generated code (with planted subtle numerical bugs and weak tests) and must write tests that expose the bugs. Graded by mutation testing or by hidden buggy variants. This stays meaningful even when students use AI themselves, because judging tests requires understanding the math.
5. Documentation reduced to good NumPy-style docstrings, a README, an optional MkDocs/Sphinx quick build, and a short note on writing project context for agents.
6. Move graded work for weeks 9–13 to repository-based assignments whose CI must pass, replacing notebook-only DUs.

---

## Appendix: verified errors and issues (with evidence)

| # | Location | Issue | Evidence |
|---|---|---|---|
| 1 | 08b cell 3 | `legendre(n, x)`, `chebyt(n, x)` signatures wrong | `inspect.signature(legendre)` gives `(n, monic=False)`; `legendre(2, 0.5)` returns the monic polynomial `x² − 0.3333` |
| 2 | 08c cell 9 | `sp.eye`, `sp.diags` do not exist on `scipy` | `hasattr(scipy, 'eye')` is False |
| 3 | 08c cells 16–21 | LU reconstruction ignores `perm_r` | Passes only because `perm_r == perm_c` here; fails on a nonsymmetric 3×3 |
| 4 | 08c cell 12 | `sparse.diags` with int input gives a FutureWarning (SciPy 1.18) | Seen in the stderr of the executed copy |
| 5 | 08d, 08f, 08g | Legacy `fftpack`, `interp1d`, `odeint` | SciPy 1.18 docstrings mark them "legacy" / "use solve_ivp" |
| 6 | 09e cell 7 | `solve` returns a duplicate solution and omits periodic families; not discussed | Output `[(0, 0), (π/2, π/2), (π/2, π/2)]` |
| 7 | 10b cell 10 | NumPy-style docstring with Czech section names; numpydoc/napoleon will not parse it | Headers "Parametry", "Návratové hodnoty" |
| 8 | 10b cells 13–14 | DRY "refactor" changes behaviour (`int` becomes `round(…, 1)`) | Code reading |
| 9 | 10c cell 18 | `!pytest -vv .` gives a collection error | `ImportError: cannot import name 'Knihovna' from 'mujbalik' (unknown location)` |
| 10 | 10e / mujbalik | `pip install .` impossible | "Neither 'setup.py' nor 'pyproject.toml' found" |
| 11 | mujbalik `knihovna.py` | `vratit_knihu` corrupts state when the wrong reader returns a book | `pocet_vypujcek` 0 while the reader still holds it |
| 12 | mujbalik `__str__` | Missing space in implicit concatenation | `"kusů: 1,vypůjčeno: 0"` |
| 13 | mujbalik `__init__` docstring | Names a non-existent module `kniha` | Code reading |
| 14 | mujbalik tests | Order-dependent global state; 2 of 4 tests have no asserts | Code reading |
| 15 | statistiky task | Spec needs population variance, code is sample variance; not stated | `[1..5] → 2` requires dividing by n |
| 16 | DU5 bonus | Placeholder syntax errors break "restart & run all" | Cell 10 |
| 17 | 10f | Destructive `rm -rf`, nested venv, network, bash-only; `sphinx-rtd-theme` not in devcontainer requirements | Code reading; build otherwise succeeds (Sphinx 9.2) |
