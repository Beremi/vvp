# Final review — Week 03 + Week 04 (incl. DU1, DU2)

Scope: `Week_03/`, `Week_04/`, `_solutions/Week_03/`, `_solutions/Week_04/`.
Every number quoted in prose was checked against executed output (Python 3.14.7 env). Lab/DU edits were made in the masters, and the public files were regenerated with `tools/strip_solutions.py`.

## Opraveno

### A. Pending proofread list (`pending_proofread_W03-W04.md`), all 42 items verified and applied

All 42 items turned out to be correct. Each one was located by content.

| # | File / place | Fix |
|---|---|---|
| 1 | 03a §3 (cell after the Newton table) | The false claim „Přesněji to v dvojité přesnosti nejde“ is replaced. Verified: `math.sqrt(2)` is correctly rounded, while the Newton fixed point …0949 is 1 ulp off. |
| 2 | 03a §3 | „exponent se zdvojuje“ is now „od $x_2$ dál … (2e-3 → 2e-6 → 2e-12); první kroky … pomalejší“. |
| 3 | 03a Shrnutí | „pro √2 skončí o 1 ulp vedle“. Verified: a = 3, 5, 7, 0.1, 1e10 land exactly on `math.sqrt`, while 2, 10 and 0.5 do not. |
| 4, 9 | 03a §6 | „`|` spojuje alternativní vzory (tady dva literály)“ and „Pro neznámý … tu funkce vrací `math.nan`“. |
| 5 | 03a §1 | „Přesně … zhruba“ contradiction is now „Právě tohle dělá…“. |
| 6–8, 10 | 03a | „Který ze dvou řádků“, „Ve cvičení“, „vyvolá přes 2,6 milionu rekurzivních volání“ (verified: 2 692 537 calls), „vyčerpaný generátor už nic nevydá (a nehlásí chybu)“. |
| 11 | 03b §3 | `except Exception` also swallows `NameError`. Rewritten so that only `KeyboardInterrupt` is specific to bare `except:`. |
| 12 | 03b §5 | `with` used before 03c, so a parenthetical „blok `with` podrobně v 03c; tady jen vymezuje, kde nastavení platí“ was added. |
| 13 | 03b §7.1 | Tutor box now follows the §7.3 pattern („… (ne „napiš mi …“).“). |
| 14 | 03b §1, 04a §2/§2.3, 04b §3 headings | „vs“ is now „vs.“. The same fix was applied to the inline „vs“ in the 03a and 04a Předpoklady. |
| 15 | 03c §5 🧮 | Corrected operation counts: loop 199 multiplications; recursion 200 multiplications and 201 calls. |
| 16 | 03c §4 DU tree | Added `obrazky/`. |
| 17 | 03c §3 | Stray output `13` suppressed with `_ = …write_text(...)`. |
| 18, 19 | 04a Předpoklady, §7 | Module cross-reference is now `03c §4`. |
| 20 | 04a §3 code comment | Without `nonlocal` the result is `UnboundLocalError`, not a new local name. The comment now says so. |
| 21–25, 27, 28 | 04a | Closure definition wording; „funkci s pevně danými argumenty, např. `f(t)` nebo `f(t, y)`“; „v několika prostorech jmen; tyto výskyty…“; copy comment; „nový, nezávislý stav“; „objekt `cell`, nezaměňovat s buňkou notebooku“; removed the double punctuation in the 🪤 box. |
| 26 | 04a §7 | `jmeno` is now `jméno`. |
| 29–31 | 04b | f-string cross-references are now `03c §1`, and the json cross-reference is `03c §3`. |
| 32 | 04b §9 | The 03b class has a docstring body, not `pass`. Wording fixed. |
| 33 | 04b §6.2 | „konzistentní hash neexistuje“ was wrong (a constant hash is consistent). It now says that no usable hash exists. |
| 34, 35 | 04b §12 🧮 | Half an ulp, not one. Also corrected the claim that verification would catch it: a float random test cannot. |
| 36–38, 40 | 04b | „ve `vars(obj)`“, „sdílejí“ (2×), „v prostoru jmen třídy“ (glossary). |
| 39 | 04b §4 | „Setter může mít i *odvozená* vlastnost. Příklad: …“ |
| 41, 42 | 04b §12 and §3 | 🪤 box moved before „Návrh A“, now with „Najdi chyby v obou návrzích…“. Removed double punctuation „…“. |

### B. Own findings: lectures
- **03b §8:** The DU1 test command said „z kořene repozitáře `Week_03/DU1`“. It now reads „z kořene svého repozitáře `vvp-DU` (`python -m pytest -q DU1`)“, consistent with `docs/odevzdavani.md`.
- **03c §1:** The `round` cross-reference is now `(→ 02a §3)`.
- **04b §4:** Awkward „kód — validaci nebo dopočet —, použij“ is now in parentheses.
- **04b §12:** „dvě **zachycené** varianty z našich pokusů“ claimed captured outputs that cannot be verified (§7.9 honesty). Now: „dvě typické varianty uložené přímo v notebooku“.

### C. Labs (masters edited, public regenerated)

**`03_cviceni`:**
- 3.3: „Tolerance volej rozumně“ is now „Tolerance vol rozumně (→ 02b §5)“.
- 4.1: „`git diff` musí být prázdný“ cannot hold, because the student has edited the notebook itself. It is now `git diff priklad_testu`.
- 6.1: Module cross-reference is now `03c §4`.

**`04_cviceni`:**
- The badge referred to „úloha 6.1“, but the heading is „6.“. Fixed.
- The tutor box in 6 was missing the „(ne „napiš mi …“)“ tail. Added.
- The ⚠️ box in 6 made an unverifiable generalisation about assistants. Rewritten, with a cross-reference to 04b §12.
- **⭐ load:** The estimate was about 95 min. 1.11 (Taylor factory; closures are already covered by 1.10 and 2.2b) and 4.2 (Vector2D extension) were demoted from ⭐ to ➕, which leaves about 80 min. See the decisions section.

### D. DU1 (spec ↔ skeleton ↔ visible tests ↔ hidden tests ↔ master)
- **Limit-experiment deviation, verified mathematically and numerically.** The original recurrence $b_{2n}^2=(b/2)^2+(1-v)^2$ is stable:
  - $(1-v)^2 \approx b^4/64$ is $b^2/16$ times smaller than $(b/2)^2$.
  - The relative error $4\varepsilon/b^2$ of $1-v$ therefore enters only as about $\varepsilon/2$. The error reaches 8.9e-16 at n = 30.
  - The implementer's "short" formula $2(1-v)$ is algebraically identical but exposes the cancellation. Best error is 8.7e-9 at n = 15; π = 0 from n = 27.
  - Bonus A $b^2/(2(1+v))$ equals the outline's $b^2/(2+\sqrt{4-b^2})$ and reaches 2.2e-15.
  - The solution-note crossover estimate (N ≈ 2.8e4, n ≈ 12) checks out.
  - The deviation is correct and pedagogically better (Q6.3 asks *why* the original works).
- **Other numbers checked:**
  - Polygon error equals $2\pi^3/(3N^2)$ (5.476e-7 at N = 6144).
  - Q3: n = 10. Q4: 6 terms. The Newton series over-estimates for all n (sign verified).
  - Q5: the term ratio tends to ¼ from below.
  - Heron fixed-point explanation verified (`2/x` = `math.sqrt(2)`, and the average rounds back).
  - `pi_1000.txt` verified against mpmath: all 1000 decimals correct.
  - Figures match the text (A, B, C, M, E; the 30° sector).
- Fixes:
  - Cross-reference `03c §2` is now `§1`.
  - Bonus-cap wording „celkem nejvýš 40 b za DU“ is now „za všechny DU dohromady nejvýš 40 b“.
  - Q1.3 solution note said „celkem 34“, but the computed value is 35. Fixed.
  - Q6.2 solution note had the rounding threshold for $v_n\to1$ off by 2× ($\varepsilon/2$ → about $\varepsilon/4$).
  - **Hidden test added:** the spec requires `ValueError` for `n_iter < 0`, but no test checked it (a wrong variant passed). Added `test_heron_negative_iterations_raise`.
  - Visible-test docstring now gives the path for the student's own repo (`pytest -q DU1`).
- **Tests are not too strict:** an independent alternative implementation passes all visible and hidden tests (52 passed, 2 bonus skipped). The alternative used:
  - `0.5*(x + a/x)` with a while-loop,
  - history built by repeated calls,
  - a polygon loop that appends before updating,
  - a Newton history with a different coefficient update.
- **Tests are not too lax:**
  - Wrong starting value: caught by the `n_iter = 0` test.
  - Missing ¼ in $a_i$: caught (visible and hidden).
  - Off-by-one in the Newton history: caught by the hidden reference values.
  - Short formula used in the main function: caught by the hidden `stable_to_30` test.
  - `n_iter < 0`: now caught.

### E. DU2
- **Cross-reference:** the comparison with SymPy is in 11c §5, not 11a. Now „uvidíme v 11c“.
- **Bonus-cap wording:** same fix as DU1.
- **Master `Pow.__str__`** produced ambiguous output for `Pow(Const(-1), 2)` („-1^2“) and `Pow(Pow(x,2),3)` („x^2^3“), against the spec's „závorky musí být jednoznačné“. It now parenthesises Pow, Inv and negative-Const bases.
- **Master `UnaryExpr.simplify`:** `except ValueError, ZeroDivisionError:` (the new PEP 758 form) is now the parenthesised form taught in 03b.
- **Visible-test docstring path:** same fix as DU1.
- **Consistency:** spec table ↔ skeleton ↔ tests are consistent; the rubric is 4 + 3 + 1 + 2 bonus.
- **Numbers checked:**
  - Node counts 9/26/114, 13/30/88, 9/19/50.
  - Q2.2 counterexample at t = 0.5.
  - The hand-computed quotient derivative.

## Ponecháno záměrně
- **W03 lab ⭐ load:** about 80 min by estimate (13 ⭐ tasks, all small; exactly the outline's ⭐ set). Kept; flagged below.
- **04 lab task substitutions:**
  - 1.11 is a Taylor factory instead of `make_polynomial`.
  - 5.1 is `integral`/`compose` instead of `__mul__`/`derivative` (those are already done in 04b §7).
  - Both are justified deviations and are well verified (exact chain-rule identity plus a finite-difference check).
- **`Ratio` answer cell tagged `needs-solution`:** the public stub `@total_ordering class Ratio: ...` would raise in CI. Acceptable.
- **03a „2e-3“ for 2.5e-3:** an approximate order-of-magnitude list; kept.
- **03b `newton_sqrt` (relative tol) vs. lab 6.1 `newton_sqrt` (absolute tol):** different on purpose. The tests pass `tol = 1e-12*a`.
- **DU2 hidden `test_bonus_simplify_rules` compares `str(...) == str(Const(0))`:** natural for the stated rule „e·0 → 0“. A student folding to `Const(0.0)` would fail. Low risk; kept.
- **DU1 `test_pi_newton_is_fast` (< 10 ms for 50 terms):** about 100× headroom; kept as in the outline.
- **Ruff formatting:** `ruff format` would reformat several notebooks, but CI formats only `src tools tests` (§5.7). Not touched.

## Pro jiné rozsahy
- `Week_11/11c_sympy_do_numpy.ipynb` heading „## 5. DU2 vs SymPy“ is missing the dot (should be „vs.“).
- Incoming cross-references into W03/W04 from later weeks were checked (`→ 03b §7`, `→ 04a §4`, plain `→ 03b/03c/04a/04b`, `→ DU2`). All point to the right sections. No action needed.

## Rozhodnutí pro vyučujícího
1. **Lab ⭐ load:**
   - W04: I demoted 1.11 and 4.2 to ➕. That is still about 80 min of ⭐; consider also making 5.1 (Polynomial `compose`) ➕.
   - W03: 13 ⭐ tasks ≈ 80 min. Candidates for ➕ are 6.2 (tutor comprehension) or 3.2 (second derivative).
   - Please confirm against real lab timing.
2. **DU1 limit experiment:** the "short" formula $2(1-v)$ is an implementer addition that replaces the outline's claim. The outline claimed the original recurrence breaks down; it does not. I recommend keeping it, because it is mathematically correct and the better lesson (Q6.3).
