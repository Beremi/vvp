# Block 04 – Funkce, uzávěry, třídy; SymPy jako orákulum (+ DU2)

**WP:** WP2. **Files:** `Week_04/04_funkce_a_tridy.ipynb` (main; master), `Week_04/04_ukoly.ipynb` (tasks; master), `Week_04/04x_doplnek_tridy_sympy.ipynb` (supplement), `Week_04/DU2/` (adapted). **Homework:** DU2 released (due Sunday W6); DU1 in progress. **Credits:** ≈ 5.

## Learning goals
- Predict name resolution (LEGB), `UnboundLocalError`, mutate-vs-rebind of globals, closures and late binding, the mutable-default trap and its `None` fix.
- Write classes for numerical objects: `__init__`, `__repr__`, property, `classmethod`, arithmetic dunders with `NotImplemented`/reflected ops, `__matmul__`, `__eq__` + the `__hash__` rule, container dunders, `__call__`, one-level inheritance with `super().__init__`, `@dataclass`.
- Recognise over-engineering in AI-proposed designs.
- Use SymPy as an independent oracle: `symbols`, `diff`, `integrate`, `.equals`, `lambdify`; the `1/3` trap.

## Time plan
| min | segment |
|---|---|
| 0–5 | Úvod. |
| 5–30 | §1 Prostory jmen, uzávěry, výchozí argumenty (+ ✏️ 1). |
| 30–55 | §2 Třídy: základ, `repr`, property, classmethod (+ ✏️ 2). |
| 55–65 | Přestávka. |
| 65–90 | §3 Dunder metody: `Vector2D`, `Polynomial` (+ ✏️ 3); 💬 demo 1 (design critique). |
| 90–105 | §4 Dědičnost, dataclass, vlastní výjimky (short); §5 SymPy jako orákulum (+ ✏️ 4). Shrnutí. |
| 105–165 | Samostatné úlohy. |
| 165–180 | Závěr: DU2 walkthrough (expression tree = what SymPy does; FD oracle in the tests); DU defence schedule starts in B05. |

## Main notebook `04_funkce_a_tridy.ipynb` (≈ 100 min; runtime < 3 s; ≈ 60 cells)

### 1. Prostory jmen, uzávěry a výchozí argumenty (≈ 25 min) — reuse 04a condensed
1. LEGB diagram; `globals()/locals()`; ⚠️ **Záměrná chyba.** shadowing `list` → `TypeError`; `del list`.
2. Local vs global: assignment makes a local; ⚠️ **Záměrná chyba.** `x += 1` → `UnboundLocalError`; `global`; mutate vs rebind (`lst.append` inside a function changes the global list). 🔮 one box with 3 snippets (v1 04a §2 cells 12–15).
3. `nonlocal` counter (1 cell). Closures as factories: `make_polynomial(coeffs)` (Horner), `make_damped_oscillator(gamma, omega)` (used in B08); `p.__closure__`. 🪤 **AI past.** late binding `fs = [lambda: i for i in range(3)]` → all 2; fix `i=i` or factory.
4. Defaults evaluated once: `append_to(x, lst=[])` accumulates; `__defaults__`; the `None` fix; prefer `functools.cache` for caching.
5. Comprehension scope (loop variable does not leak) and module namespace – 1 cell.
- **✏️ Společně: oprav a otestuj (6 min)** – stub with the buggy `append_to` and `fs` list; fix both; check: two calls give independent lists; `[f() for f in fs] == [0, 1, 2]`.

### 2. Třídy: základ (≈ 20 min) — reuse 04b §1–§5
1. Why classes; ⚠️ **Pozor.** over-engineering ("AI rád navrhuje hierarchie; začni funkcí").
2. `class Circle` with `__init__`, `area()`, `self`, `vars(c)`; `__repr__` vs `__str__`; 🔮 `f"{c = }"` prints repr (and `f"{c = :}"` calls `__format__`); `__format__` raising on unknown spec (1 cell).
3. Class vs instance attributes; 🪤 **AI past.** mutable class attribute `items = []` shared by instances; fix in `__init__`.
4. `@property` read-only `area`; `radius` setter with `ValueError`.
5. `@classmethod` constructor `Vector2D.from_polar`, `@staticmethod` (1 cell).
- **✏️ Společně: `Circle` s kontrolou (6 min)** – stub: add a `radius` setter raising `ValueError` for negative values and a `from_area` classmethod; check: `Circle.from_area(math.pi).radius ≈ 1`, setter raises.

### 3. Dunder metody pro vědecké objekty (≈ 25 min) — reuse 04b §6–§7
1. `Vector2D`: `__add__`, `__sub__`, `__neg__`, `__mul__`/`__rmul__` (so `2 * v` works), `__truediv__`, `__matmul__` (dot), `__abs__`, `__eq__` with `isclose` **and** the consequence `__hash__ = None` (⚠️ **Záměrná chyba.** `{v}` → `TypeError`); `NotImplemented` and the A/B dispatch trace (keep the 1-cell trace, say `__add__` returning `self` is only for the trace).
2. `Polynomial(coeffs)`: `__len__`, `__getitem__` (slice via `slice.indices`), `__iter__`, `__call__` (Horner), `__add__`, `derivative()`, `__repr__`/`__str__`. 🧮 **Numerika.** `p.derivative()(x)` vs `d_central(p, x, 1e-5)` (B03 oracle) – the DU2 warm-up.
- **💬 Ukázka: dva návrhy, jedna kritika** (reuse 04b §12) – Ask, Auto, two turns. Prompt 1: „Navrhni třídu `Interval` pro intervalovou aritmetiku: sčítání, násobení, test `in`. Co nejkratší, bez dědičnosti.“ Prompt 2 (new chat): „Navrhni robustní, rozšiřitelnou třídu `Interval` pro intervalovou aritmetiku.“ Expected: a ≈ 25-line class vs an over-engineered one (ABC, validators, `__slots__`, logging). Students name ≥ 3 smells of the second. Independent check cell: for 100 random intervals (`random.Random(42)`) the product interval contains all 4 endpoint products – run on whichever design came back (paste into the cell). Fallback: both captured designs in `<details>`. ≈ 2–4 credits. Lesson: constraints in the prompt decide quality; verify with a property, not by reading.
- **✏️ Společně: `Polynomial.__mul__` (8 min)** – stub: coefficient convolution (double loop); check: `(p * q)(x) ≈ p(x) * q(x)` at 5 points and `(p*q).derivative()(x) ≈ (p'q + pq')(x)` (rtol 1e-9).

### 4. Dědičnost, dataclass, vlastní výjimky (≈ 8 min) — reuse 04b §8–§11 compressed to 3 cells
`Shape` → `Circle(Shape)` with `super().__init__(name)`, `isinstance`, "prefer composition" (1 cell); `class ConvergenceError(RuntimeError)` with `iterations, residual` attributes (1 cell); `@dataclass class Measurement` with `field(default_factory=list)`, `frozen=True` → hashable, `order=True` (1 cell). `total_ordering` and `match` on class patterns → `04x`.

### 5. SymPy jako orákulum (≈ 12 min) — new placement; reuse 11a §1–§2, §5 and 11b §1 condensed
1. `import sympy as sym`; `x = sym.symbols("x")`; `sym.diff(sym.sin(x**2), x)`, `sym.integrate(sym.exp(-x**2), (x, -sym.oo, sym.oo))`; `expr.subs`, `.evalf()`; `sym.lambdify(x, expr, "numpy")` → a plain function (NumPy arrives in B05; here call it with floats).
2. 🪤 **AI past.** `x + 1/3` (Python computes `0.333…` first) vs `sym.Rational(1, 3)`; structural `==` vs `.equals()` (🔮 `(x+1)**2 == x**2 + 2*x + 1` → False).
3. 🧮 **Numerika.** the expression tree is exactly what DU2 builds by hand; `sym.diff` is an independent oracle for your `Expr.diff` (B11-free; DU2 "Ověření" suggests it as an extra check; the mandatory DU2 oracle stays the central difference).
- **✏️ Společně: derivace ověřená třemi způsoby (6 min)** – stub: for `f(x) = x·e^{−x²}` compute `f'(0.7)` (a) by hand-written formula `e^{−x²}(1 − 2x²)`, (b) `sym.diff` + `subs`, (c) `d_central`; check all three agree (rtol 1e-6). (The same function returns in B08's sycophancy demo.)

### Shrnutí
8 bullets. Last line: `Doplněk (nepovinné): 04x_doplnek_tridy_sympy.ipynb – total_ordering, match na třídy, Ratio, SymPy úpravy a rovnice.`

## Task notebook `04_ukoly.ipynb` (core ≈ 50 min)

| # | Mode | Task | Statement | Diff. | min | Self-check | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 🚫 | Odhadni výstup (9 snippetů) | The nine scope snippets (v1 lab 1.1–1.9; the `global`+`nonlocal` `SyntaxError` item notes that nothing prints). | easy–medium | 10 | prediction dict per item | keep cells |
| 2 | 🚫 | Továrna | `make_polynomial(coeffs)` closure; check against `Polynomial` from the main notebook at 5 points. | easy | 5 | isclose | v1 1.11 |
| 3 | 🚫 | Líná posloupnost | `Squares(n)` with `__len__`, `__getitem__` (int + slice, negative), `__iter__`. | medium | 10 | `Squares(10)[2:8:2] == [4, 16, 36]`, `list(Squares(4))` | v1 4.1 |
| 4 | 🚫 | `Vector2D` rozšíření | `cross`, `rotate(phi)` (new object), `__iter__` for unpacking. | easy | 8 | `abs(v.rotate(pi/2) @ v) < 1e-12` | v1 4.2 |
| 5 | 🧑‍🏫 | Kritika návrhu | Ask the `tutor` (or Ask) for two designs of a 1-D `Interval` (prompts given, as in the demo but your own words); paste both; list ≥ 3 smells; then write **your own** ≤ 30-line version with `__add__`, `__mul__`, `__contains__` without AI. | medium | 15 | property check: product interval contains all 4 endpoint products for 100 random intervals; `Použití AI:` | v1 6.1; ≈ 2–3 credits |
| **Navíc** | | | | | | | |
| 6 | 🚫 | Cache prvočísel třikrát | default-arg cache returning a copy; closure factory; `functools.cache`. | medium | home | asserts; identity check | v1 2.2 |
| 7 | 🚫 | `Ratio` | Normalised rational class with `total_ordering`, `__hash__`, `__radd__` (needs `04x` §1). | medium | home | 200 random pairs vs `fractions.Fraction` | v1 3.1 |
| 8 | 🚫 | Vlastní výjimka | `newton(f, df, x0, tol, max_iter)` raising `ConvergenceError(iterations, residual)`. | easy | home | try/except attributes | v1 5.2 |
| 9 | 🚫 | SymPy vs DU2 příprava | For `Sin(x + Cos(x*x)) + 1` compute `sym.diff` and evaluate at 5 points; store the values – DU2 "Ověření" can compare against them. | easy | home | values match the master's hard-coded list | new (from v1 lab 11 2.2, moved earlier) |
| **Výzva** | | | | | | | |
| 10 | 🚫 | `@dataclass(frozen=True)` měření | Records; sort by `t`; group by unit; `match` on class pattern. | easy | home | asserts | v1 7 |

"Co dál": DU2 released (expression tree; `evaluate` + central-difference oracle; SymPy as an extra check); DU1 due Sunday of W5; CP1 at the start of B05 (B02–B04).

## Homework: DU2 „Symbolická derivace stromem výrazů“ (reuse v1 DU2, 40 master tests)
Unchanged spec/tests (`_rework/04_outlines/week_04.md` §DU2). Adapt: header line `**🧑‍🏫 Režim: AI jako tutor.** · 10 b + 2 b bonus · odevzdání v neděli 6. týdne · odhad práce 6–8 h`; in "Ověření" add one optional sentence: „Jako další nezávislou kontrolu můžeš použít `sympy.diff` (→ 04 §5); povinná je centrální diference.“; references to `04b §7` → `04 §3`.

## Doplněk `04x_doplnek_tridy_sympy.ipynb` (WP2; no master; runtime < 3 s)
§1 `functools.total_ordering`, `match` with class patterns, `asdict`, `slots=True` (04b §10–§11); §2 the elektrikář-free `Kruh` property example (04b §4 old) – skip; §3 SymPy more: assumptions (`positive=True`), simplification family (`expand/factor/cancel/apart/simplify`), `solve`/`solveset` with verification by substitution (11b §4, the trig system), `dsolve` one cell, `Matrix.jacobian` one cell (11b §6), `lambdify(cse=True)` one cell (11c §1). Header `# 04x · Doplněk: další třídy a SymPy` + "Nepovinné; úloha 7 používá §1; projektová témata mohou použít §3."

## v1 → v2 mapping and deletions
04a → §1; 04b §1–5 → §2; §6–7 → §3; §8–11 → §4 (+ `04x`); §12 → 💬 demo; 11a §1–2, §5 + 11b §1 → §5; 11a §3–4, §6, 11b §2–7, 11c §1 → `04x` (trimmed); 11c §6 → B08 demo. Lab: 1.1–1.9 → 1; 1.10 → ✏️ 1; 1.11 → 2; 2.1 → ✏️ 1; 2.2 → 6; 3.1 → 7; 3.2 → dropped; 4.1 → 3; 4.2 → 4; 5.1 → ✏️ 3; 5.2 → 8; 6.1 → 5; 7 → 10; lab 11 2.2 → 9 (earlier, lighter). Delete `04a`, `04b`, `04_cviceni` (+ master); the Week_11 notebooks are deleted by WP7 after `04x`/`08`/`09x` took what they need (coordinate: WP2 copies the SymPy cells it reuses before WP7 deletes).

## Copilot credit estimate
Teacher: 2 Ask turns ≈ 2–4. Students: task 5 ≈ 2–3, explanations ≈ 1–2 → ≈ 5.

## Stav po implementaci (review v2, listopad 2026)

- Time plan as implemented: §1 25, §2 19, §3 21 + 💬 6, §4 3, §5 17 (≈ 92 min). Recommended break **after §2 (≈ min 50)** instead of min 55 (teacher decision).
- Task 2 is `make_taylor_exp`; task 5 (🧑‍🏫) critiques two assistant designs; `lambdify(..., "math")` in §5.
