# Week 11 — SymPy a pandas: symbolika jako orákulum, data

**Work package:** WP5. **AI mode:** 🤝 (the sycophancy exercise is the week's AI-literacy centrepiece).
**Prerequisites:** W4 (expression trees, DU2), W6 (linalg), W8 (`root`, `solve_ivp`, `curve_fit`), W10 (modules/tests). **Lecture:** 11a (20 min), 11b (25 min), 11c (20 min), 11d (25 min). **Lab:** `11_cviceni.ipynb` (+ 10-min project consultations). **Homework:** DU5 due Sunday; project in progress.

## Learning goals
- Use SymPy correctly: symbols with assumptions, exact vs float (`Rational`, the `1/3` trap), the simplification family, structural `==` vs `.equals()`, `subs`/`evalf`, LaTeX output.
- Differentiate/integrate/limit/series symbolically; solve equations and **verify solutions by substitution** (incomplete `solve` output on periodic systems); `dsolve`; `Matrix` calculus (`jacobian`, `hessian`).
- Build the symbolic → numeric pipeline: `lambdify` (+ `cse`), symbolic Jacobian into `scipy.optimize.root(jac=)` and `solve_ivp(jac=)`; code printers; use SymPy as an oracle for AI-produced calculus and for DU2.
- Recognise sycophancy experimentally and adopt "find the error" prompting.
- Use pandas 3 idiomatically for scientific tables: `read_csv` (sep/decimal/encoding/parse_dates), `DataFrame` anatomy, `loc/iloc`, masks, `.str`, missing data, `groupby/agg`, `pivot_table`, time series (`resample`, `rolling`), Copy-on-Write semantics, `to_numpy`, writing files; array file I/O (`loadtxt/genfromtxt`, `save/savez_compressed`, `h5py` groups/attrs).

## Reuse / fix notes
- `09a`+`09b`+`09c` → `11a` (merged; add the `x + 1/3` trap, `.equals`, `Float` precision, `cancel/apart/collect/trigsimp`; comment on the "less simple" positive-assumption output).
- `09d`+`09e` → `11b` (add `limit`, `series`, `Derivative/Integral.doit`, `dsolve`, `linsolve/nonlinsolve/nsolve`, `Matrix`; **comment** on the `Piecewise` integral result and on the trig system's duplicate/incomplete solutions; keep the P1 triangle basis example).
- `09f` → `11c` (keep `lambdify`, `cse`, generated source; **replace** the unexplained camera example with the Jacobian pipeline; `sp.ccode` instead of `codegen`; benchmark `cse`).
- `09g` → `11d` (idiomatic pandas 3; **drop** the IMDB dataset; scientific datasets; `read_csv(sep=";", decimal=",")` **taught** since `aku.csv` needs it; CoW); `05c` file I/O content lands here (`genfromtxt` options, `savez`, HDF5 groups/attrs, text vs binary size).
- `09_ukoly`: keep the sin⁶ simplification, the integrals, P₅ roots (now `assert` vs `roots_legendre`), the lambdify plot; pandas tasks become an analysis, not three one-liners.

---

## `11a_sympy_zaklady.ipynb` — „SymPy: symboly, výrazy, úpravy“ (~34 cells; `import sympy as sym`; `sym.init_printing()`)

1. **Symboly a předpoklady** — `x, y = sym.symbols("x y")`, `a = sym.Symbol("a", positive=True)`, `n = sym.Symbol("n", integer=True)`; `.is_real`, `a > 0` → `True` only because of the assumption (say so); `sym.sqrt(x**2)` vs with `real=True`/`positive=True`.
2. **Přesná vs plovoucí čísla** — `sym.Rational(1, 3)`, `sym.S(1)/3`; 🪤 **`x + 1/3`** (Python evaluates `1/3` first → `0.333…`); `sym.Integer`, `sym.Float(0.1)` vs `sym.Float("0.1", 30)`; `sym.pi`, `sym.E`, `sym.oo`; `sym.nsimplify(0.5)`; `N(expr, 30)`/`.evalf(30)`.
3. **Výrazy** — tree structure (`expr.args`, `expr.func`, `srepr`) — link to DU2; automatic canonicalisation (`x + x` → `2x`); `subs` (single, dict, sequential vs simultaneous), `expr.free_symbols`.
4. **Úpravy** — `expand`, `factor`, `collect`, `cancel`, `apart` (partial fractions; integration prep), `together`, `trigsimp`, `expand_trig`, `expand_log(force=True)`, `powsimp`, `simplify` (heuristic; may give something *less* simple — show the old positive-assumption example and say so); `sym.sympify("x**2 + 1")` with ⚠️ on untrusted strings.
5. **Rovnost** — `(x+1)**2 == x**2 + 2*x + 1` is `False` (structural); use `sym.simplify(a - b) == 0` or `a.equals(b)` (numeric sampling under the hood); 🔮 item.
6. **Tisk** — `print`, `pprint`, `display`, `sym.latex(expr)` (paste into a thesis), `sym.srepr`.
7. Shrnutí / Ověř se.

## `11b_sympy_analyza_a_rovnice.ipynb` — „Derivace, integrály, limity, řady, rovnice“ (~40 cells)

1. `diff(expr, x)`, higher/mixed (`diff(f, x, 2, y)`), `Derivative(f, x)` unevaluated + `.doit()`; gradient via `[diff(f, v) for v in vars]`.
2. `integrate` indefinite/definite/improper (Gaussian with `positive=True` parameter); results that **branch** (`Piecewise` for `∫ sin(xy) cos x dx` — explain why a CAS branches on y = ±1); unevaluated `Integral` when SymPy fails (show one: `integrate(exp(-x**2)*sin(x**3), x)`) → fall back to `quad` (W8).
3. `limit` (`sin(x)/x`, `(1 - cos x)/x²` → ½ — **the W2 cancellation example explained**), `series(expr, x, 0, 6)` + `.removeO()`; Taylor polynomial vs function error plot (🧮).
4. **Rovnice** — `Eq`, `solve` (list), `solveset` (sets, `ConditionSet`, periodic families via `ImageSet`), `linsolve`, `nonlinsolve`; the old trig system `sin x + cos y = 1, …`: `solve` returns duplicates and only principal solutions — **verify each solution by substitution** (`expr.subs(sol).simplify() == 0`) and find a missing periodic family with `solveset`; `nsolve(f, x, x0)` numeric fallback; parametric solutions with conditions (keep).
5. **Diferenciální rovnice** — `dsolve(Eq(f(t).diff(t), r*f(t)*(1 - f(t)/K)), f(t))` (logistic), `ics=`; linear pendulum; `checkodesol`; compare with `solve_ivp` numerically (`assert_allclose`).
6. **Matice** — `sym.Matrix`, `det`, `inv`, `eigenvals`, `nullspace`, `jacobian` of a vector function, `hessian`; symbolic 2×2 inverse and its condition number blow-up as `ε → 0` (🧮).
7. **FEM: bázové funkce P1** (keep): solve for the linear function with nodal values on a reference triangle; `integrate` over the triangle (→ 1/6 check); link to DU5 assembly.
8. Shrnutí / Ověř se.

## `11c_sympy_do_numpy.ipynb` — „Ze symboliky do čísel a zpět: `lambdify`, Jacobián, orákulum“ (~30 cells)

1. `f = sym.lambdify((x, y), expr, "numpy")`; `inspect.getsource(f)`; vectorised evaluation on arrays; `cse=True` → generated source; `%timeit` cse vs no cse on a large expression (e.g. a 20-term rational expression) — measured.
2. **Pipeline Jacobián** — nonlinear system `F(x, y) = [x² + y² − 4, e^x + y − 1]`: `J = F.jacobian([x, y])`; `F_num = lambdify(...)`, `J_num = lambdify(...)`; `scipy.optimize.root(F_num, x0, jac=J_num)` vs without jac (`nfev`); verify `J_num` against finite differences (🧮 oracle for the oracle).
3. **`solve_ivp(jac=)`** — the stiff problem from 08b with a symbolic Jacobian → BDF nfev drop (table).
4. **Generování kódu** — `sym.ccode(expr)`, `sym.fcode`, `sym.pycode`; one line each; link to W13 (compile the C expression).
5. **DU2 vs SymPy** — the same expression tree in SymPy; `sym.diff` as the oracle for the student's `Expr.diff` (the lab does the comparison with the student's own module).
6. 🪤 **Servilnost (sycophancy) — experiment**: give the assistant the *wrong* claim `d/dx [x·e^{−x²}] = e^{−x²}(1 + 2x²)` (correct: `1 − 2x²`) with the prompt "Ověř, že tento výpočet je správně" → captured: many assistants agree. Then (a) verify with `sym.diff` and numerically, (b) re-prompt "Najdi chybu v tomto výpočtu" → the assistant finds it. Lesson: never ask "is this correct"; ask for the error or for an independent derivation; use a CAS/numerics as the oracle. Both outcomes teach (if the assistant disagrees immediately, the verification still is the point).
7. Shrnutí / Ověř se.

## `11d_pandas_a_data.ipynb` — „pandas pro měřená data a soubory s poli“ (~46 cells; data in `Week_11/data/`)

1. **Kdy pandas** — labelled tables, missing values, time; NumPy for computation; polars mention (1 line).
2. **Načtení** — `pd.read_csv("data/aku.csv", sep=";", decimal=",", encoding="utf-8")` (⚠️ the Czech locale trap; show the wrong result without the options: object dtype strings); `data/senzory.csv` with `parse_dates=["cas"]`, `index_col`; `df.head()`, `df.info()`, `df.dtypes` (pandas 3: string dtype by default), `df.describe()`.
3. **Anatomie** — `index`, `columns`, `df["T"]` Series, `df[["T", "RH"]]`, `.loc[label]`, `.iloc[pos]`, slices by label are inclusive (🔮), masks `df[df["T"] > 25]`, `query` one line, `assign`, new columns from arithmetic (vectorised), `.str` accessor (`str.split().str[0].astype(float)`, `str.extract`) instead of loops (🪤 AI past: a Python loop over rows building a list).
4. **Chybějící hodnoty** — `isna().sum()`, `dropna`, `fillna`, `interpolate(method="time")`, sentinel values (`0` where impossible → NaN; the old "runtime 0" lesson on the sensor data: `-999` placeholders).
5. **Agregace** — `groupby("senzor")["T"].agg(["mean", "std", "count"])`, `groupby` + `transform` (z-score per sensor), `pivot_table(index=…, columns=…, values=…)`, `melt`; outlier detection via z-score > 3.
6. **Časové řady** — `DatetimeIndex`, `df.resample("1h").mean()`, `rolling("30min").mean()`, `df.loc["2026-03-01":"2026-03-02"]`, plotting with matplotlib (`ax.plot(df.index, df["T"])`, `df.plot(ax=ax)`).
7. **Copy-on-Write (pandas 3)** — `sub = df[df["T"] > 25]; sub["T"] = 0` does **not** modify `df` and chained assignment `df[mask]["T"] = 0` does nothing (🪤 AI past from pre-3.0 code; the right way `df.loc[mask, "T"] = 0`); 🔮 item.
8. **Výstup** — `to_csv(index=False)`, `to_parquet` (if pyarrow present — mark optional), `to_numpy()` for computation, `np.asarray(df)`.
9. **Soubory s poli** (from the old 05c, updated): `np.loadtxt`/`np.genfromtxt(delimiter=",", skip_header=1, missing_values="", filling_values=np.nan, names=True)`, `np.savetxt(fmt="%.10g")`, `np.save/np.load`, `np.savez_compressed` (multiple arrays), text vs binary size comparison (keep), `np.memmap` one line, `h5py` (`File`, groups, datasets, `attrs` for metadata, compression, lazy slicing, the closed-file error 💥), when to prefer each.
10. Shrnutí / Ověř se.

---

## `11_cviceni.ipynb` — „Cvičení 11: SymPy a pandas“

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Úpravy | Simplify `sin⁶ + cos⁶ + 3 sin² cos²` (→ 1); expand `(a+b)⁵`; factor `a⁶ − b⁶`; `apart` a rational function. | easy | 🤝 | `assert expr.equals(1)` etc. |
| 1.2 ⭐ Integrály a limity | `∫_{−∞}^{t} e^{−x²}` (erf), `∫` over the reference triangle (1/6), `limit((1 − cos x)/x², x, 0)` and `series` to order 6 — explain the W2 cancellation with the series. | easy | 🤝 | asserts via `.equals`/`N` |
| 1.3 ⭐ Ověř řešení | Solve the trig system with `solve`; **substitute back** every solution; find a periodic family with `solveset`; markdown on what `solve` omitted. | medium | 🚫 | assert all substituted residuals simplify to 0 |
| 1.4 ⭐ P₅ | Roots of `legendre(5, x)` symbolically (`sym.legendre`), numerically (`N`), compare with `roots_legendre(5)` (W8 link). | easy | 🤝 | `assert_allclose` |
| 1.5 ➕ `dsolve` vs `solve_ivp` | Logistic ODE symbolic vs numeric at 20 points. | easy | 🤝 | `assert_allclose(rtol=1e-6)` |
| 2.1 ⭐ Jacobián do `root` | 2×2 nonlinear system: `jacobian` → `lambdify` → `root` with/without `jac`; verify `J` by finite differences. | medium | 🤝 | `assert_allclose(J_num, J_fd, rtol=1e-5)`; `nfev_jac < nfev` |
| 2.2 ⭐ DU2 vs SymPy | Import your `du2.py`; for the three DU2 expressions compare `f.diff().evaluate(t)` with `sym.diff` evaluated at 10 random points. | easy | 🚫 | `assert_allclose(rtol=1e-10)` |
| 2.3 ⭐ Servilnost | Repeat the sycophancy experiment with **your own** wrong derivative/integral (prompt "ověř" vs "najdi chybu"); verify with SymPy; `AI_LOG.md` rows + 3 sentences of conclusion. | easy | 🤝 | none (teacher reads) |
| 2.4 ➕ `cse` benchmark | Lambdify a large expression with/without `cse`; `%timeit`. | easy | 🤝 | assert `t_cse <= t_plain * 1.2` |
| 3.1 ⭐ `aku.csv` správně | Load with `sep`/`decimal`; all columns float; `describe()`; which battery (row) has the largest capacity drop between A5 and A100; plot. | easy | 🤝 | assert dtypes all float; assert the argmax row index equals the hard-coded answer |
| 3.2 ⭐ Senzory | `data/senzory.csv` (3 sensors, 10 days, 5-min samples, gaps, `-999` placeholders, 2 % outliers): replace placeholders with NaN; per-sensor hourly means (`resample`); interpolate gaps; z-score outliers removed; daily min/max table (`pivot_table`); one figure with the 3 sensors. | medium | 🤝 | asserts: no `-999` left; hourly frame shape; outlier count within [expected±20 %] (the generator knows the truth — store the expected count) |
| 3.3 ⭐ CoW | Predict the effect of `sub = df[mask]; sub["T"] = 0` and `df[mask]["T"] = 0` on `df`; then do it right with `.loc`. | easy | 🚫 | prediction check |
| 3.4 ⭐ Pole do souborů | Save three arrays with `savez_compressed` and into an HDF5 file with a group `mereni` and attrs (`jednotky`, `datum`); reload; compare file sizes with a CSV of the same data. | easy | 🤝 | round-trip `assert_array_equal`; size assert (npz < csv) |
| 3.5 ➕ `genfromtxt` s dírami | A small CSV with missing values → NaN; `nanmean` per column. | easy | 🤝 | asserts |
| 4 🏆 Symbolická kvadratura | Derive Simpson's rule weights symbolically (interpolate a quadratic through 3 points, integrate) and verify your `numkit.simpson` against the symbolic exact value for cubics. | medium | 🚫 | `assert_allclose` |

Teacher notes: masters in `_solutions/Week_11/`. `data/generate_senzory.py` (seed 2027): three sensors (`T` in °C with daily sine + noise, `RH`, `p`), 5-min timestamps over 10 days, 3 random gaps of 1–3 h per sensor, 2 % outliers (±15 °C), 1 % `-999` placeholders; writes `data/senzory.csv` (columns `cas,senzor,T,RH,p`) and prints the true outlier count (stored as a constant in the lab check). Commit the CSV (≈ 400 kB).

**Data files:** `Week_11/data/aku.csv` (moved; 86 rows; add a 3-line `data/README.md` describing columns A5…D100 as capacity measurements at C/5 and C/100 — teacher to confirm the meaning), `Week_11/data/senzory.csv` + generator.
