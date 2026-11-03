# Week 03 — Iterace, výjimky, ověřování, moduly (+ DU1 released)

**Work package:** WP2. **AI mode:** 🧑‍🏫 (predict items 🚫).
**Prerequisites:** W2 (objects, floats, functions, `while`, tracebacks). **Lecture:** 03a (30 min), 03b (35 min), 03c (25 min). **Lab:** `03_cviceni.ipynb`. **Homework:** DU1 released (due Sunday of W5).

## Learning goals
- Use the iterator protocol, generator functions/expressions (incl. infinite generators + `itertools.islice`), comprehensions (list/set/dict, nested), `enumerate`, `zip(strict=True)`, `sorted(key=)`, `map/filter`, `itertools`/`functools` basics, `match` destructuring.
- Handle errors: `try/except/else/finally`, exception hierarchy, `raise`, `raise … from`, a one-line custom exception class, `warnings`; never return error strings from numeric functions.
- Verify code: `assert` (and its `-O` caveat), oracles (reference implementation, identities, **finite differences** with the error-vs-h table), `math.isclose` tolerances; **run** a given pytest file and read its output (authoring tests comes in W10).
- Format output (f-strings with scientific specs), work with files via `pathlib` + `encoding="utf-8"`, `csv`/`json`; write and import own modules; `__name__ == "__main__"`; `%timeit`/`%%time`.

## Reuse / fix notes
- From `03a`: keep `enumerate(zip(...))`, infinite-loop safety (moved to W2 — do not repeat), the dataclass `match` example is **dropped** (dataclasses are W4); show `match` on tuples/dicts instead. **Fix:** no `name = lambda` (E731); show `sorted(key=lambda)`, `map`, `filter`; drop the recursive lambda and its exercise.
- From `03b`: keep the generator laziness demo (print inside), comprehensions trio; **fix** `deleni_bezpecne` returning strings → return `math.nan` or raise; add the hierarchy, `raise from`, `assert`, `warnings`, a custom exception class; add infinite generators (Fibonacci, Newton iterates); add nested comprehensions and `sum(x**2 for …)`.
- From `03c`: keep the f-string table (alignment) and `with`; `%%writefile`+`%run`→ import; `%time/%timeit`. **Fix:** `encoding="utf-8"` everywhere; `pathlib`; `csv`/`json` modules; drop `%magic`/`%lsmagic`/`!!ls`/`%ll`/`%less`/`%cd`/`%rm`; files go to `tmp/`; drop `.format()` to one line; `%%timeit` times one call per cell; the `najdi_prvocisla` solution cell is dropped (primes are a lab task).
- From `03_ukoly`: keep Fibonacci generator, `all(n % d …)` primality idiom, primes ≤ 100 comprehension with the `all([])`/`range(1, …)` trap made explicit, the `%timeit` loop-vs-recursion comparison, the f-string table; drop the trivia (title-case, count "o").
- DU1: keep the three π methods; **fix** the triangle statement (legs ½ and √3/2, hypotenuse 1) and the `Decimal` comment (`prec` = significant digits); grade the analysis, not the transcription.

---

## `03a_iterace_a_comprehension.ipynb` — „Iterace, generátory a comprehension“ (~36 cells, runtime < 3 s)

1. **Iterovatelné objekty a iterátory** — `iter()`/`next()`/`StopIteration` on a list (💥 cell for the exhausted iterator); `for` desugared; an iterator returns itself from `iter()` (explain the old unexplained `__iter__()` print).
2. **Generátorové funkce** — `yield`; the laziness demo with prints; state is kept between `next` calls; 🔮 `g = squares(3); list(g); list(g)` (second is empty); `yield from` one line.
3. **Nekonečné generátory** — `fibonacci()`; `newton_sqrt_iter(a)` yielding iterates `x = (a/x + x)/2` forever; consume with `itertools.islice(gen, 8)`; `itertools.takewhile(lambda x: abs(x*x - a) > 1e-12, …)`; 🧮 box: iterates converge quadratically (digits double) — print the table with `f"{x:.17g}"`. (DU1 reuses this.)
4. **Generátorové výrazy a comprehension** — `sum(x**2 for x in range(10))`; list/set/dict comprehension in parallel cells (keep), conditions, nested: 3×3 identity matrix as lists, flatten `[x for row in m for x in row]`; transposition `[list(col) for col in zip(*m)]`. ⚠️ readability: two levels max.
5. **Pomocníci** — `enumerate(start=1)`, `zip` (shortest wins; `strict=True` raises on mismatch — 🔮 item), `reversed`, `sorted(key=…)`/`.sort(key=…, reverse=True)` with `lambda` and `operator.itemgetter`, `min/max(key=)`, `map`/`filter` once (prefer comprehension), `any`/`all` (🔮 `all([])`), `itertools.product/pairwise/accumulate/count`, `functools.cache` on a recursive Fibonacci (timing before/after), `functools.partial` one line, `reduce` mention.
6. **`match` s rozkladem** — `match point: case (0, 0): … case (x, 0): … case (x, y): …`; dict pattern `case {"type": "circle", "r": r}`; guards; literal patterns. (2 cells.)
7. Shrnutí / Ověř se.

## `03b_vyjimky_a_overovani.ipynb` — „Výjimky, aserce a první ověřování“ (~38 cells; 3 `raises-exception` cells)

1. **Syntaktická vs běhová chyba** (💥 `SyntaxError` cell; note that nothing in the cell runs).
2. **`try/except/else/finally`** — numeric example `safe_divide(a, b)` returning `math.nan` on zero (explain why not a string: callers of numeric code expect numbers; `nan` propagates visibly), multiple `except` clauses (specific first), `except (TypeError, ValueError) as e:`, `else` for the no-error path, `finally` for cleanup (file handle).
3. **Hierarchie** — `BaseException` → `Exception` → `ArithmeticError` → `ZeroDivisionError`, `LookupError` → `IndexError/KeyError`, `ValueError`, `TypeError`; `except Exception` vs bare `except:` (catches `KeyboardInterrupt`); 🪤 AI past: an assistant's loop `for x in data: try: results.append(f(x)) except: pass` that silently drops failures and shortens the result → the downstream mean is wrong; fix: catch the specific exception, log/count, or let it propagate.
4. **`raise`, `raise … from`, vlastní výjimka** — `raise ValueError(f"n musí být ≥ 0, dostal jsem {n}")`; wrapping: `except KeyError as e: raise ValueError("chybí parametr") from e`; one-line custom class `class ConvergenceError(RuntimeError): pass` (syntax of `class` explained in W4; here "a named error type"); use it in `newton_sqrt(a, tol, max_iter)` when `max_iter` is hit.
5. **`warnings`** — `warnings.warn("…", RuntimeWarning)`; numerics produce warnings not errors (`math.sqrt(-1)` raises but NumPy will warn — W5); `warnings.simplefilter("error")` to turn them into exceptions in tests (preview).
6. **`assert`** — semantics, message, `AssertionError`; ⚠️ removed with `python -O` → use for self-checks and tests, not for input validation (`raise ValueError` instead). This is how the course's self-check cells and DU tests work.
7. **Jak vím, že je to správně? (orákula)** — list: (a) reference implementation/library (`math.sqrt`), (b) mathematical identity (`sqrt(x)**2 == x` within tolerance; `exp(log(x)) == x`), (c) known special values (`sin(π/6) = 0.5`), (d) **finite differences**: `d_central(f, x, h) = (f(x+h) - f(x-h)) / (2h)`; error table vs `h = 10**-k` for `f = sin` at `x = 1`: error decreases as h² until ~1e-5, then rounding error (∝ ε/h) takes over — 🧮 the two error sources and the optimum `h ≈ ε^(1/3)`; print table with f-strings; (e) convergence behaviour (W7+). Code: `assert math.isclose(d_central(math.sin, 1.0, 1e-5), math.cos(1.0), rel_tol=1e-9)`.
8. **pytest jako uživatel** — `Week_03/priklad_testu/{demo.py, test_demo.py}` (3 tests: a passing value test with `math.isclose`, a `pytest.raises(ValueError)` test, a deliberately failing test wrapped in `@pytest.mark.xfail(strict=False)`? — no: ship 2 passing tests + show a failing run as a *captured* output in markdown); run `!{sys.executable} -m pytest -q priklad_testu` and explain the dots, `F`, the assertion diff; `-x`, `-k`, `-v`; "DU1 ships with `tests/test_du1.py`; run it from the DU folder".
9. Shrnutí / Ověř se.

## `03c_retezce_soubory_moduly.ipynb` — „Řetězce, soubory a vlastní moduly“ (~34 cells; writes only into `tmp/`)

1. First cell: `from pathlib import Path; import sys; TMP = Path("tmp"); TMP.mkdir(exist_ok=True)`.
2. **f-stringy pro vědce** — `f"{x:.3f}"`, `:.3e`, `:g`, `:10.4f`, `:>8`, `:<8`, `:^8`, `:,`/`:_`, `{x=}`, `{pi:.{digits}f}`; the aligned table (keep: n, n², √n with widths); `str.format` one line; `%` formatting mention "seen in old code".
3. **Řetězce** — immutable, methods (`split`, `strip`, `join`, `replace`, `startswith`, `lower`), `in`, multi-line strings, raw strings `r"\alpha"` (needed for Matplotlib math — W7), `str` vs `bytes` + `encoding` (one cell: `"ř".encode("utf-8")`).
4. **Soubory** — `Path` operations (`/`, `.exists()`, `.suffix`, `.read_text(encoding="utf-8")`, `.write_text`), `with open(path, encoding="utf-8") as f:` always with encoding (⚠️ Windows default was cp1250 before 3.15), reading lines, writing numbers (`f"{x:.17g}"` round-trips a float), `csv` module (`writer`, `reader`, `DictReader`; `newline=""` explained), `json` (`dump`/`load`, dict ↔ file), a 🪤 AI past: reading `"1,5"` (Czech decimal comma) with `float()` → `ValueError`; fix `.replace(",", ".")` or `decimal=","` later in pandas.
5. **Moduly** — `%%writefile tmp/geometry.py` (two functions + a `if __name__ == "__main__":` demo block), `sys.path.insert(0, "tmp")` (explain; in DU the test does this), `import geometry`, `from geometry import circle_area`, `import geometry as geo`, `dir(geometry)`, ⚠️ `from x import *` discouraged, re-import needs `importlib.reload` or kernel restart; packages = folders with `__init__.py` (one line; W10); the DU layout: `du1.py` + `zadani.ipynb` + `tests/`.
6. **IPython nástroje** — `%timeit` (one statement per cell; `-o` to capture), `%%time`, `%run tmp/geometry.py`, `?`/`??`, `!ls tmp` (Linux/Codespaces assumption), `%who`. Timing demo: loop vs recursion for `factorial(200)` (keep). 🧮/⚠️ box: measure, don't guess; details in W12.
7. Shrnutí / Ověř se.

---

## `03_cviceni.ipynb` — „Cvičení 3: iterace, výjimky, ověřování, soubory“

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Odhadni výstup (6) | `list(g)` twice; `all([])`; `zip` shortest; `sorted("bca")`; `{x % 3 for x in range(10)}`; `next(iter([]))`. | easy | 🚫 | prediction dict check |
| 1.2 ⭐ Fibonacci generátor | `fibonacci()` infinite; `first_n(gen, n)` via `islice`. | easy | 🚫 | assert first 10 == known list |
| 1.3 ⭐ Newtonovy iterace | `newton_sqrt_iter(a)` generator; `converged(gen, tol)` returns first iterate with `abs(x*x - a) < tol` and the iteration count. | easy | 🚫 | assert count for a=2, tol=1e-12 equals the reference (6 with x0=a) and value isclose `math.sqrt(2)` |
| 1.4 ⭐ Prvočísla comprehension | `primes_upto(n)` using `all(n % d for d in range(2, isqrt(n)+1))`; the trap: `range(1, …)` + `all([])` makes 1 prime — write a test that catches it. | easy | 🚫 | assert vs known list ≤ 100 and `1 not in primes_upto(10)` |
| 1.5 ➕ Transpozice a flatten | nested comprehensions on a 3×4 list matrix. | easy | 🚫 | assert vs `zip(*m)` result |
| 2.1 ⭐ `parse_number` | `parse_number(s: str) -> float` accepting `"1,5"` and `"1.5"`, raising `ValueError` with a Czech message otherwise; `ValueError` chained `from` the original. | easy | 🚫 | asserts incl. `try/except ValueError` and `e.__cause__ is not None` |
| 2.2 ⭐ Bezpečný logaritmus | `safe_log(x)`: `nan` for `x <= 0` **and** a `RuntimeWarning`; test with `warnings.catch_warnings(record=True)`. | easy | 🚫 | assert `isnan` and a warning recorded |
| 2.3 ⭐ 🪤 Polykání výjimek | Given assistant code with `except: pass` in a data-cleaning loop and a data list with two bad entries; show the mean is wrong; fix by counting/raising; explain in markdown. | easy | 🧑‍🏫 (explain only) | assert fixed function raises `ValueError` on bad data |
| 3.1 ⭐ Centrální diference | `d_central(f, x, h)`; error table `h = 10**-k, k = 1..12` for `f = exp` at `x = 0.5`; **predict first** the best k; find it programmatically; explain the two regimes in markdown. | medium | 🚫 | assert min-error h between 1e-6 and 1e-4; assert error at h=1e-5 < 1e-9 |
| 3.2 ⭐ Druhá derivace | `d2_central(f, x, h) = (f(x+h) - 2f(x) + f(x-h))/h²`; find the best h (≈ ε^(1/4) ≈ 1e-4); compare. | medium | 🚫 | assert best h in [1e-5, 1e-3] |
| 3.3 ➕ Identity jako testy | Write 3 asserts verifying `heron_sqrt` from W2 lab via identities (`x²≈a`, `sqrt(a·b) ≈ sqrt(a)·sqrt(b)`, monotonicity). | easy | 🚫 | run them |
| 4.1 ⭐ Spusť testy | Run `pytest -q` on `priklad_testu`; then break `demo.py` on purpose (change a constant), rerun, paste the failure summary into markdown, revert. | trivial | 🚫 | none |
| 5.1 ⭐ Tabulka do CSV | Write n, n², √n (n=1..20) to `tmp/tabulka.csv` with `csv.writer` (`:.10g`), read back with `csv.reader`, convert, compare. | easy | 🚫 | assert round-trip isclose |
| 5.2 ➕ JSON výsledky | Save a dict of results (`{"metoda": "newton", "iterace": 6, "x": …}`) to JSON and load. | trivial | 🚫 | assert equality |
| 6.1 ⭐ Vlastní modul | `%%writefile tmp/numerics.py` with `d_central`, `newton_sqrt(a, tol=1e-12, max_iter=50)` raising `ConvergenceError`; import; run provided `tests_03/test_numerics.py` (pytest). | easy | 🚫 | pytest prints `4 passed` |
| 6.2 ⭐ Tutor: vysvětli comprehension | Ask the tutor to explain `{k: [x for x in v if x % 2] for k, v in d.items()}`; rewrite it as loops yourself; assert equal. | easy | 🧑‍🏫 | assert equal on a sample dict |
| 7 🏆 Řada pro e | Sum `1/k!` until the term is below `eps`; count terms for eps = 1e-6, 1e-12, 1e-16; explain why the error stalls near 2e-16 even for smaller eps. | medium | 🚫 | assert isclose `math.e` |

Teacher notes: masters in `_solutions/Week_03/`; `tests_03/test_numerics.py` public (4 tests: value, identity, `ConvergenceError` for `max_iter=1`, `ValueError` for negative a). Reference count for 1.3: implementer computes and hard-codes.

---

## DU1 — „Tři cesty k π“ (`Week_03/DU1/`; 8 b + 2 b bonus; 🧑‍🏫; due Sunday of W5; effort 5–7 h)

**Files:** `zadani.ipynb` (story + tasks + analysis cells + "Použití AI" cell), `du1.py` (skeleton), `tests/test_du1.py` (visible), `_solutions/Week_03/DU1/{du1.py, tests/test_du1_hidden.py, zadani.ipynb master}`.

**Story (Czech, keep the historical narrative from the old DU1, corrected):** Heron/Babylonian square root (also Newton's method for x²−a — say so), Archimedes' polygons (6·2ⁿ-gon recurrence `b_{2n} = sqrt((b_n/2)² + (1 − v_n)²)`, `v_{2n} = sqrt(1 − (b_{2n}/2)²)` with `a_n = 1`), Newton's 1666 series `π ≈ 12·(−√3/8 + 1/2 − Σ_{i=1}^{n} a_i/(2i+1))`, `a_1 = 1/16`, `a_i = a_{i−1}·(2i−3)/(2i)·1/4`. **Fix:** the triangle under the arc has legs ½ and √3/2 (hypotenuse 1), area √3/8.

**Module `du1.py` signatures (NumPy-style docstrings in Czech):**
```python
def heron_sqrt(a: float, n_iter: int) -> float          # x0 = a (a > 0; raise ValueError otherwise); n_iter ≥ 0
def heron_sqrt_history(a: float, n_iter: int) -> list[float]   # all iterates x0..x_n
def pi_polygon(n: int, sqrt=heron_sqrt_default) -> float       # area of the 6·2^n-gon; uses the given sqrt with 60 iterations by default
def pi_polygon_history(n_max: int) -> list[float]
def pi_newton(n_terms: int) -> float                             # √3 via heron_sqrt(3, 60)
def pi_newton_history(n_max: int) -> list[float]
def first_n_below(values: list[float], target: float, tol: float) -> int   # index of first value with |v − target| < tol, or -1
```
(Implementers may simplify: `sqrt` parameter optional; the default must be the student's Heron with ≥ 50 iterations. `math.sqrt` must **not** be used inside the π functions.)

**Tasks in the notebook:**
1. Implement `heron_sqrt`; table of error `|x_k − √2|` for k = 0..8 → observe digits doubling; question Q1: "why is `n_iter = 100` wasteful? From which k does the error stop decreasing and why?" (answer: ~k=6; float grid ~2e-16).
2. Implement `pi_polygon`; table of `|π − estimate|` for n = 0..12; Q2: "the error drops ≈ 4× per doubling — explain (area error of an inscribed N-gon ∝ 1/N²)"; Q3: smallest n with error < 1e-6 (= 10).
3. Implement `pi_newton`; table for n = 1..10; Q4: terms needed for < 1e-6 (= 6); Q5: ratio of consecutive terms tends to ¼·… — estimate the geometric rate.
4. Cost comparison (text): square roots per method; Newton's series needs one √3 only.
5. 🧮 **Limit experiment:** run `pi_polygon_history(30)`; the error stops improving around n ≈ 13–15 and then gets worse; Q6: find the cancellation (`1 − v_n` with `v_n → 1`). ➕ Bonus A (1 b): rewrite the recurrence to avoid cancellation (`b_{2n}² = b_n²/(2 + sqrt(4 − b_n²))`) and show it reaches ~1e-15. Bonus B (1 b): a `Decimal` version with `getcontext().prec = 60` (**significant digits**) reaching 50 correct digits; compare with the given 1000-digit literal (keep the literal in `data/pi_1000.txt`, read it from file).
6. "Použití AI" cell.

**Visible tests (`tests/test_du1.py`, ~8 tests):** `heron_sqrt(2, 20)` within 1e-14 of `math.sqrt(2)`; `heron_sqrt(0.0, 5) == 0`? (define: a=0 allowed → 0) ; `ValueError` for `a < 0`; history length `n_iter + 1`; `pi_polygon(10)` error < 1e-6; estimates for n=0..8 strictly increasing and all `< math.pi` (inscribed → lower bound); `pi_newton(6)` error < 1e-6; `pi_newton` estimates all `> math.pi` for n=1..10 (the truncated series over-estimates — implementer: **verify** sign numerically before asserting; if not uniformly true, assert monotone decrease of error instead); `first_n_below` on a synthetic list. Tests insert the DU folder into `sys.path` and `import du1`.

**Hidden tests ideas:** reference values for `pi_polygon(n)` n=0..12 (rtol 1e-12), `pi_newton(n)` n=1..10; `heron_sqrt` for a = 1e-8 and 1e8 (convergence from x0 = a; 100 iterations fine); monkeypatch `math.sqrt` to raise inside the π functions (ensures own sqrt); `heron_sqrt(a, 0) == a`; timing `pi_newton(50)` < 10 ms.

**Rubric (8 b):** functions pass visible+hidden tests 3 b; tables and Q1–Q6 answers correct and reasoned 4 b (Q2 and Q6 are the key ones); code quality (names, docstrings, no `math.sqrt`) 1 b. Bonus 2 b. **Oral questions:** "why does doubling the polygon cut the error by 4?", "where exactly do we lose digits in part 2?", "what happens if x0 = 0 in Heron?".

**Data:** `Week_03/DU1/data/pi_1000.txt` (the 1000-digit literal from the old DU1, verified correct to 999 decimals).
