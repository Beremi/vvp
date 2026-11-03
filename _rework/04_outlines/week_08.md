# Week 08 — SciPy I: integrace, ODR, interpolace/fitování, optimalizace (+ DU4 released)

**Work package:** WP4. **AI mode:** 🤝 (verification toolkit tasks in the lab §1 are 🚫).
**Prerequisites:** W6 (linalg, conditioning), W7 (convergence plots), W3 (finite differences), W4 (closures/callbacks). **Lecture:** 08a (15 min), 08b (30 min), 08c (25 min), 08d (20 min). **Lab:** `08_cviceni.ipynb`. **Homework:** DU4 released (due Sunday of W10); DU3 due Sunday.

## Learning goals
- Navigate SciPy's submodules; use `scipy.special` correctly (`eval_legendre`, `roots_legendre`, Bessel); apply the **verification toolkit**: analytic solution, observed convergence order (`vvp.verify.observed_order`), invariants, reference library, manufactured solution; choose `assert_allclose` tolerances.
- Integrate with `quad` (error estimate, `points=`, infinite limits), `dblquad`, sample-based `trapezoid`/`simpson` and verify their orders (2, 4; order loss on non-smooth integrands); Gauss–Legendre exactness.
- Solve ODEs with `solve_ivp` (`f(t, y)`, `t_eval`, `rtol/atol`, `dense_output`, `events`, methods), recognise stiffness (RK45 vs BDF/Radau nfev), check invariants (energy), measure the order of own Euler/RK4 steppers.
- Distinguish interpolation from approximation; use `np.interp`, `CubicSpline`, `PchipInterpolator`, `make_interp_spline`, Chebyshev nodes vs Runge; fit with `Polynomial.fit`, `curve_fit` (p0, covariance → uncertainties), `least_squares`; `RegularGridInterpolator`.
- Optimise with `minimize_scalar`, `minimize` (methods, `jac`), read `OptimizeResult`, use `root_scalar` with brackets and `root`, prove all roots were found, know global methods exist.

## Reuse / fix notes
- `08a`: merged into a 1-cell map; `scipy.fftpack` **never** mentioned except in W9's 🕰️ box.
- `08b`: keep the residual-check idiom and Bessel plot; **fix** `legendre(n, x)` → `eval_legendre(n, x)`; `jn` → `jv`; link Legendre roots ↔ Gauss quadrature.
- `08e`: `fmin/fminbound` → `minimize_scalar`/`minimize`; add multivariate, `jac`, `OptimizeResult`, `curve_fit`/`least_squares` (absent from the old course), bracketing proof, tolerances.
- `08f`: `interp1d` (legacy) → modern classes; make interpolation-vs-fitting explicit; Runge/Chebyshev; `Polynomial.fit`; error vs h.
- `08g`: `odeint` → `solve_ivp` (🪤 argument order); nonlinear pendulum, stiffness, tolerances, events, order of own steppers; label "úhel" not "poloha".
- `08_ukoly`: keep γ via digamma (as a limit-rate exercise), audio goes to W9, `quad` tasks with analytic checks, decay ODE with analytic check; the P₅ roots task is **linked** to `roots_legendre` and to W11 SymPy.

---

## `08a_scipy_mapa_a_overovani.ipynb` — „Mapa SciPy a sada ověřovacích nástrojů“ (~26 cells)

1. **Mapa** — table of submodules with one-line purpose and the week where used (`linalg`, `sparse`, `sparse.linalg`, `sparse.csgraph`, `fft`, `signal`, `integrate`, `interpolate`, `optimize`, `special`, `spatial`, `stats`, `ndimage`, `io`); `from scipy import integrate` style (never `import scipy as sp` to avoid the sympy clash).
2. **`scipy.special`** — `eval_legendre(n, x)` (⚠️ `legendre(n)` returns a polynomial object — 🪤 the old materials and AI code use `legendre(n, x)` which silently returns the monic polynomial), `roots_legendre(n)` (nodes & weights), `jv/yv` Bessel + plot J₀…J₃, `jn_zeros` + residual check (keep), `erf`, `gamma`, `ellipk` (for DU4; parameter `m = k²` ⚠️), `digamma`.
3. **Sada ověřovacích nástrojů** (the formal toolkit; `docs/overovaci_checklist.md`): (1) analytic solution; (2) **observed order**: `p = observed_order(h, err)`; expect p ≈ theory; a drop signals a bug or a non-smooth problem; (3) invariants (symmetry, conservation, positivity, row sums); (4) reference library (SciPy) — with the caveat that the reference has its own tolerance; (5) manufactured solution: pick `u`, compute the forcing `f = L u`, solve, compare; (6) tolerances: `assert_allclose(x, x_ref, rtol=…, atol=…)` with `rtol` ≈ 10× expected error, `atol` only for quantities that may be 0 — 🧮 box; `vvp.verify` demo (`convergence_table`, `assert_order`).
4. **Kvadratura** — `quad(f, a, b)` → `(val, abserr)`; check `abserr`; `points=` for kinks (🪤 AI past: `quad(np.abs, -1, 1)` fine but `quad(lambda x: np.abs(x - 1/3), 0, 1)` gives a poor `abserr` without `points=[1/3]` — implementer: verify the actual behaviour and pick an integrand where `points` visibly matters, e.g. a jump), `np.inf` limits (Gaussian = √π), `dblquad`; sample-based: `trapezoid`, `simpson`, `cumulative_trapezoid`; **order demo**: errors for `∫₀^π sin` with n = 8…256 → `observed_order` ≈ 2 (trapezoid), ≈ 4 (Simpson); for `∫₀¹ √x` the orders drop (≈ 1.5) — 🧮; `fixed_quad` (Gauss) exact for polynomials of degree ≤ 2n−1 (`assert_allclose`).
5. Shrnutí / Ověř se.

## `08b_ode_solve_ivp.ipynb` — „Obyčejné diferenciální rovnice: `solve_ivp`“ (~40 cells; runtime < 20 s)

1. **Rozhraní** — `solve_ivp(f, (t0, t1), y0, t_eval=…, rtol=1e-6, atol=1e-9, method="RK45")`; `f(t, y)` order (🕰️/🪤 `odeint` uses `f(y, t)` — AI mixes them; the symptom: wrong trajectory, no error); the result object (`t`, `y` shape `(n_states, n_times)`, `success`, `nfev`, `message`); `dense_output=True` → `sol.sol(t)`.
2. **Lineární kyvadlo vs analytické řešení** (keep): `θ'' = −(g/L) θ` as a system; compare with `θ0 cos(ω t)`; error vs `rtol` table (rtol 1e-3 … 1e-10 vs max error and nfev) — 🧮 tolerances are *requests*, verify.
3. **Nelineární kyvadlo** — `sin θ`; energy `E = ½ L² θ'² + gL(1 − cos θ)` as an invariant: plot `|E(t) − E0|/E0` for RK45 vs `DOP853` vs tighter tolerances; period vs amplitude via **events** (`def cross(t, y): return y[0]; cross.direction = 1`), compare with `T = 4 √(L/g) K(sin²(θ0/2))` (`ellipk`) — `assert_allclose` rtol 1e-4.
4. **Vlastní krokovače a jejich řád** — `euler_step`, `rk4_step`, `integrate_fixed(step, f, t_span, y0, h)`; error at `t1` vs h on `y' = −y` (analytic) → `observed_order` 1 and 4 (log-log plot with reference slopes); this is the pattern used in DU4 and project tests.
5. **Tuhé (stiff) rovnice** — `y' = −1000 (y − cos t)`, `y(0)=0`: RK45 nfev ≈ 10⁴–10⁵ vs `BDF`/`Radau` ≈ 10²; explain (stability region, step-size restriction); Robertson system one cell (`atol` must be tiny for the small component — 🪤 AI past: default tolerances give negative concentrations); rule: if `nfev` explodes or `success` is False, suspect stiffness.
6. **Systémy a fázový portrét** — Lotka–Volterra; `streamplot` direction field (W7) + trajectories; conserved quantity `V = δx − γ ln x + βy − α ln y` as invariant check.
7. **Checklist pro ODR** (markdown): f signature, dimension of `y`, tolerances, stiffness, events, invariants, compare two methods.
8. Shrnutí / Ověř se.

## `08c_interpolace_a_fitovani.ipynb` — „Interpolace vs. aproximace“ (~36 cells)

1. **Rozdíl** — interpolation passes through points (exact data); approximation/fitting minimises a residual (noisy data). ⚠️ interpolating noisy data is wrong (show the wiggly cubic through noisy points — the old notebook did this without comment).
2. **Interpolace** — `np.interp` (linear), `CubicSpline(x, y, bc_type="natural"|"not-a-knot"|"clamped")`, `PchipInterpolator` (shape-preserving), `make_interp_spline(k=3)`, extrapolation behaviour (`extrapolate=False` → nan); 🕰️ `interp1d` is legacy; error vs h for linear (order 2) and cubic (order 4) on `sin` — `observed_order`.
3. **Rungeho jev** — degree-n polynomial through equispaced nodes of `1/(1+25x²)` vs Chebyshev nodes (`BarycentricInterpolator`); max error vs n table (equispaced diverges, Chebyshev converges) — 🧮; Legendre/Chebyshev link to `roots_legendre`.
4. **Aproximace** — `np.polynomial.Polynomial.fit(x, y, deg)` (domain mapping; `.convert()`; 🕰️ `np.polyfit` is older and ill-conditioned for high degree); choosing the degree (residual vs degree; over-fitting); `make_smoothing_spline(x, y, lam=)`.
5. **Nelineární fit** — `curve_fit(model, t, y, p0=…)` for `A e^{−γt} cos(ωt + φ) + c` on seeded noisy data; `pcov` → `perr = sqrt(diag(pcov))`; report `γ = 0.21 ± 0.02`; residual plot (structure → wrong model); importance of `p0` (🪤 AI past: no `p0` → `RuntimeError`/wrong local minimum); `least_squares(residuals, p0, jac=…)` with `loss="soft_l1"` for outliers one cell; `curve_fit` is `least_squares` underneath.
6. **Vícerozměrná** — `RegularGridInterpolator` on a 2-D grid; `griddata` for scattered points (1 cell).
7. Shrnutí / Ověř se.

## `08d_optimalizace.ipynb` — „Optimalizace a hledání kořenů“ (~34 cells)

1. **Skalární** — `minimize_scalar(f, bracket=…)`/`bounds=` + `method="bounded"`; local minima depend on the start (keep the message: plot first, bracket by eye).
2. **Vícerozměrná** — Rosenbrock; `minimize(f, x0, method="Nelder-Mead")` vs `"BFGS"` vs `"BFGS"` with analytic `jac` (nfev table); `OptimizeResult` fields: **read `success`, `message`, `nfev`, `nit`** (🪤 AI past: code that uses `res.x` without checking `success`); `options={"maxiter": …}`; bounds (`L-BFGS-B`) and one constraint example (`SLSQP`, `constraints=[{"type": "eq", "fun": …}]`); `jac` from SymPy comes in W11.
3. **Kořeny** — `root_scalar(f, bracket=[a, b], method="brentq")`, Newton with `fprime`, `x0`; multivariate `root(F, x0, jac=J)`; **prove you found all roots**: sign-change scan on a grid + bracket each (P₅ = `eval_legendre(5, x)`: 5 roots) → compare with `roots_legendre(5)` (`assert_allclose`); 🧮 near multiple roots bracketing fails — say so.
4. **Globální** — `differential_evolution(f, bounds, seed=42)` one cell; `basinhopping` mention.
5. **Fit = optimalizace** — `curve_fit` ≡ `least_squares`; writing your own residual and calling `least_squares`.
6. 🪤 AI past: `np.isclose(res.x, 0.0)` used to test a root of `x³` (true root but `atol` default hides a wrong answer at 1e-9) — pick a convincing variant; and `fsolve` without checking `ier`.
7. Shrnutí / Ověř se.

---

## `08_cviceni.ipynb` — „Cvičení 8: SciPy I“

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Vlastní kvadratura | `trapezoid_rule(f, a, b, n)`, `simpson_rule` (n even); orders via `observed_order` on `∫₀^π sin`; on `∫₀¹ √x` orders drop — explain. | medium | 🚫 | `assert_order(h, err, 2)`, `(…, 4)`; drop detected |
| 1.2 ⭐ Gauss | `fixed_quad` with n=3 exact for `x⁵` but not `x⁶`; verify with `roots_legendre` weights by hand. | easy | 🚫 | asserts |
| 1.3 ➕ γ přes digamma | γ = lim (digamma(n+1) − ln n)? (implementer: use `digamma(n) − ln(n) → 0` and `H_n − ln n → γ`); rate of convergence of `H_n − ln n` to `euler_gamma` ≈ 1/(2n) → fit the exponent. | easy | 🚫 | `observed_order` on n ≈ −1 |
| 2.1 ⭐ Rozpad | `y' = −λy` with `solve_ivp`; compare with `e^{−λt}`; error vs `rtol` table. | easy | 🤝 | `assert_allclose` (rtol 1e-5 at rtol 1e-8) |
| 2.2 ⭐ Vlastní Euler/RK4 | Implement `integrate_fixed`; `observed_order` on `y' = −y` and on the linear pendulum (system). | medium | 🚫 | `assert_order(…, 1)`, `(…, 4)` |
| 2.3 ⭐ Nelineární kyvadlo | Period vs amplitude (events) for θ0 = 0.1…3.0 rad; compare with `ellipk` formula; energy drift < 1e-6 relative with `rtol=1e-10`. | medium | 🤝 | `assert_allclose` rtol 1e-4; drift assert |
| 2.4 ⭐ Tuhá rovnice | `y' = −1000(y − cos t)`: nfev of RK45 vs BDF; both accurate vs the analytic solution (compute it: particular + transient). | easy | 🤝 | assert `nfev_BDF < nfev_RK45 / 10` and both errors < 1e-4 |
| 2.5 ➕ Logistický růst | `y' = ry(1 − y/K)`; analytic solution check; `streamplot` of the field. | easy | 🤝 | `assert_allclose` |
| 3.1 ⭐ Runge | Equispaced vs Chebyshev for n = 5, 10, 20, 40: max error table. | easy | 🤝 | assert Chebyshev error < equispaced at n=20; equispaced error at n=40 > 1 |
| 3.2 ⭐ Řád interpolace | Linear vs cubic spline error vs h on `exp` on [0, 1]. | easy | 🚫 | `assert_order` 2 and 4 (tol 0.3) |
| 3.3 ⭐ Fit tlumených kmitů | Load `data/kmity.csv` (t, y) — generated with seed; `curve_fit` with `p0` from a rough guess (period from zero crossings); parameters ± errors; residual plot; markdown: are residuals structureless? | medium | 🤝 | `assert_allclose(params, true, atol=3*perr)` with the true values stored in the check (they are in `data/generate_kmity.py`) |
| 3.4 ➕ `least_squares` s outliery | Add 3 outliers; compare `loss="linear"` vs `"soft_l1"`. | medium | 🤝 | assert robust fit closer to truth |
| 4.1 ⭐ Všechny kořeny | Roots of `7.875x⁵ − 8.75x³ + 1.875x` on [−1, 1] via scan + `brentq`; compare with `roots_legendre(5)` (it is P₅ up to a factor — say so). | medium | 🤝 | `assert_allclose(sorted roots, roots_legendre nodes, atol=1e-10)`; count == 5 |
| 4.2 ⭐ Globální maximum | `exp(−x²) − 1.1 exp(−(x−2)²)` on [−3, 5] (keep): plot, bracket, `minimize_scalar`, confirm with `differential_evolution`. | easy | 🤝 | assert both agree to 1e-6 |
| 4.3 ⭐ Rosenbrock s gradientem | nfev with and without `jac`; check `res.success`. | easy | 🤝 | assert `success` and `nfev_jac < nfev_nojac` |
| 5.1 ⭐ Prompt cvičení: volba metody | Ask the assistant to "solve the stiff ODE from 2.4 with SciPy" **without** mentioning stiffness; inspect `nfev` and method; then re-prompt stating stiffness; log both. | easy | 🤝 | assert the final solution's error < 1e-4 |
| 5.2 ⭐ 🪤 Tři pasti | (a) `solve_ivp(lambda y, t: …)` wrong order (silently wrong trajectory → compare with analytic); (b) `quad` over a jump without `points=`; (c) a test whose tolerance was loosened to 1e-1 "to pass" — write the proper test. | medium | 🤝 | asserts |
| 6 🏆 Vyrobené řešení | Choose `u(t) = sin t·e^{−t}`, compute the forcing for `y' = −y + g(t)`, solve, verify `observed_order` of your RK4 against the manufactured solution. | hard | 🚫 | `assert_order(…, 4)` |

Teacher notes: masters in `_solutions/Week_08/`. `data/generate_kmity.py` (seed 2027; `A=1.3, γ=0.25, ω=4.0, φ=0.3, c=0.1, σ=0.05`, 200 points on [0, 10]) writes `data/kmity.csv` (header `t,y`); commit the CSV.

---

## DU4 — „Kyvadlo: od rovnice k experimentu“ (`Week_08/DU4/`; 8 b + 2 b; 🤝 + `AI_LOG.md`; due Sunday of W10; effort 6–8 h)

**Files:** `zadani.ipynb`, `du4.py`, `tests/test_du4.py`, `AI_LOG.md` (template copied), `data/generate_kyvadlo.py` + `data/kyvadlo_mereni.csv`, `_solutions/Week_08/DU4/…` (incl. a second generated dataset with a different seed for hidden tests).

**Module signatures:**
```python
def pendulum_rhs(t: float, y: NDArray, g: float = 9.81, L: float = 1.0, gamma: float = 0.0) -> NDArray   # y = [theta, omega]; damping -gamma*omega
def simulate(theta0: float, omega0: float, t_span: tuple[float, float], *, g=9.81, L=1.0, gamma=0.0, rtol=1e-8, atol=1e-10, t_eval=None) -> OdeResult
def energy(y: NDArray, g=9.81, L=1.0) -> NDArray                      # E = 0.5*L**2*omega**2 + g*L*(1 - cos theta), per column
def period_numeric(theta0: float, *, g=9.81, L=1.0) -> float           # via events (upward zero crossings)
def period_exact(theta0: float, *, g=9.81, L=1.0) -> float             # 4*sqrt(L/g)*ellipk(sin(theta0/2)**2)
def rk4_step(f, t, y, h) -> NDArray;  def euler_step(f, t, y, h) -> NDArray
def integrate_fixed(step, f, t_span, y0, h) -> tuple[NDArray, NDArray]  # (t, Y) with Y shape (n_steps+1, len(y0))
def model(t, A, gamma, omega, phi, c) -> NDArray                        # damped oscillation model for the fit
def fit_measurement(t, y, p0=None) -> tuple[NDArray, NDArray]           # (params, perr) via curve_fit; p0 estimated from zero crossings if None
```

**Tasks:**
1. Undamped nonlinear pendulum: simulate θ0 = 0.5, 1.5, 3.0; plot θ(t); energy drift vs rtol (table); markdown on what the drift tells you.
2. Period vs amplitude: numeric vs `period_exact` for 10 amplitudes; relative error table; plot `T(θ0)/T_small`.
3. Own steppers: `observed_order` of Euler (1) and RK4 (4) on the pendulum against a high-accuracy `solve_ivp` reference (`rtol=1e-12`); convergence plot with reference slopes.
4. Experiment: `data/kyvadlo_mereni.csv` (columns `t,theta`; damped small-amplitude pendulum with noise; generated with `gamma=0.15, omega=3.13, A=0.25, phi=0.1, c=0.02, sigma=0.01`, seed 2027, 400 samples on [0, 15]); fit `model`; report `γ`, `ω` with uncertainties; residual plot; derive `g` from `ω` assuming `L = 1 m` and compare with 9.81 (consistency within 3σ — the data are generated so that it is; say that in the solution notes).
5. **Ověření** section: list the three independent checks used (analytic period, energy invariant, convergence order) and the tolerances chosen, with one sentence each on why they are independent of the code.
6. `AI_LOG.md` (mandatory even if "nepoužito").
7. ➕ Bonus (2 b): driven damped pendulum `γ=0.5, F cos(ωd t)` with `F = 1.2` → chaotic; Poincaré section (sample at every drive period) scatter plot; sensitivity to initial conditions (two runs differing by 1e-8 diverge) — 🧮 what that means for verification.

**Visible tests (~10):** `pendulum_rhs` shape and small-angle linearisation (`rhs ≈ [ω, −(g/L)θ]` for θ=1e-4); `energy` constant for `simulate(…, rtol=1e-10)` within 1e-7 relative; `period_numeric(0.01) ≈ 2π√(L/g)` (rtol 1e-4); `period_numeric(2.0) ≈ period_exact(2.0)` (rtol 1e-4); `rk4_step` exact for `y' = 1` and 4th order on `y' = y` (one-step error ≈ h⁵/120); `integrate_fixed` output shapes; `observed_order` of RK4 ≥ 3.7 on `y' = −y`; `model` at `t=0` equals `A cos φ + c`; `fit_measurement` on the provided CSV returns `gamma` within ±0.03 of 0.15 and `omega` within ±0.03 of 3.13 (loose public bounds).
**Hidden tests:** second dataset (different seed/params) with 3σ bounds; damping option `gamma > 0` reduces energy monotonically; `period_exact(θ0→π)` diverges (large); Euler order ≈ 1; `simulate` returns `success`; timing of `period_numeric` < 1 s; `t_eval` respected.

**Rubric:** tests 3 b; plots + tables + written interpretation (1–4) 3 b; "Ověření" section + AI log quality 2 b; bonus 2 b. **Oral:** "what does `rtol` promise?", "why RK45 struggles on a stiff problem", "show the line where the event is defined and change its direction".
