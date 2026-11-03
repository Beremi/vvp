# Week 04 — Prostory jmen, closures a OOP pro vědce (+ DU2 released)

**Work package:** WP2. **AI mode:** 🧑‍🏫 (predict items 🚫; one 🤝-flavoured *critique* task where the student asks for designs but writes the code).
**Prerequisites:** W2–W3. **Lecture:** 04a (35 min), 04b (55 min). **Lab:** `04_cviceni.ipynb`. **Homework:** DU2 released (due Sunday of W6); DU1 in progress.

## Learning goals
- Predict name resolution (LEGB), `UnboundLocalError`, `global`/`nonlocal`, mutate-vs-rebind of globals, closures and late binding, the mutable-default trap and its `None` fix, comprehension scope.
- Write classes for numerical objects: `__init__`, instance vs class attributes, `__repr__`/`__str__`, properties, `classmethod` constructors, arithmetic dunders with `NotImplemented`/reflected ops, `__matmul__`, `__abs__`, `__eq__` (+ `__hash__` rule), container dunders (`__len__`, `__getitem__`, `__iter__`), `__call__`, inheritance with `super().__init__`, custom exception classes, `@dataclass` (`field(default_factory)`, `frozen`, `order`), `functools.total_ordering`.
- Recognise over-engineering in AI-proposed designs (class hierarchies where a function suffices).

## Reuse / fix notes
- `04a`: keep LEGB, `globals()/locals()`, `UnboundLocalError`, mutate-vs-rebind (cells 12–15), `__defaults__` inspection, numbered-print shadowing demo. **Add** closures as factories, late binding, the `None` default fix (the old notebook omitted it and had a dead `hodnoty = []` line), comprehension scope, module namespace.
- `04b`: keep `Kruh` property (rename `Circle`), the `__add__`/`__radd__` dispatch trace (say explicitly that `__add__` returning `self` is only for the trace), dataclass. **Fix:** `f"{bod = }"` prints `repr` (only `f"{bod = :}"` calls `__format__`) — explain; `__format__` should raise on unknown spec; `KomplexniCislo` replaced by `Vector2D`/`Polynomial`; `super().__init__` shown in code; add classmethod/staticmethod, `__eq__`/`__hash__`, `__iter__`, `__matmul__`, custom exceptions, `field(default_factory=list)`, `frozen=True`. Drop the elektrikář dialogue or keep it as one humorous `__str__` example (teacher's call — recommend drop).
- `04_ukoly` 1.1–1.9 predict tasks → lab §1 (keep all nine; add the explicit remark that 1.9 is a compile-time `SyntaxError` so **nothing** prints); 1.10/2.2 prime cache → lab §2; 2.3 `__getitem__` with slices → lab §4 with `slice.indices` hint; 2.4 `Zlomek` → `Ratio` with property tests vs `fractions.Fraction`.
- DU2: fix spec/skeleton inconsistencies; PascalCase English class names; `Expr.diff` raises `NotImplementedError`; `Const`/`Var` call `super().__init__()`; add `evaluate(x)` + finite-difference verification; tests numeric, not string-matching.

---

## `04a_prostory_jmen_a_closures.ipynb` — „Prostory jmen, obor platnosti a uzávěry“ (~34 cells; 3 `raises-exception` cells)

1. **Čtyři prostory (LEGB)** — diagram; `globals()`, `locals()`, `builtins`; `NameError` (💥); shadowing a builtin (`list = [1]` then `list(range(3))` → `TypeError` 💥; `del list`).
2. **Lokální vs globální** — read global inside a function OK; assignment creates a local; `UnboundLocalError` for `x += 1` (💥); `global x` to rebind; **mutate vs rebind**: `lst.append(1)` inside a function changes the global list without `global` (keep cells 12–15); 🔮 ×3.
3. **Vnořené funkce a `nonlocal`** — enclosing scope; `nonlocal` counter; the numbered-print shadowing demo (keep).
4. **Uzávěry jako továrny** — `make_polynomial(coeffs)` returns `p(x)` (Horner) capturing `coeffs`; `make_counter()`; `make_damped_oscillator(gamma, omega)` returning `f(t)` (used again in W8); inspect `p.__closure__[0].cell_contents`; 🪤 **late binding**: `fs = [lambda: i for i in range(3)]` → all return 2; fix `lambda i=i: i` or a factory; 🔮 item.
5. **Výchozí argumenty se vyhodnocují jednou** — `def append_to(x, lst=[])` (💥-free but wrong: show the accumulation), `append_to.__defaults__`, the fix `lst=None` + `if lst is None: lst = []`; legitimate use: caching (but prefer `functools.cache` — show).
6. **Obor platnosti comprehension a tříd** — comprehension has its own scope (loop variable does not leak, 🔮); class body scope (one line; detail in 04b).
7. **Moduly jako prostory jmen** — `import math` binds a name; `math.__dict__` ~ `globals()` of the module; `from m import f` copies the binding (rebinding in the module later is not seen) — 1 cell; `__name__`.
8. Shrnutí / Ověř se.

## `04b_tridy.ipynb` — „Třídy pro vědecké objekty“ (~55 cells; runtime < 2 s)

1. **Proč třídy** — bundling data + behaviour; when a function or a tuple is enough (⚠️ over-engineering box: "AI rád navrhuje hierarchie; začni funkcí").
2. **Základ** — `class Circle:` with `__init__(self, r)`, attribute, method `area()`; `self`; instance dict `vars(c)`; `__repr__` (unambiguous, for developers) vs `__str__`; `f"{c!r}"`; 🔮 `f"{c = }"` → repr; `__format__` with a spec (`f"{c:.2f}"`), raising `ValueError` for unknown spec; `__format__` is called by `f"{c = :}"` only — say so.
3. **Atributy třídy vs instance** — `class Counter: count = 0`; the mutable class attribute pitfall (`items = []` shared by all instances — 🪤 AI past, classic), fix in `__init__`.
4. **Property** — `Circle.area` as a read-only property; `radius` setter with validation (`ValueError` for r < 0); the old `Kruh` example where setting `area` recomputes `r` (keep).
5. **`classmethod` a `staticmethod`** — `Vector2D.from_polar(r, phi)` alternative constructor; `@staticmethod` helper; `cls` vs `self`.
6. **Aritmetické dunder metody** — `Vector2D(x, y)`: `__add__`, `__sub__`, `__neg__`, `__mul__` (scalar), `__rmul__` (so `2 * v` works), `__truediv__`, `__matmul__` (dot product `v @ w`), `__abs__` (norm), `__eq__` using `math.isclose` **and** the consequence: defining `__eq__` sets `__hash__ = None` → unhashable (🔮 `{v}` → `TypeError` 💥); if you need hashing, make it immutable and hash a tuple; `NotImplemented` for foreign types with the A/B dispatch trace (keep, 1 cell) — `Vector2D.__add__` returns `NotImplemented` for non-vectors so Python can try `__radd__`.
7. **Kontejnerové dunder metody** — `Polynomial(coeffs)`: `__len__` (degree + 1), `__getitem__` (coefficient; slice support via `slice.indices`), `__iter__`, `__call__` (Horner), `__add__`, `__mul__` (convolution of coefficients, double loop), `derivative()` returning a `Polynomial`, `__repr__` like `Polynomial([1, 0, -2])`, `__str__` like `1 - 2x²`. 🧮 check: `p.derivative()(x)` vs `d_central(p, x, 1e-5)` (W3). This is the warm-up for DU2.
8. **Dědičnost** — `Shape` base with `area()` raising `NotImplementedError`; `Circle(Shape)`, `Rectangle(Shape)` with `super().__init__(name)` **in code**; `isinstance`; method override; "prefer composition" one sentence.
9. **Vlastní výjimky** — `class ConvergenceError(RuntimeError): def __init__(self, iterations, residual): …` with attributes; raising and catching; hierarchy of own errors (`class NumericsError(Exception)`).
10. **`@dataclass`** — `@dataclass class Measurement: t: float; value: float; unit: str = "m"`; auto `__init__/__repr__/__eq__`; `field(default_factory=list)` (fixes the mutable-default issue), `frozen=True` (hashable), `order=True`, `slots=True` one line; `match` with class patterns (`case Measurement(t=t, value=v)`), `asdict`. Annotations here are "documentation"; W10 goes deeper.
11. **`functools.total_ordering`** — define `__eq__` + `__lt__`, get the rest (for `Ratio` in the lab).
12. **Ukázka s AI (teacher demo, 🧑‍🏫→critique):** prompt `Navrhni třídu pro intervalovou aritmetiku (sčítání, násobení, obsahuje bod).` Captured outputs: one minimal (≈25 lines) and one over-engineered (ABC, validators, `__slots__`, logging). Students list smells (unneeded abstraction, unclear invariants, no tests). Verification: the interval `[a,b]*[c,d]` must contain all pairwise products — a property check cell. Both outcomes teach (conventions §7.9).
13. Shrnutí / Ověř se.

---

## `04_cviceni.ipynb` — „Cvičení 4: prostory jmen a třídy“

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1–1.9 ⭐ Odhadni výstup | The nine scope snippets from the old 04_ukoly (global rebind; local shadow; nonlocal; global inside nested; parameter rebinding; enclosing read; `x += 1`; the `global`+`nonlocal` SyntaxError — remark that nothing prints). Each: predict in a dict (`"vypíše: 10 20"` / `"UnboundLocalError"`), then run. | easy–medium | 🚫 | prediction-dict check per item |
| 1.10 ⭐ Pozdní vazba | Predict `[f() for f in [lambda: i for i in range(3)]]`; fix two ways. | easy | 🚫 | assert `[0, 1, 2]` |
| 1.11 ⭐ Továrna | `make_polynomial(coeffs)`; check against `Polynomial` from the lecture. | easy | 🚫 | isclose at 5 points |
| 2.1 ⭐ 🪤 Výchozí argument | Fix the provided `append_to(x, lst=[])`. | trivial | 🚫 | assert two calls give independent lists |
| 2.2 ⭐ Cache prvočísel třikrát | `primes_cached(n)` with (a) default-arg cache returning a **copy**, (b) a closure factory `make_prime_finder()`, (c) `functools.cache` on `nth_prime(k)`; all agree. | medium | 🚫 | asserts vs known primes; identity check that the returned list is a copy |
| 3.1 ⭐ `Ratio` | Class `Ratio(num, den)`: gcd normalisation, sign in numerator, `ValueError` for den 0, `+ - * /`, `__neg__`, `__eq__`, `__lt__` + `total_ordering`, `__repr__`, `__float__`, `__hash__` (immutable → hash tuple), `__radd__` with ints. | medium | 🚫 | property test: 200 random pairs with `random.Random(42)` vs `fractions.Fraction` for all operators; hashability check |
| 3.2 ➕ `from_float` | `Ratio.from_float(0.75)` classmethod using `float.as_integer_ratio`. | easy | 🚫 | assert |
| 4.1 ⭐ Líná posloupnost | `Squares(n)` with `__len__`, `__getitem__` supporting int and slice (`slice.indices`), negative indices, `__iter__`. | medium | 🚫 | asserts incl. `Squares(10)[2:8:2] == [4, 16, 36]`, `list(Squares(4))` |
| 4.2 ⭐ `Vector2D` rozšíření | Add `cross(other)`, `rotate(phi)` (returns new), `__iter__` so `x, y = v` works; keep immutability. | easy | 🚫 | asserts incl. `abs(v.rotate(pi/2) @ v) < 1e-12` |
| 5.1 ⭐ `Polynomial.__mul__` a derivace | Implement multiplication and `derivative()`; verify `(p*q)' = p'q + pq'` at random points and `derivative` vs central difference. | medium | 🚫 | isclose checks (rtol 1e-6 for FD) |
| 5.2 ➕ Vlastní výjimka | `newton(f, df, x0, tol, max_iter)` raising `ConvergenceError(iterations, residual)`; catch and print attributes. | easy | 🚫 | `try/except` assert on attributes |
| 6.1 ⭐ Kritika návrhu | Ask the assistant for two class designs for a 1-D `Interval`; paste both into markdown; list ≥ 3 smells; then write **your own** ≤ 30-line version with `__add__`, `__mul__`, `__contains__`. | medium | 🧑‍🏫 (designs) + 🚫 (code) | property check: product interval contains all 4 endpoint products for 100 random intervals |
| 7 🏆 `@dataclass(frozen=True)` měření | `Measurement` records; sort by `t`; group by unit using a dict; `match` on class pattern. | easy | 🚫 | asserts |

Teacher notes: masters with solutions in `_solutions/Week_04/`. Known primes list and FD tolerances hard-coded. For 6.1 the master contains a reference `Interval`.

---

## DU2 — „Symbolická derivace stromem výrazů“ (`Week_04/DU2/`; 8 b + 2 b; 🧑‍🏫; due Sunday of W6; effort 6–8 h)

**Files:** `zadani.ipynb`, `du2.py` (skeleton with class stubs), `tests/test_du2.py`, `_solutions/Week_04/DU2/…`.

**Design (fixes the old inconsistencies; English PascalCase):**
```python
class Expr:                       # base: __init__ (no args), __repr__ = __str__, diff() raises NotImplementedError,
                                  # evaluate(x) raises NotImplementedError, __add__/__radd__/__sub__/__rsub__/__mul__/__rmul__/__neg__/__truediv__
                                  # numbers are wrapped into Const automatically; a - b = Add(a, Mul(Const(-1), b)); a / b = Mul(a, Inv(b))
class Const(Expr): value          # diff → Const(0); evaluate → value; str → repr(value)
class Var(Expr):                  # the variable x; diff → Const(1); evaluate → x; str → "x"
class Add(Expr): left, right      # str "(l + r)"; diff = Add(l', r')
class Mul(Expr): left, right      # str "(l * r)"; diff = product rule
class Pow(Expr): base, exponent:int   # str "(base)^n"; diff = n * base^(n-1) * base'  (chain rule); exponent may be negative; Pow(_,0) → derivative Const(0)
class Sin(Expr), Cos(Expr), Exp(Expr), Log(Expr), Inv(Expr): arg     # UnaryExpr base with `arg`; str "sin(arg)" …; Inv = 1/arg, diff = -arg'/arg² = Mul(Const(-1), Mul(arg', Pow(arg, -2)))
```
Rules: `Expr.diff()` and `evaluate` on the base raise `NotImplementedError`; `Const` and `Var` call `super().__init__()`; `__str__` format is **free** (tests are numeric) but must be parenthesised unambiguously; `evaluate(x)` returns a float (use `math`); `Log.evaluate` raises `ValueError` for non-positive argument.

**Tasks:** (1) implement the classes; (2) `x = Var()`; the three test expressions `Sin(x + Cos(x*x)) + 1`, `Pow(x, 2) + 2*x + 1 + 2*Pow(x, 2)`, `Pow(x, 2) + 2*x + Exp(x)`; print `f` and `f.diff()`; (3) **verification section**: for each expression compare `f.diff().evaluate(t)` with the central difference of `f.evaluate` at t ∈ {−1, −0.3, 0.2, 0.9, 1.7}, h = 1e-5, rtol 1e-6; print a table; (4) `Div` via `Inv`: `(x+1)/(x*x+1)`; (5) written: explain where the chain rule appears in `Inv.diff` and why `Pow` needs `base.diff()`; (6) ➕ bonus (2 b): `simplify()` (rules: `+0`, `*0`, `*1`, `^0`, `^1`, constant folding, `Mul(c1, Mul(c2, e))`), tests: value preserved at random points and `len(str(simplified)) < len(str(original))` for the three examples; `__truediv__` already required. W11 lab compares with `sympy.diff`.

**Visible tests (~10):** `Const(3).diff().evaluate(1.0) == 0`; `Var().diff()` is 1; `(x*x).diff().evaluate(2.0) ≈ 4`; chain rule `Sin(x*x)` at 0.5; `Exp(2*x)`; `Pow(x, -1)` vs `Inv(x)` derivatives agree; `Log` domain error; central-difference check on the three expressions (rtol 1e-6, h 1e-5); `2 * x` and `x * 2` both work; `str(f)` contains `"x"`; base-class `Expr().diff()` raises `NotImplementedError`.

**Hidden tests:** more nested expressions (`Exp(Sin(x)) * Log(x+2)`), second derivative `f.diff().diff()` vs second central difference (rtol 1e-4), `evaluate` matches `math` formula on 50 random points (seeded), `Pow` with exponent 0 and negative, `__neg__`, subtraction, division; simplify tests for bonus; reflected ops with floats.

**Rubric:** tests 4 b; verification section + table + written explanations 3 b; design quality (no duplicated code, `super().__init__`, docstrings) 1 b. **Oral:** "add `Tan` now" (live), "why does `Inv.diff` need `arg.diff()`", "what does `evaluate` give for `Log(Const(-1))`".

**Data:** none.
