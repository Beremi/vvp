# Block 03 – Iterace, výjimky, ověřování, moduly (+ DU1)

**WP:** WP2. **Files:** `Week_03/03_iterace_vyjimky_overovani.ipynb` (main; master), `Week_03/03_ukoly.ipynb` (tasks; master), `Week_03/03x_doplnek_soubory.ipynb` (supplement), keep `Week_03/priklad_testu/{demo.py, test_demo.py}`, `Week_03/tests_03/test_numerics.py`, `Week_03/DU1/` (adapted). **Homework:** DU1 released (due Sunday W5). **Credits:** ≈ 3.

## Learning goals
- Use iterators, generator functions (incl. infinite + `itertools.islice`), comprehensions, `enumerate`, `zip(strict=True)`, `sorted(key=)`, `any/all`, `functools.cache`.
- Handle errors: `try/except/else/finally`, hierarchy, `raise … from`, a one-line custom exception, `warnings`; never return error strings from numeric functions.
- Verify code with `assert` and independent oracles: reference implementation, identity, special values, **finite differences** with the two error regimes and the optimum `h`.
- Run a given pytest file and read its output; write and import an own module (`%%writefile`, `__name__`); time with `%timeit`.

## Time plan
| min | segment |
|---|---|
| 0–5 | Úvod (DU1 today; repo must work). |
| 5–30 | §1 Iterátory, generátory, comprehension (+ ✏️ 1). |
| 30–50 | §2 Výjimky (+ 💬 demo 1, ✏️ 2). |
| 55–65 | Přestávka (shifted: 50–60 if ahead). |
| 60–90 | §3 Jak vím, že je to správně: aserce a orákula (+ ✏️ 3 central difference). |
| 90–108 | §4 Moduly a pytest jako uživatel (+ ✏️ 4). Shrnutí. |
| 108–165 | Samostatné úlohy. |
| 165–180 | Závěr: DU1 walkthrough on the projector (folder, `du1.py`, tests, how to copy and push). |

## Main notebook `03_iterace_vyjimky_overovani.ipynb` (≈ 95 min; runtime < 3 s; ≈ 55 cells)

First cell: `import math, sys, itertools, functools, warnings; from pathlib import Path; TMP = Path("tmp"); TMP.mkdir(exist_ok=True)`.

### 1. Iterátory, generátory a comprehension (≈ 20 min) — reuse 03a condensed
1. `iter`/`next`/`StopIteration` (⚠️ **Záměrná chyba.** exhausted iterator), `for` desugared (1 cell each).
2. Generator functions: laziness demo with prints; 🔮 `g = squares(3); list(g); list(g)`.
3. Infinite generators: `fibonacci()`, `newton_sqrt_iter(a)` yielding Heron iterates; `islice`, `takewhile`; table `f"{x:.17g}"`. 🧮 **Numerika.** digits roughly double per step (do **not** give the formula – DU1 Q1 derives it; audit P2-17).
4. Comprehensions: list/set/dict in parallel; conditions; nested (flatten, transpose via `zip(*m)`); ⚠️ two levels max.
5. Helpers in one cell each: `enumerate(start=1)`, `zip(strict=True)` (🔮 mismatch), `sorted(key=)`/`itemgetter`, `any/all` (🔮 `all([])`), `functools.cache` on recursive Fibonacci with `%timeit` before/after. `match` destructuring: one cell (tuple + dict pattern).
- **✏️ Společně: prvočísla comprehension (6 min)** – `primes_upto(n)` with `all(n % d for d in range(2, isqrt(n) + 1))`; the trap `range(1, …)` + `all([])` making 1 prime is shown; check vs known list ≤ 100 and `1 not in primes_upto(10)`.

### 2. Výjimky (≈ 15 min) — reuse 03b §1–§5 condensed
1. Syntax vs runtime error (⚠️ **Záměrná chyba.** `SyntaxError` cell; nothing in it runs).
2. `try/except/else/finally` on `safe_divide` returning `math.nan` (why not a string); multiple `except`; hierarchy figure (5 lines); bare `except:` catches `KeyboardInterrupt`.
3. `raise ValueError(f"…{n}")`, `raise … from e`, `class ConvergenceError(RuntimeError): pass` used in `newton_sqrt(a, tol, max_iter)`.
4. `warnings.warn(…, RuntimeWarning)`; `simplefilter("error")` in tests (preview).
- **💬 Ukázka: najdi chybu** – Ask, Auto, selection = the 🪤 snippet below. Prompt: „Najdi chybu v tomto kódu a vysvětli, jaký má vliv na výsledek. Neopravuj ho.“ Snippet (03b §3 🪤): `for x in data: try: results.append(f(x)) except: pass` → silently drops failures → mean wrong. Expected: finds the bare `except`; check cell: run on data with two bad entries and compare the mean with the correct one. Fallback: captured. Lesson: "najdi chybu" beats "je to správně?". ≈ 1 credit.
- **✏️ Společně: `parse_number` (6 min)** – `parse_number(s) -> float` accepting `"1,5"` and `"1.5"`, `ValueError` with a Czech message chained `from` the original; check incl. `e.__cause__ is not None`.

### 3. Jak vím, že je to správně? Aserce a orákula (≈ 25 min) — reuse 03b §6–§7 (the numerics heart of the block)
1. `assert` semantics, message, `-O` caveat → self-checks and tests, not input validation (`raise ValueError`).
2. Oracles list with one code line each: (a) reference library (`math.sqrt`), (b) identity (`sqrt(x)**2 ≈ x`, `exp(log x) ≈ x`), (c) special values (`sin(π/6) = 0.5`), (d) finite differences, (e) convergence behaviour ("B07–B08").
3. Central difference `d_central(f, x, h)`; error table vs `h = 10**-k` for `sin` at 1: error ∝ h² until ~1e-5, then rounding ∝ ε/h. 🧮 **Numerika.** two error sources, optimum `h ≈ ε^(1/3)`; "this plot is in every block from B07".
4. 🪤 **AI past.** an assistant-written `is_sorted_close(a, b)` using `assert a == b` on floats inside a function (fails on 0.1+0.2) – fix with `isclose` and a proper `raise`. (New small trap; 1 cell.)
- **✏️ Společně: nejlepší h (8 min)** – stub: error of `d_central(math.exp, 0.5, h)` for `k = 1..12`; **predict first** the best k in a markdown cell; find it programmatically; check: min-error h in [1e-6, 1e-4] and error at 1e-5 < 1e-9. Teacher explains the two regimes on the printed table.

### 4. Moduly a pytest jako uživatel (≈ 15 min) — reuse 03c §4–§5 and 03b §8
1. `%%writefile tmp/geometry.py` (two functions + `if __name__ == "__main__":`), `sys.path.insert(0, "tmp")`, `import geometry`, `from … import`, reload needs kernel restart; packages = folders (one line, B10); the DU layout `du1.py` + `zadani.ipynb` + `tests/`.
2. pytest as a user: `!{sys.executable} -m pytest -q priklad_testu` (2 passing tests in `demo.py`), the dots, a failing run as captured text, `-x`, `-k`, `-v`. "DU1: `cd DU1 && uv run pytest -q`."
3. `%timeit`/`%%time` in one cell (loop vs recursion for `factorial(200)`); ⚠️ measure, don't guess (B11).
- **✏️ Společně: modul `numerics` (8 min)** – `%%writefile tmp/numerics.py` with `d_central` and `newton_sqrt(a, tol=1e-12, max_iter=50)` raising `ConvergenceError`; run `tests_03/test_numerics.py` → `4 passed` (cell parses output).

### Shrnutí
7 bullets. Last line: `Doplněk (nepovinné): 03x_doplnek_soubory.ipynb – f-string formáty, pathlib, csv, json, kódování.`

## Task notebook `03_ukoly.ipynb` (core ≈ 50 min)

| # | Mode | Task | Statement | Diff. | min | Self-check | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 🚫 | Odhadni výstup (6) | `list(g)` twice; `all([])`; `zip` shortest; `sorted("bca")`; `{x % 3 for x in range(10)}`; `next(iter([]))`. | easy | 6 | prediction dict | v1 1.1 |
| 2 | 🚫 | Newtonovy iterace | `newton_sqrt_iter(a)` generator + `converged(gen, tol)` returning first iterate with `abs(x*x − a) < tol` and the count. | easy | 8 | count for a=2, tol=1e-12 equals the master's hard-coded value; value ≈ `math.sqrt(2)` | v1 1.3 |
| 3 | 🚫 | Druhá derivace | `d2_central`; best h (≈ ε^(1/4) ≈ 1e-4); compare with the first derivative. | medium | 10 | best h in [1e-5, 1e-3] | v1 3.2 |
| 4 | 🧑‍🏫 | Polykání výjimek | Given assistant code with `except: pass` on a data-cleaning loop (different data than the demo); show the mean is wrong; fix by counting/raising; explain in markdown. May ask the tutor to explain the hierarchy. | easy | 7 | fixed function raises `ValueError` on bad data | v1 2.3 |
| 5 | 🚫 | Spusť testy, rozbij, oprav | `pytest -q priklad_testu`; break `demo.py` in your copy (change a constant), rerun, paste the failure summary, revert (`diff demo.py ../../kurz/Week_03/priklad_testu/demo.py` prints nothing). | trivial | 6 | none | v1 4.1 (post-audit text) |
| 6 | 🚫 | Bezpečný logaritmus | `safe_log(x)`: `nan` + `RuntimeWarning` for `x ≤ 0`; test with `warnings.catch_warnings(record=True)`. | easy | 6 | isnan + warning recorded | v1 2.2 |
| 7 | 🧑‍🏫 | Tutor: comprehension | Ask the tutor to explain `{k: [x for x in v if x % 2] for k, v in d.items()}`; rewrite as loops yourself; assert equal. | easy | 7 | assert on a sample dict; `Použití AI:` | v1 6.2; ≈ 1 credit |
| **Navíc** | | | | | | | |
| 8 | 🚫 | Fibonacci generátor | `fibonacci()` + `first_n` via `islice`. | easy | home | known list | v1 1.2 |
| 9 | 🚫 | Identity jako testy | 3 asserts for `heron_sqrt` from B02 (x² ≈ a; sqrt(ab) ≈ sqrt a·sqrt b; monotonicity). | easy | home | run | v1 3.3 |
| 10 | 🚫 | Tabulka do CSV | n, n², √n to `tmp/tabulka.csv` with `csv.writer`, read back, compare (`03x`). | easy | home | round-trip isclose | v1 5.1 |
| 11 | 🚫 | Transpozice a flatten | nested comprehensions on a 3×4 matrix. | easy | home | vs `zip(*m)` | v1 1.5 |
| **Výzva** | | | | | | | |
| 12 | 🚫 | Řada pro e | Sum `1/k!` until the term < eps; counts for 1e-6, 1e-12, 1e-16; why the error stalls near 2e-16. | medium | home | isclose `math.e` | v1 7 |

"Co dál": DU1 is released – copy `kurz/Week_03/DU1` to your repo today, run the tests (red), push; it uses the Heron iterates and the tables from this block.

## Homework: DU1 „Tři cesty k π“ (reuse v1 DU1 as implemented and verified)
Keep `Week_03/DU1/` and its master (`_solutions/Week_03/DU1/`, 55 master tests) unchanged except: header line `**🧑‍🏫 Režim: AI jako tutor (agent `tutor`; žádný generovaný kód).** · 10 b + 2 b bonus · odevzdání v neděli 5. týdne · odhad práce 6–8 h`; references `(→ 02c §3, 03a §3)` → `(→ 02 §3, 03 §1)`; instructions block from the rewritten `docs/odevzdavani.md`; "Použití AI" cell mentions the `tutor` agent. Spec, tests, rubric (3 b visible tests, 3 b hidden tests, 3 b tables + Q1–Q6, 1 b quality / AI log; bonus A stable recurrence, bonus B `Decimal` 50 digits) as in `_rework/04_outlines/week_03.md` §DU1.

## Doplněk `03x_doplnek_soubory.ipynb` (WP2; no master; writes only into `tmp/`)
From 03c §1–§3: f-string format specs and the aligned table; string methods, raw strings (`r"\alpha"` for Matplotlib in B07), `str` vs `bytes` + `encoding="utf-8"`; `pathlib` operations; `with open(..., encoding="utf-8")`; `csv` (`writer`, `DictReader`, `newline=""`), `json`; the Czech decimal comma 🪤 (`float("1,5")`). Header `# 03x · Doplněk: řetězce, soubory, formátování` + "Nepovinné; úlohy 10 ho používají."

## v1 → v2 mapping and deletions
03a §1–6 → §1 (match shortened); 03b §1–5 → §2; 03b §6–7 → §3; 03b §8 → §4; 03c §4–5 → §4; 03c §1–3 → `03x`. Lab: 1.1 → 1; 1.2 → 8; 1.3 → 2; 1.4 → ✏️ 1; 1.5 → 11; 2.1 → ✏️ 2; 2.2 → 6; 2.3 → 4; 3.1 → ✏️ 3; 3.2 → 3; 3.3 → 9; 4.1 → 5; 5.1 → 10; 5.2 → dropped; 6.1 → ✏️ 4; 6.2 → 7; 7 → 12. Delete `03a…03c`, `03_cviceni` (+ master).

## Copilot credit estimate
Teacher: 1 Ask demo ≈ 1–3. Students: tasks 4, 7 ≈ 2; explanations ≈ 1 → ≈ 3.

## Stav po implementaci (review v2, listopad 2026)

- Time: §1 ≈ 21 min, §2 ≈ 15 + 💬 5, §3 ≈ 23, §4 ≈ 15; break ≈ min 47–50.
- Moves: `match` → `04x` §1; `functools.cache` + `%timeit` → §4; `newton_sqrt` + `ConvergenceError` → start of §3; `warnings` → §3; Fibonacci generator → task 8.
