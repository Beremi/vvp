# Week 02 — Jádro Pythonu: objekty, čísla, funkce, ladění

**Work package:** WP1. **AI mode:** 🚫 for predict-then-run, 🧑‍🏫 otherwise (AI may explain error messages and concepts; completions off).
**Prerequisites:** W1. **Lecture:** 02a (30 min), 02b (25 min), 02c (20 min), 02d (15 min). **Lab:** `02_cviceni.ipynb`.

## Learning goals
- Predict the effect of assignment, aliasing, in-place mutation vs rebinding, `+=`, shallow vs deep copy, slicing, for lists/tuples/sets/dicts.
- State the rules: `{}` is a dict; set/dict keys must be hashable; dicts keep insertion order; `None` is a singleton (`is None`).
- Explain integer vs float arithmetic in Python: unbounded `int`, `/` vs `//` vs `%` (floor semantics), precedence incl. `-2**2`, chained comparisons, short-circuit `and`/`or`.
- Explain IEEE-754 doubles: `0.1+0.2`, machine epsilon, spacing (`math.ulp`), `2**53+1`, `inf`/`nan`, overflow, cancellation; compare floats with `math.isclose` and choose tolerances; know `Fraction`/`Decimal` exist (and that `Decimal` precision = significant digits).
- Write functions with positional/keyword/default/`*args`/`**kwargs` parameters and simple annotations; use `if/elif/else`, `for`/`range`, `while`/`break`/`else`; recursion.
- Read a traceback bottom-up, name the common exception types, use the VS Code debugger (breakpoints, step, watch, conditional breakpoints, logpoints), `breakpoint()`, `%debug`; write a minimal reproducible example; ask a tutor about an error correctly.

## Reuse / fix notes
- From `02a`: keep the aliasing → `.copy()` → nested copy → `deepcopy` progression, the tuple-with-list example, the slicing cells (incl. negative step and `slice` objects). **Fix:** the `id` demo must contrast in-place mutation (`lst.append`, id unchanged) with rebinding (`x = x + 1`, new id), not "immutability"; `{}` is an empty dict; "hashable" not "immutable"; add dict order and `None`; **import no NumPy** in W2.
- From `02b`: drop the operator catalogue; **fix** `+=` (calls `__iadd__`, mutates lists in place: `y = x; x += [2]` changes `y`); `*` is unpacking syntax, not an operator; add precedence, `@` mention, chained comparisons, short-circuit, floor division with negatives, `divmod`, `is` vs `==`, walrus one line; keep lexicographic list comparison and set subset comparison (1 cell each).
- From `02c`: order `if` **before** recursion; add `while` (moved from 03a); keep one `max_of_three` with `>=`/`max()` (the old strict-`>` version raised `NameError` on ties — show it as a 🪤 trap); add keyword args, `*args/**kwargs`, keyword-only, `range` explained, docstring + annotation syntax, the mutable-default pitfall is **deferred to W4** (mention "default is evaluated once — W4").
- From `02d`: keep the debugger walkthrough and expand (step into/over/out, watch, conditional/log breakpoints); add traceback reading, `breakpoint()`/`pdb` basics, `%debug` post-mortem; verify the "Debug Cell" shortcut or describe the menu path instead; one intentional error cell, not two duplicates.
- From `02_ukoly`: collapse the 28 micro-tasks into predict-then-run items; drop the `id()`-of-literals tasks (interning) or reframe as an implementation detail; keep the GCD debugger tasks; "first n primes" now has `while` available.

---

## `02a_objekty_a_kontejnery.ipynb` — „Objekty, odkazy a kontejnery“ (~40 cells, runtime < 2 s)

1. **Jména a objekty** — `a = [1, 2]`, `b = a`; `id`, `is` vs `==`; diagram (names → objects); `type`; everything is an object. 🔮 item: `b = a; b.append(3); print(a)`.
2. **Změna na místě vs přiřazení nového objektu** — `lst.append(1)` keeps `id`; `lst = lst + [1]` makes a new object; `x = x + 1` for ints always new (ints immutable). Table of mutable (list, dict, set) vs immutable (int, float, str, tuple, frozenset, bool, None) types. 🔮 item: `s = "ab"; s += "c"` (new object) vs `l = [1]; l += [2]` (same object — `+=` is `__iadd__`). ⚠️ box: the old materials said `x += y` ≡ `x = x + y`; true for immutables only.
3. **Základní typy** — int, float (1 line; details in 02b), bool (`True == 1`), str (immutable, slicing), `None` (`is None`), conversions (`int("12")`, `float("1e-3")`, `int(3.9)` truncates, `round` banker's rounding `round(2.5) == 2` as a 🔮 item).
4. **Kontejnery** — list (ordered, mutable), tuple (immutable; one-element `(1,)`), set (unordered, unique, hashable elements, `{}` is **dict**, `set()` is empty set), dict (keys hashable, insertion order, `.get`, `.items`, `in` on keys). Hashable rule with `(1, [2])` → `TypeError` (💥 cell). Lexicographic comparison of lists and set `<=` subset (keep, 1 cell each).
5. **Řezy (slicing)** — `a[start:stop:step]`, negatives, `a[::-1]`, `slice` object, slicing a list **copies** (🔮: modify slice, original unchanged — contrast with NumPy later), assignment to slices `a[1:3] = [9]`.
6. **Aliasing, mělká a hluboká kopie** — keep the progression: `b = a` → `b = a.copy()` → nested list still shared → `copy.deepcopy`; tuple containing a list (`t[1].append`) 🔮; function arguments are references (preview of W4: a function can mutate the caller's list).
7. **Konverze a užitečné vestavěné funkce** — `len`, `sum`, `min/max`, `sorted` (returns new) vs `.sort()` (in place, returns `None` — 🔮 `a = a.sort()`), `enumerate`/`zip` preview (W3), `help`/`dir` reminder.
8. 🪤 AI past #1 (first of the course): assistant-written `def normalize(values): total = sum(values); for i in range(len(values)): values[i] /= total; return values` — it mutates the caller's list; show caller's data changed; fix with a new list. (Format per conventions.)
9. Shrnutí / Ověř se (5 questions).

## `02b_cisla_a_plovouci_carka.ipynb` — „Čísla: celá, racionální a s plovoucí čárkou“ (~38 cells, runtime < 3 s)

1. **Celá čísla** — unbounded (`2**200`, `math.factorial(100)`), `//` and `%` floor semantics (`-7 // 2 == -4`, `-7 % 2 == 1`, invariant `a == (a//b)*b + a%b`), `divmod`, `**` and `pow(a, b, m)`, bit ops one line.
2. **Priorita operátorů** — short table (`**` > unary `-` > `* / // %` > `+ -` > comparisons > `not` > `and` > `or`); 🔮 items: `-2**2`, `2**3**2`, `1 < 2 < 3`, `not 1 == 2`; `and`/`or` return an operand (`0 or 5`), short-circuit (`x != 0 and 1/x > 1`); `@` exists (W6).
3. **Co je float** — IEEE-754 double: 64 bits = sign, 11 exponent, 52 mantissa; representable numbers are a finite grid that gets coarser away from 0; `sys.float_info` (max, min, epsilon, dig=15); `math.ulp(1.0)`, `math.ulp(1e16)`; `(0.1).hex()` or `decimal.Decimal(0.1)` to show what 0.1 really is.
4. **Důsledky** (each a 🔮 cell + explanation): `0.1 + 0.2 == 0.3`; `2**53 + 1 == 2**53` (float); `1e16 + 1 - 1e16`; `sum([0.1]*10) == 1.0` vs `math.fsum`; `0.1 * 3`; `float("inf")`, `math.inf - math.inf`, `math.nan != math.nan`, `math.isnan`; overflow `1e308 * 10` → `inf` (floats don't raise, ints never overflow); `10**400` int fine but `float(10**400)` → `OverflowError` (💥 cell).
5. **Jak porovnávat floaty** — `math.isclose(a, b, rel_tol=1e-9, abs_tol=0.0)`: relative vs absolute; why `abs_tol` is needed near 0; choosing tolerances (a rule of thumb: rel_tol ≈ 10× the error you expect, never below ~1e-15). 🪤 AI past: `abs(a - b) < 1e-9` fails for `a = 1e20` (relative error 1e-29 would never be < 1e-9... *implementer: pick an example where the absolute check is wrong both ways*: `isclose(1e20, 1e20 + 1e5)` true relatively, `abs` check false; `abs(1e-12 - 2e-12) < 1e-9` true though relative error 100 %).
6. **Katastrofické krácení** — `(1 - math.cos(x)) / x**2` for `x = 1e-4, 1e-6, 1e-8` vs the stable `2 * math.sin(x/2)**2 / x**2` and the limit 0.5; print a table with f-strings (`:.16e`); 🧮 box: subtracting nearly equal numbers loses the leading digits; AI-written code does this silently. Second example: quadratic formula with `b² ≫ 4ac` (`x1*x2 = c/a` trick) — optional ➕.
7. **Přesná aritmetika** — `fractions.Fraction(1, 3)` (exact; slow), `Fraction(0.1)` shows the binary value; `decimal.Decimal` with `getcontext().prec = 50` — ⚠️ `prec` = **significant digits**, not decimal places (the old DU1 confused this); `Decimal("0.1") + Decimal("0.2")`.
8. **Komplexní čísla** — `1j`, `abs`, `cmath.sqrt(-1)`, `.real/.imag/.conjugate()` (1 cell).
9. Shrnutí (8 bullets: the float facts to remember) / Ověř se (asserts the student completes: `assert math.isclose(sum_of_tenths, 1.0, rel_tol=...)` choose the tolerance).

## `02c_funkce_a_rizeni_toku.ipynb` — „Funkce a řízení toku“ (~32 cells, runtime < 2 s)

1. `if/elif/else`; truthiness (`[]`, `0`, `None` are falsy); conditional expression `a if c else b`.
2. `for` over a list/str/range; `range(start, stop, step)` is end-exclusive (🔮 `list(range(10, 0, -3))`); `break`, `continue`, `for … else` (runs when no `break`) with a prime-check example.
3. `while` with a counter and with a convergence condition (`while abs(x*x - a) > 1e-12:` — first iterative method: Heron's sqrt, 6 lines; say "DU1 builds on this"); infinite-loop safety (`max_iter`), `while True` + `break`, do-while emulation (1 cell).
4. `def`: parameters, `return` (multiple values → tuple; no `return` → `None`), docstring (one-line, Czech), simple annotations `def area(r: float) -> float:` ("documentation for humans and tools; checked in W10"), default arguments (immutable only — "mutable defaults have a trap, W4"), keyword arguments, keyword-only after `*`, `*args`/`**kwargs` (one example each: `def mean(*values)`, `def plot(**options)`), unpacking a list into a call `f(*lst)`.
5. Functions are objects: assign to a name, pass as argument (`apply(f, x)`), return a function (preview W4); `lambda` for short key functions only (`sorted(words, key=lambda w: len(w))`), ⚠️ never `name = lambda …` (E731).
6. Recursion (now after `if`): `factorial`, recursion depth limit (`sys.getrecursionlimit`) and why loops are preferred for numerics.
7. `max_of_three` one correct version (`>=`) + `max()`; 🪤 trap: the strict-`>` version with ties → `UnboundLocalError`/`NameError` (💥 cell).
8. `pass`, `global` (preview W4 only by name), `match` (one literal example; destructuring in W3).
9. Shrnutí / Ověř se.

## `02d_ladeni_a_chyby.ipynb` — „Ladění a čtení chyb“ (~20 cells; two `raises-exception` cells)

1. **Traceback odspodu** — a 3-level call chain raising `ZeroDivisionError` (💥 cell); annotate: last line = type + message; frames read bottom-up; file/line/function; "most recent call last". Common exceptions table: `NameError`, `TypeError`, `ValueError`, `IndexError`, `KeyError`, `ZeroDivisionError`, `AttributeError`, `ImportError`, `RecursionError` — each with a one-line cause.
2. **Debugger ve VS Code** — breakpoints (gutter), "Debug Cell" (menu path; mention the shortcut may differ), Step Over/Into/Out, Continue, Variables/Watch, Debug Console (evaluate expressions), conditional breakpoints and logpoints (right-click), the "Run by line" button in Jupyter; practise on a provided function (GCD).
3. **`breakpoint()` a `pdb`** — insert `breakpoint()`; commands `n`, `s`, `c`, `p x`, `q`; `%debug` after an exception (post-mortem) — demo on the 3-level chain; `%pdb on` one line.
4. **Jak hledat chybu systematicky** — reproduce → minimise (MRE: smallest input that fails) → localise (print/debugger/bisect) → fix → add a check so it stays fixed (preview: tests). "Print debugging" with f-strings `f"{x=}"` is fine.
5. **Chyby a AI** — 🧑‍🏫 how to ask: paste the **last 10 lines of the traceback + the function**, not the whole notebook; ask "Vysvětli, co tato chyba znamená a kde vzniká" (not "oprav to"); verify the explanation by reproducing; ⚠️ assistants sometimes explain the code they *expected*, not the code you pasted. Example prompt in a box.
6. Shrnutí / Ověř se (3 tracebacks in markdown; student names the error and the line).

---

## `02_cviceni.ipynb` — „Cvičení 2: objekty, čísla, funkce, ladění“

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Odhadni výstup (8 položek) | Prediction dict for: `b = a; b.append`; `a += [1]` with alias; `t = (1, [2]); t[1].append(3)`; `s = a[:]; s[0] = 9`; `type({})`; `{(1, [2]): 1}`; `0.1 + 0.2 == 0.3`; `-7 // 2`; `round(0.5), round(1.5)`; `2**53 + 1 == 2**53` (ints! → False) vs `2.0**53 + 1 == 2.0**53`. | easy | 🚫 | check cell compares the dict with computed truth; prints which items differ |
| 1.2 ⭐ `is` vs `==` | Explain in a markdown cell why `[] == []` is True but `[] is []` is False; then `x = None; x == None` vs `x is None`. | trivial | 🚫 | none |
| 2.1 ⭐ Faktoriál dvakrát | `factorial_iter(n)` (loop) and `factorial_rec(n)`; `ValueError` for negative n. | easy | 🚫 | asserts vs `math.factorial` for 0..20; `pytest.raises`-style try/except for −1 |
| 2.2 ⭐ Prvních n prvočísel | `first_primes(n) -> list[int]` with `while` and a helper `is_prime`. | easy–medium | 🚫 | assert `first_primes(10) == [2,3,5,7,11,13,17,19,23,29]` |
| 2.3 ⭐ Spoření | Years until savings reach 1 000 000 Kč with 9 % interest and 12 000 Kč deposited at the **end** of each year starting from 0 (spec unambiguous). | easy | 🚫 | assert equals the reference integer (teacher computes; store the number in the check) |
| 2.4 ➕ Průměr a rozptyl | `mean(values)`, `pvariance(values)` two-pass; compare with `statistics`; then the one-pass formula on `[1e8+1, 1e8+2, 1e8+3]` → see the error. | easy | 🚫 | `math.isclose` vs `statistics.pvariance` |
| 3.1 ⭐ Strojové epsilon | Find the smallest `eps = 2**-k` with `1 + eps != 1` by halving; compare with `sys.float_info.epsilon`; repeat for `1e8 + eps != 1e8` and explain (spacing grows with magnitude). | easy | 🚫 | assert found eps == `sys.float_info.epsilon` |
| 3.2 ⭐ Krácení | Table of `(1 - cos x)/x²` vs stable formula for `x = 10**-k, k=1..9`; identify from which k the naive one is wrong by > 1 %. | easy | 🚫 | assert the stable version within 1e-12 of 0.5 for x=1e-8; predicted k matches |
| 3.3 ➕ Sčítání | `sum([0.1]*n)` vs `math.fsum` vs `n*0.1` for n = 10, 100, 10⁶; which is exact? Explain. | easy | 🚫 | isclose checks |
| 3.4 ➕ `Decimal` | Compute `Decimal(1)/Decimal(7)` with `prec = 30`; count the digits; explain prec. | trivial | 🚫 | assert string length |
| 4.1 ⭐ Debugger: NSD | Keep the three GCD tasks (breakpoint on line 3 and watch `u, w`; conditional breakpoint `w == 0`; logpoint printing `u, w`). Student pastes the logpoint output into a markdown cell. | easy | 🚫 | none (teacher checks the pasted trace) |
| 4.2 ⭐ Najdi chybu debuggerem | Provided buggy bisection `bisect(f, a, b, tol)` (bug: updates `a = mid` on the wrong sign branch, so it converges to the wrong end); find the bug with the debugger, fix. | medium | 🚫 | assert `abs(bisect(lambda x: x*x - 2, 0, 2, 1e-10) - 2**0.5) < 1e-9` |
| 4.3 ⭐ Traceback a tutor | Provided snippet raises `TypeError` (`"3" + 4` inside a helper two calls deep). Read the traceback, write which line is wrong; **then** ask the tutor to explain the error (prompt given) and note one thing the tutor said that you verified. | easy | 🧑‍🏫 | none |
| 5 🏆 Hornerovo schéma | `polyval(coeffs, x)` via Horner's scheme; compare with the naive `sum(c * x**k)` on `x = 1e3`, degree 20 — which is more accurate and why? | medium | 🚫 | isclose vs `Fraction`-exact evaluation |

**Teacher notes:** masters in `_solutions/Week_02/`. For 2.3 compute the reference with the master and hard-code the integer in the public check. For 4.2 ship the buggy function in the public notebook (the master contains the fixed version inside solution markers).

**Data files:** none. **Homework:** none this week; remind that DU1 comes in W3 and uses `while`, functions, floats.
