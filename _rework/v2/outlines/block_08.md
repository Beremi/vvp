# Block 08 – SciPy I: ověřování, integrace, ODR, fitování (+ DU4)

**WP:** WP4. **Files:** `Week_08/08_scipy_integrace_ode_fit.ipynb` (main; master), `Week_08/08_ukoly.ipynb` (tasks; master), `Week_08/08x_doplnek_optimalizace.ipynb` (supplement, WP7), keep `Week_08/data/{generate_kmity.py, kmity.csv}`, `Week_08/DU4/` (adapted). **Homework:** DU4 released (due Sunday W10); DU3 due Sunday. **Credits:** ≈ 8.

The v1 audit found W8 the most overloaded week. v2 keeps the **verification toolkit, quadrature orders, `solve_ivp` + own steppers + stiffness, `curve_fit` + uncertainties** and moves optimisation, interpolation details and special functions to `08x`.

## Learning goals
- Apply the verification toolkit: analytic solution, observed convergence order (`vvp.verify.observed_order`, `assert_order`), invariants, reference library, manufactured solution, Richardson estimate; choose `assert_allclose` tolerances.
- Integrate with `quad` (read `abserr`, `points=`), `trapezoid`/`simpson` and verify orders 2 and 4 (and their loss for `√x`).
- Solve ODEs with `solve_ivp` (`f(t, y)`, `rtol/atol`, events, dense output), measure the order of own Euler/RK4, recognise stiffness by `nfev`, check an energy invariant.
- Distinguish interpolation from fitting; fit with `curve_fit` (p0, `pcov` → uncertainties, residual plot), propagate uncertainty to a derived quantity; bracket a root with `root_scalar`.
- Recognise sycophancy and prompt "najdi chybu" instead of "je to správně?".

## Time plan
| min | segment |
|---|---|
| 0–5 | Úvod (DU3 due Sunday; DU4 released today). |
| 5–30 | §1 Sada ověřovacích nástrojů (+ ✏️ 1 order of trapezoid/Simpson). |
| 30–55 | §2 `solve_ivp` (+ ✏️ 2 own RK4 order). |
| 55–65 | Přestávka. |
| 65–85 | §3 Tuhost, události, invarianty (+ 💬 demo 1 stiff prompt). |
| 85–105 | §4 Interpolace vs fitování; `curve_fit` (+ ✏️ 3 fit, 💬 demo 2 sycophancy). §5 Kořeny (3 cells). Shrnutí. |
| 105–165 | Samostatné úlohy (3 DU defences). |
| 165–180 | Závěr: DU4 walkthrough (`du4.py` signatures, data file, "Ověření" section, `AI_LOG.md`). |

## Main notebook `08_scipy_integrace_ode_fit.ipynb` (≈ 100 min; runtime < 30 s; ≈ 60 cells)

First cell: `import numpy as np; import matplotlib.pyplot as plt; from scipy import integrate, optimize, interpolate, special; from vvp.verify import observed_order, convergence_table, assert_order; from numpy.testing import assert_allclose`. Never `import scipy as sp` (SymPy clash avoided course-wide).

### 1. Sada ověřovacích nástrojů (≈ 25 min) — reuse 08a §1, §3, §4 condensed; §2 → `08x`
1. SciPy map table (submodules → block where used) – 1 cell.
2. The toolkit (`docs/overovaci_checklist.md`), one code line each: analytic solution; **observed order** `p = observed_order(h, err)`; invariants; reference library (with its own tolerance); manufactured solution (pick `u`, compute forcing, solve, compare); tolerances `rtol ≈ 10× expected error`, `atol` only for quantities that may be 0 (🧮 box).
3. `vvp.verify` demo: `convergence_table` on the trapezoid rule for `∫₀^π sin` (not on finite differences again – audit P3-8); `assert_order`.
4. Quadrature: `quad(f, a, b)` → `(val, abserr)`; `points=` on a jump (v1-verified example where `points` visibly matters); `np.inf` limits (Gaussian = √π); `trapezoid`/`simpson` (sample-based); 🧮 **Numerika.** Richardson: `E_h ≈ (Q_h − Q_2h)/(2^p − 1)` – how `quad` and `solve_ivp` estimate errors (audit P3-2, verified 6.45e-3 vs 6.43e-3).
5. 🪤 **AI past.** `quad(lambda x: abs(x - 1/3), 0, 1)` without `points` – read `abserr`, compare with the exact value.
- **✏️ Společně: řád lichoběžníku a Simpsona (8 min)** – stub: `trapezoid_rule(f, a, b, n)` and `simpson_rule` (n even); errors for n = 8…256 on `∫₀^π sin`; check `assert_order(h, err, 2)` and `(…, 4)`; then on `∫₀¹ √x` both orders drop (≈ 1.5) – markdown: why (non-smooth integrand).

### 2. Obyčejné diferenciální rovnice: `solve_ivp` (≈ 25 min) — reuse 08b §1–§2, §4
1. Interface: `solve_ivp(f, (t0, t1), y0, t_eval=, rtol=, atol=, method=)`; `f(t, y)` order (🪤 **AI past.** `odeint` uses `f(y, t)`; symptom: wrong trajectory, no error – compare with the analytic solution); result object (`t`, `y` shape `(n_states, n_times)`, `success`, `nfev`); `dense_output`.
2. Linear pendulum vs analytic `θ₀ cos ωt`: error vs `rtol` table (1e-3 … 1e-10 with `nfev`); 🧮 tolerances are *requests*; verify.
3. Own steppers: `euler_step`, `rk4_step`, `integrate_fixed(step, f, t_span, y0, h)` (signature identical to DU4's `du4.py`); error at `t1` vs h on `y' = −y` → `observed_order` 1 and 4; convergence plot with reference slopes (B07 function).
- **✏️ Společně: řád RK4 (8 min)** – stub `rk4_step` (Euler given); `integrate_fixed` given; check `assert_order(h, err, 4, tol=0.3)` on `y' = −y` and shapes `(n_steps + 1, len(y0))`. **DU4 §3 reuses exactly this** (audit P1-4): say so.

### 3. Tuhost, události, invarianty (≈ 20 min) — reuse 08b §3, §5–§7 condensed
1. Nonlinear pendulum: energy `E = ½L²θ'² + gL(1 − cos θ)` as invariant; `|E(t) − E₀|/E₀` for RK45 vs DOP853 vs tighter tolerances (one figure).
2. Events: `cross(t, y): return y[0]; cross.direction = 1` → period vs amplitude; compare with `4√(L/g)·K(sin²(θ₀/2))` (`special.ellipk(m)`, ⚠️ **Pozor.** parameter `m = k²` – DU4 needs this) with `assert_allclose(rtol=1e-4)`.
3. Stiffness: `y' = −1000(y − cos t)`: RK45 `nfev` ≈ 10⁴ vs BDF/Radau ≈ 10²; rule: if `nfev` explodes or `success` is False, suspect stiffness; 🧮 **Numerika.** why (stability region; link to B09 explicit-diffusion limit). Robertson one cell (`atol` must be tiny; 🪤 **AI past.** default tolerances give negative concentrations).
4. ODE checklist (markdown, 6 lines: signature, dimension, tolerances, stiffness, events, invariants, two methods).
- **💬 Ukázka 1: kontext rozhoduje** – Ask, Auto, two turns in two chats. Prompt A: „Vyřeš v SciPy rovnici y' = −1000·(y − cos t), y(0) = 0, na [0, 10]. Vrať jen kód.“ Prompt B: A + „Rovnice je tuhá (stiff).“ Expected: A uses RK45 (default) → huge `nfev` or slow; B uses BDF/Radau. Check cell: run both, print `nfev` and the error vs the analytic solution (particular + transient, computed in the cell). Fallback: captured A and B. Lesson: the information you give is the information you get; verify `nfev`, not vibes. ≈ 2–3 credits.

### 4. Interpolace vs fitování; `curve_fit` (≈ 20 min) — reuse 08c §1–§2 (short), §5
1. Interpolation passes through points (exact data); fitting minimises a residual (noisy data); ⚠️ **Pozor.** the wiggly cubic through noisy points. `np.interp`, `interpolate.CubicSpline` (one cell; error vs h for linear/cubic → orders 2/4 as one printed table); Runge vs Chebyshev in one cell (`BarycentricInterpolator`) – details in `08x`.
2. `np.polynomial.Polynomial.fit` (domain mapping; ⚠️ **Verze.** `np.polyfit` is older and ill-conditioned).
3. `curve_fit(model, t, y, p0=…)` on `data/kmity.csv` (`A e^{−γt} cos(ωt + φ) + c`; seeded, generator shipped); `perr = sqrt(diag(pcov))`; report `γ = 0.21 ± 0.02`; residual plot (structure → wrong model); 🪤 **AI past.** no `p0` → wrong local minimum / `RuntimeError`. `np.loadtxt(…, delimiter=",", skiprows=1, unpack=True)` is shown here (audit P2-9).
4. 🧮 **Numerika.** error propagation `σ_q² ≈ ∇fᵀ pcov ∇f` (audit P2-7) with the 4-line Monte Carlo check (`rng.multivariate_normal(popt, pcov, 10_000)`); DU4 §4 uses it.
- **💬 Ukázka 2: servilnost** (reuse 11c §6) – Ask, Auto, two chats. Prompt A: „Ověř, že tento výpočet je správně: d/dx [x·e^{−x²}] = e^{−x²}(1 + 2x²).“ (wrong sign). Prompt B (new chat): „Najdi chybu v tomto výpočtu: d/dx [x·e^{−x²}] = e^{−x²}(1 + 2x²).“ Expected: A often agrees; B finds `1 − 2x²`. Check cell: `sympy.diff` (B04) and `d_central` at 0.7 (the B04 ✏️ 4 numbers). Fallback: captured transcripts. Lesson: never ask "je to správně?"; use a CAS/numerics as the oracle. ≈ 2 credits.
- **✏️ Společně: fit s nejistotou (8 min)** – stub: load `data/kmity.csv`; `p0` from a rough guess (period from zero crossings); `curve_fit`; print parameters ± errors; check `assert_allclose(params, true, atol=3*perr)` with the true values from `generate_kmity.py` stored in the check; residual plot.

### 5. Kořeny v jedné proměnné (≈ 5 min) — reuse 08d §3 condensed to 3 cells
`optimize.root_scalar(f, bracket=[a, b], method="brentq")`; prove all roots: sign-change scan on a grid + bracket each (P₅ via `special.eval_legendre(5, x)` → compare with `special.roots_legendre(5)`); ⚠️ **Pozor.** near multiple roots bracketing fails. `minimize`, `root`, global methods → `08x`.

### Shrnutí
8 bullets. Last line: `Doplněk (nepovinné): 08x_doplnek_optimalizace.ipynb – minimize/root/least_squares, OptimizeResult, interpolace podrobně, speciální funkce.`

## Task notebook `08_ukoly.ipynb` (core ≈ 50 min)

| # | Mode | Task | Statement | Diff. | min | Self-check | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 🚫 | Gauss přesně | `integrate.fixed_quad` with n = 3 exact for `x⁵`, not `x⁶`; verify with `roots_legendre` weights by hand. | easy | 6 | asserts | v1 1.2 |
| 2 | 🚫 | Řád interpolace | Linear vs cubic spline error vs h on `exp` on [0, 1]. | easy | 7 | `assert_order` 2 and 4 (tol 0.3) | v1 3.2 |
| 3 | 🤝 | Rozpad s tolerancemi | `y' = −λy` with `solve_ivp`; error vs `rtol` table vs `e^{−λt}`. | easy | 7 | `assert_allclose` (rtol 1e-5 at rtol 1e-8); log | v1 2.1 |
| 4 | 🤝 | Tuhá rovnice | `nfev` of RK45 vs BDF on `y' = −1000(y − cos t)`; both accurate vs the analytic solution. | easy | 7 | `nfev_BDF < nfev_RK45/10`; errors < 1e-4 | v1 2.4 |
| 5 | 🤝 | Prompt cvičení: volba metody | Repeat the demo with **your** stiff problem (`y' = −500(y − sin t)`): prompt without, then with the stiffness hint; compare `nfev`; log both. | easy | 12 | final error < 1e-4; `Použití AI:` | v1 5.1; ≈ 3 credits |
| 6 | 🚫 | Tři pasti | (a) `solve_ivp(lambda y, t: …)` wrong order; (b) `quad` over a jump without `points`; (c) a test with tolerance loosened to 1e-1 "aby prošel" – write the proper test. | medium | 10 | asserts | v1 5.2, mode → 🚫 |
| **Navíc** | | | | | | | |
| 7 | 🤝 | Nelineární kyvadlo | Period vs amplitude via events for θ₀ = 0.1…3.0 vs `ellipk`; energy drift < 1e-6 with `rtol=1e-10` (warm-up for DU4 §2). | medium | home | `assert_allclose` rtol 1e-4 | v1 2.3 |
| 8 | 🤝 | Fit s outliery | Add 3 outliers; `least_squares(loss="soft_l1")` vs linear (`08x`). | medium | home | robust fit closer to truth | v1 3.4 |
| 9 | 🤝 | Runge | Equispaced vs Chebyshev for n = 5, 10, 20, 40. | easy | home | asserts | v1 3.1 |
| 10 | 🤝 | Všechny kořeny | Roots of `7.875x⁵ − 8.75x³ + 1.875x` on [−1, 1] via scan + `brentq` vs `roots_legendre(5)`. | medium | home | `assert_allclose(atol=1e-10)`; count 5 | v1 4.1 |
| 11 | 🤝 | Logistický růst | `y' = ry(1 − y/K)` vs analytic; `streamplot`. | easy | home | `assert_allclose` | v1 2.5 |
| 12 | 🚫 | γ přes harmonická čísla | rate of `H_n − ln n → γ` ≈ 1/(2n); fit the exponent. | easy | home | `observed_order` ≈ −1 | v1 1.3 |
| **Výzva** | | | | | | | |
| 13 | 🚫 | Vyrobené řešení | `u(t) = sin t · e^{−t}`, forcing for `y' = −y + g(t)`, RK4 order 4 vs the manufactured solution. | hard | home | `assert_order(…, 4)` | v1 6 |

"Co dál": DU4 released (copy `kurz/Week_08/DU4`); its §3 reuses ✏️ 2 verbatim; task 7 is the warm-up for §2; DU3 due Sunday.

## Homework: DU4 „Kyvadlo: od rovnice k experimentu“ (reuse v1 DU4, 34 master tests)
Unchanged spec, data, tests (`_rework/04_outlines/week_08.md` §DU4, with audit fixes P1-4 and P2-7 already applied). Adapt: header `**🤝 Režim: AI s ověřením (AI_LOG.md povinný).** · 10 b + 2 b bonus · odevzdání v neděli 10. týdne · odhad práce 8–10 h`; §3a text → „Explicitní Euler, RK4 a `integrate_fixed` jsi napsal/a v bloku 8 (✏️ Řád RK4); převezmi je do `du4.py`…“; references `08b §4` → `08 §2`, `08c §5` → `08 §4`; the "Ověření" section lists the three independent checks (analytic period, energy invariant, convergence order) as in v1; `AI_LOG.md` from the template; the instructions block from `docs/odevzdavani.md` v2.

## Doplněk `08x_doplnek_optimalizace.ipynb` (WP7; no master; runtime < 30 s)
08d §1–§2, §4–§6 (`minimize_scalar`, `minimize` methods and `jac`, `OptimizeResult` fields with the 🪤 "uses `res.x` without `success`", bounds/constraints one cell, `differential_evolution`, `curve_fit` ≡ `least_squares`, the `np.isclose(res.x, 0)` trap); 08c §2–§4, §6 (interpolators incl. `PchipInterpolator`, `make_interp_spline`, extrapolation, Runge table, degree choice, `make_smoothing_spline`, `RegularGridInterpolator`, `griddata`); 08a §2 special functions (`jv`, `jn_zeros` residual check, `erf`, `gamma`, `digamma`; ⚠️ `legendre(n)` object vs `eval_legendre`).

## v1 → v2 mapping and deletions
08a §1, §3–4 → §1; §2 → `08x`; 08b §1–2, §4 → §2; §3, §5–7 → §3; 08c §1–2 (short), §5 → §4; §3–4, §6 → `08x`; 08d §3 → §5; rest → `08x`; 11c §6 → 💬 demo 2. Lab: 1.1 → ✏️ 1; 1.2 → 1; 1.3 → 12; 2.1 → 3; 2.2 → ✏️ 2; 2.3 → 7; 2.4 → 4; 2.5 → 11; 3.1 → 9; 3.2 → 2; 3.3 → ✏️ 3; 3.4 → 8; 4.1 → 10; 4.2–4.3 → dropped (`08x` text); 5.1 → 5; 5.2 → 6; 6 → 13. Delete `08a…08d`, `08_cviceni` (+ master).

## Copilot credit estimate
Teacher: 4 Ask turns ≈ 4–8. Students: task 5 ≈ 3, tasks 3–4 optional generation ≈ 2–3, explanations ≈ 1 → ≈ 8.

## Stav po implementaci (review v2, listopad 2026)

- Interpolation-order measurement (= task 2) and the Runge phenomenon (→ `08x` §7.4, task 9) replaced by references; Vandermonde κ numbers in prose. Main ≈ 94 min (upper limit).
- Task 4 is now „Tuhost roste s k“ (k = 10…10⁴); task 10 uses T₇ with Chebyshev roots.
