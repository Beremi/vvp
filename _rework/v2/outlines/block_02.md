# Block 02 – Jádro Pythonu: objekty, čísla, funkce, chyby

**WP:** WP1. **Files:** `Week_02/02_jadro_pythonu.ipynb` (main; master), `Week_02/02_ukoly.ipynb` (tasks; master), `Week_02/02x_doplnek_cisla.ipynb` (supplement, no master). **Homework:** none (DU1 comes in B03 and uses `while`, functions, floats). **Credits:** ≈ 3.

## Learning goals
- Predict the effect of assignment, aliasing, in-place mutation vs rebinding, `+=`, shallow/deep copy and slicing for lists/tuples/sets/dicts; state the hashability rule and that `{}` is a dict.
- Explain `int` vs `float`: unbounded ints, `//`/`%` floor semantics, precedence (`-2**2`), chained comparisons.
- Explain IEEE-754 doubles (`0.1 + 0.2`, machine epsilon, `2**53 + 1`, `inf`/`nan`, overflow, cancellation) and compare floats with `math.isclose` with a justified tolerance.
- Write functions with defaults, keyword and `*args`/`**kwargs` parameters and simple annotations; use `if/for/while` incl. `for … else`; write the first iterative method (Heron).
- Read a traceback bottom-up and use the VS Code debugger (breakpoint, step, watch) and `breakpoint()`.

## Time plan
| min | segment |
|---|---|
| 0–5 | Úvod (DU repo status; today = "what is in your head before NumPy"). |
| 5–30 | §1 Jména, objekty, kontejnery (+ ✏️ 1). |
| 30–55 | §2 Čísla a float (+ ✏️ 2, 💬 demo 1). |
| 55–65 | Přestávka. |
| 65–85 | §3 Řízení toku a funkce (+ ✏️ 3 Heron). |
| 85–105 | §4 Traceback a debugger (+ ✏️ 4, 💬 demo 2). Shrnutí. |
| 105–170 | Samostatné úlohy. |
| 170–180 | Závěr (show prediction results of task 1 on the projector; DU1 next week). |

## Main notebook `02_jadro_pythonu.ipynb` (≈ 100 min walkable; runtime < 3 s; ≈ 60 cells; ≤ 6 🔮 boxes)

### 1. Jména, objekty a kontejnery (≈ 25 min)
Reuse 02a §1–§6 condensed (v1 had 13 boxes; keep 3 🔮 here, move the rest to the task file).
1. `a = [1, 2]; b = a`; `id`, `is` vs `==`; diagram names → objects. 🔮 `b.append(3); print(a)` (the boilerplate sentence appears here once in full).
2. In-place vs rebinding: `lst.append` keeps `id`, `lst = lst + [1]` new; mutable/immutable table. 🔮 `s = "ab"; s += "c"` vs `l = [1]; l += [2]` (`__iadd__`). ⚠️ **Pozor.** `x += y` ≡ `x = x + y` only for immutables.
3. Basic types in one cell (`int`, `float`, `bool`, `str`, `None` with `is None`, conversions, `round(2.5) == 2` as a one-line fact).
4. Containers: list, tuple (`(1,)`), set (`{}` is a dict!), dict (insertion order, `.get`, `.items`); hashable rule with ⚠️ **Záměrná chyba.** `{(1, [2]): 1}` → `TypeError`.
5. Slicing (`a[::-1]`, slice copies a list – contrast with NumPy in B05), slice assignment.
6. Alias → `.copy()` → nested shared → `deepcopy`; 🔮 `t = ([1, 2], "a"); t[0] += [4]` (TypeError **and** the list changed – CP1 relies on it; verified in v1 02a §4).
7. 🪤 **AI past.** `normalize(values)` mutating the caller's list (02a §8), with the fix.
- **✏️ Společně: alias nebo kopie? (6 min)** – a 6-item prediction dict (`"stejný"`/`"jiný"` object after operations: `b = a`, `b = a[:]`, `b = a.copy()` with nested list, `b = copy.deepcopy(a)`, `t = (a, 1)` then `a.append`, `d2 = dict(d)` then `d["k"].append`); check compares with `is`/equality truth.

### 2. Čísla a float (≈ 25 min)
Reuse 02b §1–§6 condensed; `Fraction`/`Decimal`/complex → `02x`.
1. Ints: unbounded, `//` and `%` floor semantics (`-7 // 2 == -4`), `divmod`, `**`; precedence table; 🔮 `-2**2`, `1 < 2 < 3`, `0 or 5` (one box, three expressions).
2. What a float is: 64 bits, `sys.float_info` (epsilon, max, dig), `math.ulp(1.0)` vs `math.ulp(1e16)`, `Decimal(0.1)` to show the true value (one import, one line).
3. Consequences table in **one** code cell printing: `0.1 + 0.2 == 0.3`, `2.0**53 + 1 == 2.0**53`, `sum([0.1]*10) == 1.0` vs `math.fsum`, `math.inf - math.inf`, `math.nan != math.nan`, `1e308 * 10`; then ⚠️ **Záměrná chyba.** `float(10**400)` → `OverflowError`. 🧮 **Numerika.** floats are a finite grid that gets coarser away from 0.
4. Comparing floats: `math.isclose(a, b, rel_tol, abs_tol)`; why `abs_tol` near 0; rule of thumb for `rel_tol`. 🪤 **AI past.** `abs(a - b) < 1e-9` wrong both ways (`1e20` vs `1e20 + 1e5` and `1e-12` vs `2e-12`, from 02b §5).
5. Cancellation: `(1 - cos x)/x²` vs `2 sin²(x/2)/x²` table for `x = 1e-4, 1e-6, 1e-8` (f-string table; from 02b §6). 🧮 box: subtracting nearly equal numbers loses leading digits; AI-written code does it silently (link to B01 variance).
- **💬 Ukázka: tolerance od asistenta** – Ask, Auto. Prompt: „Napiš funkci `is_close(a, b)` pro porovnání dvou floatů. Jen kód.“ Expected: either an absolute-only check (`abs(a-b) < 1e-9`) or a correct relative+absolute one. Independent check cell: `is_close(1e20, 1e20 + 1e5)` (should be True), `is_close(1e-12, 2e-12)` (should be False); compare with `math.isclose`. Fallback: captured absolute-only version. Both outcomes teach ("i správná odpověď se ověřuje"). ≈ 1–2 credits.
- **✏️ Společně: strojové epsilon (6 min)** – stub: find the smallest `eps = 2**-k` with `1 + eps != 1` by halving; check `eps == sys.float_info.epsilon`; then repeat for `1e8 + eps != 1e8` and read the result (spacing grows).

### 3. Řízení toku a funkce (≈ 20 min)
Reuse 02c condensed: `if/elif/else` + truthiness (1 cell); `for` + `range` + `break/continue/for…else` with a prime check (2 cells); `while` with a convergence condition = Heron (`while abs(x*x - a) > 1e-12`), `max_iter` safety (2 cells); `def`: defaults (immutable only – "mutable defaults: blok 4"), keyword, keyword-only, `*args/**kwargs` (one example each), annotations as documentation; functions are objects (`sorted(key=lambda …)`; ⚠️ never `name = lambda`); recursion in one cell (`factorial`, depth limit). 🪤 **AI past.** `max_of_three` with strict `>` → unbound name on ties (02c §7; ⚠️ **Záměrná chyba.** cell).
- **✏️ Společně: Heron jako funkce (8 min)** – `heron_sqrt(a, tol=1e-12, max_iter=50)` returning `(x, n_iter)`; `ValueError` for `a < 0`; check vs `math.sqrt` for 2, 1e-8, 1e8 and that `n_iter ≤ 60`. This is the DU1 seed (say so).

### 4. Traceback a debugger (≈ 15 min)
Reuse 02d condensed: ⚠️ **Záměrná chyba.** 3-level call chain → `ZeroDivisionError`; read bottom-up (annotated md cell); common exceptions table (9 rows); VS Code debugger walkthrough on the provided GCD (breakpoint, Step Over/Into, Variables/Watch, conditional breakpoint) – teacher drives, students follow; `breakpoint()` + `n/s/c/p/q` in one cell; `%debug` one line; systematic search (reproduce → minimise → localise → fix → add a check).
- **💬 Ukázka: vysvětli chybu** – Ask, Auto, context = only the last 8 lines of a traceback + the failing function (`"3" + 4` two calls deep). Prompt: „Vysvětli, co tato chyba znamená a na kterém řádku vzniká. Neopravuj kód.“ Expected: correct explanation. Check: reproduce by running the cell. ⚠️ **Pozor.** assistants sometimes explain the code they *expected*, not the code you pasted → paste the real traceback, verify by reproducing. ≈ 1 credit.
- **✏️ Společně: najdi chybu debuggerem (6 min)** – provided buggy bisection (`a = mid` on the wrong sign branch); set a breakpoint, watch `a, b, mid`, fix; check `abs(bisect(lambda x: x*x - 2, 0, 2, 1e-10) - 2**0.5) < 1e-9`.

### Shrnutí
8 bullets (aliasing; `+=`; `{}`; slice copies; float grid + `isclose`; cancellation; `while` + `max_iter`; traceback bottom-up). Last line: `Doplněk (nepovinné): 02x_doplnek_cisla.ipynb – Fraction, Decimal (prec = platné číslice), komplexní čísla, pdb.`

## Task notebook `02_ukoly.ipynb` (core ≈ 50 min)

| # | Mode | Task | Statement | Diff. | min | Self-check | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 🚫 | Odhadni výstup (10 položek) | v1 lab 1.1 prediction dict: `b = a; b.append`; `a += [1]` with alias; `t = (1, [2]); t[1].append(3)`; `s = a[:]; s[0] = 9`; `type({})`; `{(1, [2]): 1}`; `0.1 + 0.2 == 0.3`; `-7 // 2`; `round(0.5), round(1.5)`; `2**53 + 1 == 2**53` (ints → False) vs `2.0**53 + 1 == 2.0**53`. | easy | 10 | dict check, answers in `<details>` | reuse v1 cells |
| 2 | 🚫 | Faktoriál dvakrát | `factorial_iter`, `factorial_rec`, `ValueError` for n < 0. | easy | 5 | vs `math.factorial` 0..20; try/except for −1 | v1 2.1 |
| 3 | 🚫 | Prvních n prvočísel | `first_primes(n)` with `while` + `is_prime`. | easy–medium | 8 | `first_primes(10) == [2,…,29]` | v1 2.2 |
| 4 | 🚫 | Krácení v tabulce | `(1 - cos x)/x²` vs stable formula for `x = 10**-k, k = 1..9`; from which k is the naive one off by > 1 %? Predict first. | easy | 8 | stable within 1e-12 of 0.5 at 1e-8; predicted k matches | v1 3.2 |
| 5 | 🚫 | Debugger: NSD | The three GCD debugger tasks (breakpoint + watch; conditional breakpoint `w == 0`; logpoint); paste the logpoint output into markdown. | easy | 8 | none (teacher checks) | v1 4.1 |
| 6 | 🧑‍🏫 | Traceback a tutor | Provided snippet raises `TypeError` two calls deep; write which line is wrong; **then** ask the tutor agent to explain (prompt given) and note one thing you verified. | easy | 7 | none; `Použití AI:` line | v1 4.3; ≈ 1 credit |
| **Navíc** | | | | | | | |
| 7 | 🚫 | Spoření | Years until 1 000 000 Kč at 9 % with 12 000 Kč at year end. | easy | home | hard-coded reference integer from master | v1 2.3 |
| 8 | 🚫 | Průměr a rozptyl | two-pass `mean`/`pvariance` vs `statistics`; one-pass formula on `[1e8+1, 1e8+2, 1e8+3]`. | easy | home | isclose | v1 2.4 |
| 9 | 🚫 | Sčítání | `sum([0.1]*n)` vs `math.fsum` vs `n*0.1`. | easy | home | isclose | v1 3.3 |
| 10 | 🚫 | `is` vs `==` | markdown explanation (`[] == []`, `x is None`). | trivial | home | none | v1 1.2 |
| **Výzva** | | | | | | | |
| 11 | 🚫 | Hornerovo schéma | `polyval` via Horner vs naive on `x = 1e3`, degree 20; which is more accurate and why. | medium | home | isclose vs `Fraction`-exact | v1 5 |

"Co dál": DU1 released next block (uses `while`, functions, floats); CP1 in B05 covers B02–B04.

## Homework
None.

## Doplněk `02x_doplnek_cisla.ipynb` (WP1; no master; runtime < 2 s)
From 02b §7–§8 and 02d §3: `Fraction` (exact, `Fraction(0.1)`), `Decimal` with `getcontext().prec = 50` (⚠️ prec = significant digits – DU1 bonus B uses it), complex numbers (`1j`, `cmath`), `pdb` commands and `%pdb on`, quadratic formula cancellation (`x1*x2 = c/a` trick). Header: `# 02x · Doplněk: přesná aritmetika, komplexní čísla, pdb` + one line "Nepovinné; nezkouší se; hodí se k DU1 bonusu B."

## v1 → v2 mapping and deletions
02a §1–6, §8 → §1; 02a §7 → dropped (built-ins are met in B03); 02b §1–6 → §2; 02b §7–8 → `02x`; 02c → §3; 02d §1–2, §4–5 → §4; 02d §3 → `02x`. Lab: 1.1 → 1; 1.2 → 10; 2.1 → 2; 2.2 → 3; 2.3 → 7; 2.4 → 8; 3.1 → ✏️ 2; 3.2 → 4; 3.3 → 9; 3.4 → dropped (in `02x` as text); 4.1 → 5; 4.2 → ✏️ 4; 4.3 → 6; 5 → 11. Delete `02a…02d`, `02_cviceni` (+ master).

## Copilot credit estimate
Teacher: 2 Ask demos ≈ 2–4. Students: task 6 ≈ 1, optional explanations ≈ 2 → ≈ 3.

## Stav po implementaci (review v2, listopad 2026)

- AI trap `max_of_three` moved from the main notebook to `02_ukoly` task 11 (🚫, Navíc); the main notebook keeps 2 traps and 1 ⚠️ Záměrná chyba box.
- `match` is **not** taught in B02 (nor in B03); it lives in the supplement `04x` §1.
