# Review: Weeks 01–04 (+ DU1, DU2, course infrastructure)

Scope: `Week_01`–`Week_04` (19 notebooks), `README.md`, `.devcontainer/`, `.vscode/`, `.gitignore`.
Method: every notebook was read in full (markdown and code), and copies of all lecture notebooks were executed in a scratch directory (Python 3.14, Linux). Only the deliberately placed errors occurred (listed below). The DU1 maths was checked against a reference implementation, and the 1000-digit π literal was checked against mpmath.

## 0. Global observations (apply to all four weeks)

- **No outputs are stored anywhere.** All 19 notebooks have `execution_count=None` and 0 outputs. That is good for git hygiene, but students cannot read a notebook without running it, and the "what should I see" reference is missing (this matters most for the exercise notebooks).
- **Style is uniform after the LS25/26 cleanup.** Each notebook is a numbered Czech markdown header, a short bullet list, then 1–5 tiny code demos. The tone is neutral and textbook-like, and terse. There are almost no "why it matters" passages and almost no scientific or numeric motivation. Examples are toy strings ("Ahoj", ovoce, elektrikář, "Jan, 30 let").
- **Exercise notebooks (`XX_ukoly`) have no checks at all.** There are no `assert`s, tests or reference outputs, and no solutions in the repo. Tasks are mostly one-liners.
- **Deliberate-error cells break "Run All".** These are 02d [2,4], 03b [1,8], 04a [5,11] and 04b [18]. A CI notebook runner such as nbmake/nbval would need `raises-exception` cell tags. Today nothing in the repo executes the notebooks automatically.
- **Kernel metadata is inconsistent.** Notebooks report 3.13.2, 3.13.3 or 3.14.2, and `DU2.ipynb` reports "usr 3.12.4" (the instructor's local env). The devcontainer uses `python:3.14-slim`. This is harmless but noisy.
- **AI is mentioned only in the DU boilerplate** ("Copilot, ChatGPT, Bard apod."; "Bard" is an outdated name). No lecture notebook in weeks 1–4 mentions AI assistants. Meanwhile `.vscode/settings.json` sets `editor.inlineSuggest.enabled: true`, so Copilot ghost text is on by default for anyone who has it.
- **Recurring "running examples" that are not declared as such.** The examples are primes (02_ukoly → 03c → 03_ukoly → 04_ukoly ×3), factorial (02_ukoly ×2, 03a, 03_ukoly) and max-of-three (4× in 02c). Repetition can be a strength, but here it reads as accidental. In places a lecture even contains the solution to the previous week's exercise: 03c `najdi_prvocisla` solves 02_ukoly 1.4/4.

---

## 1. Week 01

### 01a_git.ipynb (10 cells, all markdown)
- **Topics:** what Git/GitHub are, repo/remote, typical workflow, `init`/`clone`, `config user.*`, signing in to GitHub in VS Code, staging/commit, `remote add`, push/pull/fetch, branches (`switch`, legacy `checkout`), merge, conflict markers, a one-line list of advanced commands (stash, rebase, cherry-pick, tag, blame, reset, revert, bisect, submodule, worktree). Depth: **solid for the basics**, superficial for the advanced list.
- **Style:** a GUI-first explanation (VS Code Source Control) with the matching CLI commands. No exercises inside the notebook.
- **Valuable:** the GUI ↔ CLI pairing, the explanation of the three areas (working tree / index / history), and the modern `git switch`. Concise and accurate.
- **Problems / gaps:**
  - It is a notebook with zero code. It could be a markdown page or a slide.
  - Missing: `.gitignore` (the course's own `.gitignore` is a mess; see §6), `git log`/`git restore`, commit-message conventions.
  - Missing: **how students get weekly course updates** (clone course repo vs. their own `vvp-DU` repo; pulling updates over locally edited `XX_ukoly` notebooks gives conflicts). This is a typical pain point.
  - Missing: **notebooks in git**. Diffs of `.ipynb` JSON are ugly and outputs bloat the repo (nbdime, `nbstripout`). This matters because DUs are submitted as notebooks *with outputs*.
  - Missing: authentication background (HTTPS token vs. SSH). VS Code hides it, but it breaks outside Codespaces.
  - Missing: anything about AI-generated commits or reviewing diffs, which is now a core reason to know `git diff` well.

### 01b_proc_python.ipynb (5 cells, markdown)
- **Topics:** course intro and weekly outline (consistent with README), why Python / when not, history milestones, CPython vs. other implementations, tools (VS Code, pip, venv example), dynamic and strong typing, bytecode/VM, refcount + GC, tips. Depth: **superficial** (orientation).
- **Valuable:** the "when Python is not ideal" list, and the hint "performance via libraries and measurement, not guessing".
- **Problems:**
  - The history stops at 2020. Nothing on 3.10+ features, the 3.13 free-threaded build or the experimental JIT, although Week 12 discusses the GIL.
  - The implementation list (Jython, IronPython) is dated: Jython is still Python 2.7 only. More relevant today: PyPy, GraalPy, MicroPython, Pyodide.
  - It recommends a manual `venv` + `pip install jupyter` workflow in week 1. The README tells students to use Codespaces/devcontainer, and `venv` is taught again in 10d/11a. That is three places. The notebook does not mention Codespaces at all, nor `uv` or conda/mamba (common in scientific settings).
  - No mention of AI assistants (policy, how to use them, where they fail).

### 01c_VSCode_Jupyter.ipynb (2 cells, markdown)
- **Topics:** VS Code panels, recommended extensions, cell types, kernel selection, shortcuts. **Superficial**, and adequate for the purpose.
- **Problems:**
  - The extension list (Python, Pylance, Python Debugger, Jupyter, flake8, autopep8) roughly matches devcontainer.json. The devcontainer also adds GitHub PR and Git Graph and omits Python Debugger, which is installed transitively, so this is fine.
  - No mention of Copilot/AI chat in VS Code, even though inline suggestions are enabled in the repo settings.
  - Could be merged with 01b into a single "setup" notebook.

### 01d_hello_world.ipynb (20 cells: 10 md / 10 code)
- **Topics:** `print`, dynamic/strong typing demo, `import math`, `help`/`dir`, statements and line continuation, indentation (with a "broken formatting" demo), comments/docstrings, case sensitivity, `def`/`return`. Depth: **superficial**.
- **Valuable:** the deliberately ugly-spaced function (cell 13) that students auto-format. It is a nice way to show that whitespace outside indentation doesn't matter, and it introduces the formatter.
- **Problems:**
  - Cell 8 runs `help(math); dir(math)` in one cell. `help` dumps a huge text, and `dir` is shown only because it is the last expression. This is not explained.
  - Cell 11 demonstrates `\` continuation **inside a string literal** (`"Ahoj \⏎světe\⏎!"`). That is an obscure case and misleading as an illustration of statement continuation. Implicit continuation inside parentheses (the recommended PEP 8 way) is not shown.
  - The format shortcut "`Ctrl+Shift+I` / `Cmd+Shift+I`" is right for Linux only. On Windows it is `Shift+Alt+F`, and on macOS `Shift+Option+F`.
  - It overlaps heavily with the first half of 02a (variables, types) and 02c (functions).

### 01_ukoly.ipynb (15 cells)
| # | Task | Difficulty | Check | AI solves outright? | Still teaches with AI? |
|---|---|---|---|---|---|
| 1.1–1.3 | `git init`, create files, stage, commit | trivial | none (self) | AI gives the commands; student must *do* it | **yes**, hands-on tool use |
| 1.4–1.5 | branch `funkce1`, commit, merge (fast-forward) | easy | none | same | yes |
| 1.6 | provoke and resolve a merge conflict | easy-medium | none | AI can explain; resolution is manual | **yes**, the most valuable git task |
| 2.x | create a public `vvp-DU` repo with README, publish via VS Code | easy | instructor sees the repo | n/a | yes (prerequisite for DU) |
| 3.1–3.5 | print name, variable, number, sum, double of 2.5 | trivial | none | trivial | no (warm-up only) |

- Notes: 1.5 is a fast-forward merge, so no merge commit appears; students may be confused when Git Graph shows a linear history. It is worth saying so explicitly. Task 2 requires a **public** repo for homework (see §6, plagiarism).

---

## 2. Week 02

### 02a_promenne_a_typy.ipynb (49 cells: 21 md / 28 code)
- **Topics:** import forms (with numpy), names, "everything is an object" (`type`, `id`), mutable vs. immutable, basic types (int, float, bool, complex, str), containers (tuple, list, set, dict), aliasing, shallow vs. deep copy, tuple containing a list, slicing (incl. `slice` objects and negative steps), set operations, dict access/`get`, type conversion. Depth: **solid** on references/copies and slicing; **superficial** on numeric types.
- **Valuable:** the aliasing → `.copy()` → nested `.copy()` → `deepcopy` progression (cells 24–34), the tuple-with-mutable-list example, and the slicing cells. These are core and well sequenced. Keep them.
- **Problems / errors:**
  - Cell 8–9 **conflates rebinding with immutability**. `x = x + 1` changes `id` because of rebinding to a new object; `lst = lst + [1]` would also change `id`. The real contrast is in-place mutation vs. rebinding. The text says "U neměnných typů změna hodnoty znamená vytvoření nového objektu", which is OK, but the demo proves nothing about immutability.
  - Container overview lists "`set {}`". `{}` is an **empty dict**, not a set. This classic trap is not mentioned.
  - "Do `set` lze ukládat jen neměnné hodnoty" and "Klíč musí být neměnný typ" are imprecise. The real rule is **hashable**: `(1, [2])` is an immutable tuple but unhashable.
  - Dict insertion order (guaranteed since 3.7) and `None` are not mentioned. `bytes` is listed but never shown.
  - **Biggest gap for applied maths: no floating-point section.** Missing: IEEE 754, `0.1+0.2`, `sys.float_info.epsilon`, `inf`/`nan`, arbitrary-precision `int` vs. NumPy fixed width, `math.isclose`, `fractions`, `decimal`. 02b cell 18 shows `2/3 == 1 - 1/3 → False` with no explanation, and DU1's bonus suddenly uses `decimal`.
  - It imports numpy in the first cell of week 2. That works in the devcontainer, but it puts a third-party library before the language itself.

### 02b_operatory.ipynb (31 cells: 9 md / 22 code)
- **Topics:** unary (`not + - ~` and "`*` unpacking"), arithmetic, bitwise, identity/membership/logical/comparison, lexicographic list comparison, set subset comparison, assignment operators (list only), conditional expression. Depth: **superficial-to-solid**. Most of it is a catalogue with one demo per operator.
- **Valuable:** the lexicographic list comparison (cells 20–23) and the set-comparison-as-subset demo (cell 24). Both are non-obvious.
- **Problems / errors:**
  - The README promises "operátory a **precedence**", but there is **no precedence section**.
  - `*` is listed as a "unary operator". It is starred-assignment/unpacking syntax, not an operator.
  - Assignment operators are documented as "`+=` – `x = x + y`". That is **wrong for mutable types**: `+=` calls `__iadd__` and mutates in place. With `y = x; x += [2]`, `y` changes too (verified). This contradicts the aliasing lesson from 02a and is a real misconception generator.
  - Missing: `@` (matmul; essential before NumPy in week 6), chained comparisons (`a < b < c`), short-circuit semantics (`and`/`or` return operands), `//` and `%` with negative numbers (floor semantics, `-7//2 == -4`), `divmod`, `is` vs. `==` (and `is None`), the walrus `:=`, and float comparison via `math.isclose`.
  - Cells 25–27 are three near-identical one-liners. The catalogue style (one cell per operator) is low-value. An AI or the docs give the same information instantly.

### 02c_funkce_a_rizeni_toku.ipynb (22 cells: 8 md / 14 code)
- **Topics:** keywords (code shown only in markdown), a list of builtins, `def`, functions as objects, multiple return values, default arguments, recursion, `if/elif/else`, compound conditions, `for` with `else/break/continue/pass`. Depth: **superficial**.
- **Problems:**
  - **No `while` loop.** The README says "cykly", 02_ukoly 1.4/4 (first *n* primes) practically requires `while`, and the 02_ukoly debugging task is a `while` loop. `while` only arrives in 03a.
  - The recursion example uses `if` before `if` is introduced (the comment admits it: "vysvětlíme si ho později"). Reordering the sections would fix this.
  - Max-of-three is repeated four times (cells 11, 12, 14, 15). Cells 14–15 use strict `>`, so with ties (e.g. `x=y=z`) `max_value` is never assigned and the code raises `NameError`. The built-in `max()` is never mentioned.
  - Missing: keyword arguments, `*args`/`**kwargs`, keyword-only/positional-only parameters, `range` explained, docstrings and type hints on functions, the mutable-default pitfall (deferred to 04a, OK).
  - `lambda` is announced here but taught in 03a.
  - `keyword.softkwlist` (`match`, `case`, `_`, `type`) is not mentioned.

### 02d_ladeni.ipynb (6 cells: 4 md / 2 code)
- **Topics:** VS Code debugger only: breakpoints, debug cell, step controls, Debug Console, special breakpoint types (list). Depth: **superficial**.
- **Valuable:** the hands-on GUI debugger introduction (debugging is a skill AI does *not* replace), and the conditional/log breakpoints that are exercised in 02_ukoly §2.
- **Problems:**
  - Very thin. `pdb`, `breakpoint()` and `%debug` (post-mortem) are mentioned but never shown.
  - No section on **reading a traceback**, although the README says "ladění a práce s chybami".
  - The shortcut `Alt+Ctrl+Shift+Enter` for Debug Cell should be verified; it is not a default binding everywhere.
  - Both code cells raise `ZeroDivisionError`. Raising is intended, but cell 4 duplicates cell 2.
  - The overlap with 03b (`traceback`) is not cross-referenced.

### 02_ukoly.ipynb (77 cells, ~36 tasks)
| Section | Tasks (one line each) | Difficulty | Check | AI |
|---|---|---|---|---|
| 1.1 (28 tasks) | 1–20: create/print/convert variables, list append/len, dict create/add/keys, str→int, bool, empty list type | trivial | none | trivial |
| | 21–22: `id()` of two `5`s / two `"ahoj"`s | trivial | none | trivial; **misleading** (interning/small-int cache is a CPython detail, so students conclude "same value ⇒ same object") |
| | 23–24: `id()` of equal lists; dict aliasing + mutation | easy | none | trivial; still useful if done by prediction |
| | 25–26: even numbers via slicing; does modifying the slice affect the original | easy | none | trivial; 26 is a good concept question |
| | 27–28: list mutation keeps `id`; try to change `"ahoj"[0]` | easy | none | trivial |
| 1.2 (3) | pairs of variables of 5 types; try math operators across types; `abs` without `abs()` via ternary | easy | none | trivial; task 2 is open exploration, good *if* done by hand |
| 1.3 (1) | `dir()` on types/modules | trivial | none | trivial |
| 1.4 (4) | factorial iterative; recursive; average of list; first *n* primes | easy / easy / trivial / medium | none | trivial |
| 2 (3) | debugger on Euclid GCD: breakpoint line 3 and watch `u,w`; conditional breakpoint `w == 0` on line 5; logpoint | easy | none | **AI cannot do it for you**; still teaches |

- 1.1 is 28 micro-tasks of 1 line each. They are tedious and fully AI- and autocomplete-solvable (Copilot inline completion will fill most cells from the markdown alone).
- 1.4/4 needs `while`, which has not been taught yet (see 02c).
- The debugging section is the most durable part of the week.

---

## 3. Week 03

### 03a_lambda_a_rizeni_toku_II.ipynb (27 cells: 10 md / 17 code)
- **Topics:** lambda (simple, ternary, recursive), `for` recap, iterables, `enumerate`, `zip`, `while` (+else/break/continue), infinite-loop demo, do-while emulation, `match` (literals, `|`, guards, class patterns with a dataclass). Depth: **superficial-to-solid** (match is decent).
- **Valuable:** the `enumerate(zip(...))` combination, the infinite-loop safety demo, and the dataclass class-pattern `match`.
- **Problems:**
  - Every lambda is **assigned to a name** (`pricti_jedna = lambda ...`). That is PEP 8 E731, and flake8 (enabled in the devcontainer) flags it. The intro says lambdas are for `map`/`filter`/`sorted`, but **none of these is demonstrated**. The one legitimate use (`sorted(key=...)`) is missing.
  - The recursive lambda (`faktorial = lambda ...: ... faktorial(...)`) is a curiosity that teaches a bad pattern, and 03_ukoly 1.3 then asks students to do it.
  - The `for` recap (cells 6–7) duplicates 02c.
  - `while` comes a week too late (see 02c).
  - Cells 21 and 23 are the same `match` demo with different strings.
  - `match` is shown only on literals and one dataclass. Its real strength, **sequence/mapping destructuring** (`case (x, y):`, `case {"type": t}:`), is not shown.
  - A dataclass is used before classes (04b).
  - The title "Lambda a řízení toku II" is an awkward grab-bag.

### 03b_vyjimky_iteratory_comprehension.ipynb (19 cells: 6 md / 13 code)
- **Topics:** syntax vs. runtime errors, `try/except`, multiple excepts, `else/finally`, `traceback.print_exc`, `raise`, iterable/iterator/generator definitions, `iter`/`next`/`StopIteration`, generator functions, generator expressions, list/set/dict comprehensions. Depth: **solid** on generators, **superficial** on exceptions.
- **Valuable:** the generator demo with `print` inside the loop (it shows laziness), and the parallel list/set/dict comprehension cells.
- **Problems:**
  - `deleni_upravene` / `deleni_bezpecne` **return the string "Nelze dělit nulou!"** from a numeric function. That is a mixed-return-type anti-pattern. A better design returns `float('nan')`/`None`, or lets the exception propagate.
  - The section titled "Vlastní výjimky (`raise`)" only raises built-in `ValueError`. **No custom exception class is shown here, nor later in 04b.**
  - Missing: exception hierarchy (`Exception` vs. `BaseException`), re-raise / `raise ... from`, `assert`, `warnings` (numerics: `RuntimeWarning`), 3.11+ `ExceptionGroup`/`add_note`, and the bare `except:` pitfall shown in code.
  - Iterators: `print(iterator.__iter__())` (iterator returns itself) is unexplained. No `itertools`, no `yield from`.
  - No **infinite generator** example. Mathematically natural examples would be Fibonacci, Newton iterates, or partial sums of a series, and 03_ukoly asks for Fibonacci anyway.
  - Comprehensions: no nested comprehension (matrix / flattening), no `sum(x**2 for x in ...)`.

### 03c_magics_retezce_soubory.ipynb (48 cells: 12 md / 36 code)
- **Topics:** IPython magics (`%magic`, `%lsmagic`, `!`, `!!`, `%cd`, `%pwd`, `%%writefile`, `%ll`, `%less`, `%run`, `%who`, `%time`, `%%timeit`, `%%prun`), string operations and methods, `.format()`, f-strings with format specs and `=`, table alignment, files (`open`, read, iterate lines, `with`, context-manager mention, writing a CSV). Depth: **solid**, a broad catalogue.
- **Valuable:** the f-string table with alignment (cell 34), `%%writefile` + `%run` (a first glimpse of modules), and `with` for files. `%time`/`%timeit` early is good for a computing course.
- **Problems:**
  - **Unix-only commands** (`!mkdir -p`, `!!ls`, `%ll`, `%less`, `%rm -rf test`) fail or behave differently on native Windows. They are fine in Codespaces, but the notebook does not say so.
  - `%cd test` changes the kernel CWD for the rest of the session. Re-running cells nests directories or deletes the wrong `test`, and `%rm -rf` is destructive.
  - **`open()` without `encoding=`** on a file containing Czech diacritics (`máš`, `líbí`). On Windows before Python 3.15 the default is cp1250, so the result is mojibake or `UnicodeDecodeError`. Teach `encoding="utf-8"`.
  - `newline=""` in the CSV write is a `csv`-module idiom, used here without the `csv` module and without explanation.
  - Missing: `pathlib`, the `csv`/`json` modules, scientific format specs (`:e`, `:g`, `:.3e`, `_` thousands separators), and `str` vs. `bytes`/encoding.
  - `.format()` is taught before f-strings. Reverse the order or drop `.format()` to a single cell.
  - `najdi_prvocisla` (cell 14) is the full solution to 02_ukoly 1.4/4.
  - `%%timeit` times two different calls together, which is confusing.
  - `%%prun` overlaps with Week 11 profiling. That is fine as a teaser, but cross-reference it.
  - Mixing three unrelated topics (magics / strings / files) in one notebook weakens the structure.

### 03_ukoly.ipynb (60 cells, 26 tasks)
| # | Task | Diff. | Check | AI |
|---|---|---|---|---|
| 1.1 | lambda product | trivial | none | trivial |
| 1.2 | lambda even/odd via ternary | trivial | none | trivial |
| 1.3 | recursive lambda sum 1..n | easy | none | trivial; teaches an anti-pattern |
| 1.4 | enumerate letters of a string | trivial | none | trivial |
| 1.5 | first three items with `break` | trivial | none | trivial |
| 1.6 | for-else "Krátký seznam!" | easy | none | trivial; spec ambiguous for `len == 3` (with break-after-third, `else` won't fire for exactly 3 elements) |
| 1.7 | evens via `continue` | trivial | none | trivial |
| 1.8 | 5 iterable types, loop each | trivial | none | trivial |
| 1.9 | dict `.items()` | trivial | none | trivial |
| 1.10 | `zip` | trivial | none | trivial |
| 1.11 | savings: years to 1 000 000 Kč with 9 % interest + 1000/yr | easy-medium | none | trivial; slight spec ambiguity (deposit in year 1?). Only "applied" task of the week |
| 2.1 | Fibonacci generator (n terms) | easy | none | trivial |
| 2.2 | generator expr. of evens < 100 | trivial | none | trivial |
| 2.3 | primality via `all(n % d != 0 for d ...)` | easy | none | trivial; nice idiom |
| 3.1–3.2 | list comp 1..10, squares | trivial | none | trivial |
| 3.3 | primes ≤ 100 via comprehension | easy | none | trivial; **trap**: the range "od 1" and `all([])` make 1 "prime". Good discussion point if intended |
| 4.1 | `%%writefile factorial.py`, import, call | easy | none | trivial; creates `Week_03/factorial.py`, which is not in `.gitignore` |
| 4.2 | `%time/%timeit/%%time/%%timeit` loop vs. recursive factorial(200) | easy | none | AI can write it; **interpretation** still teaches |
| 5.1 | f-string table of factorials | trivial | none | trivial |
| 5.2 | palindrome | trivial | none | trivial |
| 5.3–5.5 | title-case, replace spaces, count "o", split | trivial | none | trivial |
| 6.1–6.4 | writefile, read, write, table of n, n², √n to a file | trivial–easy | none | trivial |

- **No task on exceptions** at all, although they are half of 03b.

### DU1.ipynb (23 cells; ~200 KB due to two embedded PNG figures)
- **Content:** three parts plus a bonus. (1) Heron/Babylonian square root `sqrt(a, n)` with derivation. (2) π via inscribed 6·2ⁿ-gons using the student's own sqrt (100 iterations), and how many sides are needed for error < 1e-6. (3) Newton's 1666 binomial-series method for π (integral of √(1−x²) on [0, ½]), with a full derivation and a recurrence `a_i`, and how many terms are needed for < 1e-6. Bonus: compare the costs (number of square roots), and a `decimal` demo with a 1000-digit π literal.
- **Quality:** this is the best material in weeks 1–4: genuinely mathematical, historical, with a clear derivation. I verified the formulas.
  - Polygon recurrences are correct. Reference answer: n = 10 (6144-gon), error 5.5e-7.
  - Series coefficients and the recurrence `a_i = a_{i-1}·(2i−3)/(2i)·¼` are correct. Reference answer: **6 terms** (error 4.8e-7).
  - The π literal is correct to 999 decimals (rounded).
- **Errors / issues:**
  - **Factual error, cell 13:** "pravoúhlého trojúhelníku s odvěsnami 1 a ½". The legs are **½ and √3/2**; 1 is the hypotenuse, as the figure itself shows. The area √3/8 stated is correct.
  - Bonus cell 21: the comment says "pi na 1000 míst", but it sets `getcontext().prec = 100` with the comment "počítáme s 100 desetinnými místy". `prec` is **significant digits**, not decimal places, and the bonus text says `prec = 1000`. Inconsistent.
  - Part 1 attributes the method loosely ("Archimedes"). It is usually called the Babylonian or Heron's method. A missed link: it *is* Newton's method for x² − a, which would be a nice connection to Week 8 `optimize`.
  - The answers are short scalars (n = 10, 6 terms), with no plots and no error-convergence analysis. Fine for week 3, but it could ask for a log-error table.
- **Checking:** manual, by looking at the public GitHub repo; there are no asserts.
- **AI solvability:** **trivial**. Every formula is given explicitly, so the task is pure transcription, and the "how many" questions are a 3-line loop. What still teaches: numerical reasoning (convergence rates, the cost per correct digit, why 100 vs. 1000 Heron iterations is overkill, float limits). Make those the graded part, e.g. "explain why the polygon error drops ~4× per doubling", or "derive the series yourself".
- **Bonus framing:** "+2 points, capped at 50 total" means bonuses only replace lost points. That is fine, but say it explicitly.

---

## 4. Week 04

### 04a_prostory_jmen.ipynb (24 cells: 10 md / 14 code)
- **Topics:** namespaces, LEGB, `globals()`/`locals()`/`builtins`, NameError, global/local/enclosing demos, `UnboundLocalError`, mutating a global list without `global`, the `global` keyword, `nonlocal`, shadowing across scopes, mutable default arguments, `__defaults__`. Depth: **solid**.
- **Valuable:** the `UnboundLocalError` explanation, "mutate vs. rebind" for globals (cells 12–15, which actually fix the confusion from 02a), the `__defaults__` inspection cell, and the numbered-print shadowing demo (cell 19). These are well-chosen, AI-resistant "predict the output" material.
- **Problems:**
  - The mutable-default section **omits the standard fix** (`def f(x=None): if x is None: x = []`). Cell 21 also adds a confusing `hodnoty = []` line at the end that does nothing.
  - **Closures are not shown as function factories** (returning an inner function, e.g. `make_polynomial(coeffs)` or `make_counter()`). This is the main *practical* reason for enclosing scopes, and it is used later (Numba/SciPy callbacks).
  - **Module namespaces / the import system** are not covered: `import x` vs. `from x import *`, `__name__ == "__main__"`, own `.py` modules. Despite the title "prostory jmen", modules only appear via `%%writefile` in 03c.
  - Comprehension scope (own scope since Py3) and class scope are not shown.
  - Two cells (5, 11) raise deliberately.

### 04b_tridy.ipynb (26 cells: 12 md / 14 code)
- **Topics:** `class`, `__init__`/`self`, attributes and methods, `_`/`__` conventions, `property` with setter, dunders (`__getattr__`/`__setattr__`, `__str__`/`__repr__`, `__format__`, `__dict__`, `__call__`, `__doc__`, `__getitem__`/`__setitem__`), operator overloading and `NotImplemented`/`__radd__` dispatch, a `KomplexniCislo` example, inheritance (Clovek/Elektrikar/Zakaznik), `@dataclass(order=True)`, and a list of "other topics" not covered. Depth: **solid** on dunders, **superficial** on OOP design.
- **Valuable:** the `Kruh` property with a setter that recomputes the radius (nice numeric example), the `__add__`/`__radd__` dispatch demo, and `KomplexniCislo` as an operator-overloading template. The elektrikář dialogue is charming and memorable, but non-scientific.
- **Problems / errors:**
  - Cell 10 (`__format__`): `print(f"{bod = }")` prints the **default repr** (`<__main__.Bod3D object at 0x…>`), not `__format__`, because `=` without a spec uses `repr` (verified). Only `f"{bod = :}"` calls `__format__`. This is unexplained and confusing. Also, `__format__` should raise on an unknown spec instead of silently ignoring it.
  - Classes `A`/`B`: `__add__` returns `self`, which is semantically odd. It is OK as a dispatch trace, but say so.
  - `KomplexniCislo` re-implements the built-in `complex`, yet ignores the lesson of the previous cell: no `NotImplemented`/`__radd__`, no mixing with `int`/`float`, no `__eq__`, no `__abs__`/`__neg__`.
  - `super().__init__` is described but **never shown in code**: no subclass in the notebook defines `__init__`.
  - Missing, and useful for scientists:
    - class vs. instance attributes (and the mutable class-attribute pitfall, a nice link to 04a);
    - `@classmethod` (alternative constructors such as `Zlomek.from_float`) and `@staticmethod`;
    - `__eq__`/`__hash__`, `__len__`, `__iter__`, `__contains__` (links the iterator protocol from 03b);
    - `__matmul__`, `__neg__`, `__abs__` (lead-in to NumPy);
    - custom exception classes (promised in 03b);
    - `functools.total_ordering` (relevant to the Zlomek task);
    - ABC/`Protocol`.
  - Dataclass: `field(default_factory=list)` (the direct fix for the mutable-default issue in 04a), `frozen=True` and `slots=True` are not shown. Type annotations appear without type hints having been taught (they come in week 10).
  - Name mangling `__x` is mentioned but not demonstrated.

### 04_ukoly.ipynb (31 cells, 14 tasks)
| # | Task | Diff. | Check | AI |
|---|---|---|---|---|
| 1.1–1.8 | "Predict output / error, then run" on `global`, local shadowing, `nonlocal`, global inside nested, parameter rebinding, enclosing read, `x += 1` → UnboundLocalError | easy-medium | self-check by running | trivial for AI, but **the best AI-resistant format** if done *before* running, in class or as a quiz |
| 1.9 | `nonlocal x` where the enclosing function declared `global x` | medium (trick) | run | trivial for AI. It is a **SyntaxError at compile time**, so *nothing* in the cell prints, including the first `print(x)`. Worth an explicit remark |
| 1.10 | prime finder with a cache stored in a mutable default argument; return a copy | medium | none | trivial. Teaches *exploiting* a pitfall. Contrast with `functools.cache`, a closure, or a class attribute |
| 2.1 | print an object's class name via `__class__.__name__` | trivial | none | trivial |
| 2.2 | class with `__call__` replicating the cached prime finder | easy-medium | none | trivial |
| 2.3 | `__getitem__` with `int` and `slice` (via `isinstance`, `slice.start/stop/step`) | medium | none | trivial; good concept (lazy sequence). `slice.indices()` is not hinted |
| 2.4 | `Zlomek` class: arithmetic, `gcd` simplification, str/repr, `to_float`, comparisons | medium | none | trivial. **Could be self-checked against `fractions.Fraction`** (property tests). Spec misses zero denominator and sign normalisation |

### DU2.ipynb (10 cells)
- **Content:** a symbolic differentiator via an expression tree. `Operator` → `BinaryOperator` (`Addition`, `Multiplication`) and `UnaryOperator` (`sin`, `cos`, `exp`, `ln`, `frc` = 1/x, `identity`, `cst`, `mocnina`). It has a `diff()` method, `__str__`, and operator overloading (`+`, `-`, `*`). A skeleton with TODOs is provided, plus three test expressions with the instructor's expected printed output. Bonus: `simplify()` and `__radd__`/`__rmul__` for numbers.
- **Quality:** excellent concept for applied maths. It combines recursion, polymorphism, operator overloading and the chain/product rules, and it is a natural precursor to SymPy (week 9). The expected outputs make a usable self-check.
- **Problems:**
  - **Spec vs. skeleton inconsistent.**
    - The text puts `__add__`/`__sub__`/`__mul__` on Binary/UnaryOperator; the skeleton puts them on `Operator`, which is better.
    - The text says `Operator` has only `__init__`/`__str__`/`__repr__`, but the skeleton adds `diff`.
    - The TODO says Addition should print "(levy)+(pravy)", while the expected output prints `a + b` without parentheses and Multiplication with them.
  - Design smells:
    - `cst` and `identity` subclass `UnaryOperator` but have no argument and skip `super().__init__`, which violates Liskov substitution.
    - `Operator.diff` returns `None` silently; it should raise `NotImplementedError`.
    - Lowercase class names (`sin`, `cst`) are intentional so the default `__str__` prints them, but they break PEP 8.
    - Naming is mixed Czech and English (`mocnina`, `frc` vs. `Addition`).
  - No **numeric evaluation** (`__call__(x)` / `evaluate`). With it, students could verify `diff()` against a finite difference, which is a far stronger, AI-era-proof check than string matching.
  - Kernel metadata is "usr 3.12.4".
- **Checking:** manual. The expected strings are format-specific, so any parenthesisation difference "fails" visually.
- **AI solvability:** **trivial**. It is a classic textbook exercise, and with the skeleton an assistant completes it in one shot. What still teaches: extending the design (adding `Division`, `simplify`, evaluation, a numerical derivative check, a comparison with SymPy), and an **oral defence** ("add `tan` now", "why does `frc.diff` need the chain rule").

---

## 5. Overall assessment of weeks 1–4

### 5.1 Pedagogical line
Week 1 covers tooling (git, VS Code, Jupyter) and a hello world. Week 2 covers core language (types, containers, references, operators, functions, `if`/`for`, debugger). Week 3 covers more control flow (lambda, `while`, `match`), exceptions, generators, comprehensions, magics, strings and files. Week 4 covers scopes and OOP. The arc is a conventional "Python from zero" sequence, and it is three weeks of general-purpose Python before any scientific content (NumPy starts in week 5). Only DU1, DU2 and two small examples (`Kruh`, `KomplexniCislo`) are mathematical.

### 5.2 Ordering problems
- `while` is needed in week 2 (02_ukoly primes, GCD debug task) but taught in week 3.
- `if` is used in recursion before it is introduced (02c).
- A dataclass is used in 03a before classes (04b).
- The iterator protocol (`__iter__`/`__next__`, 03b) and context managers (`__enter__`/`__exit__`, 03c) are explained via dunders before classes exist.
- `lambda` is announced in 02c and taught in 03a.
- Type annotations appear in dataclasses (03a, 04b) but type hints are taught only in week 10.

### 5.3 Gaps (most important first, for applied-math students)
1. **Floating-point arithmetic and numerical error**: IEEE 754, epsilon, cancellation, `inf`/`nan`, `isclose`, int vs. float vs. `Fraction`/`Decimal`. This is the single most relevant missing topic, and it is exactly where AI-written code silently goes wrong.
2. **Testing/verification early**: `assert`, simple property checks, comparing against a reference (`math.sqrt`, `fractions.Fraction`, finite differences). Today this waits for week 10. In the AI era, "how do I know this code is right" belongs in week 2–3.
3. **Modules and imports** (own `.py` files, `__name__ == "__main__"`, `import` vs. `from … import *`) and `pathlib`/`encoding`.
4. Function signatures: keyword arguments, `*args`/`**kwargs`, keyword-only, the `None`-sentinel default.
5. Reading tracebacks; `breakpoint()`/`%debug`; `pdb`.
6. Useful stdlib for numerics: `math`/`cmath`, `itertools`, `functools` (`cache`, `reduce`, `partial`), `collections` (`Counter`, `defaultdict`), `sorted(key=...)`.
7. Operator precedence (promised in the README), `@`, chained comparisons, `//` and `%` semantics.
8. OOP for scientists: class methods, `__eq__`/`__hash__`, `__iter__`/`__len__`, `__matmul__`, custom exceptions, `functools.total_ordering`, dataclass `field`/`frozen`.
9. Week 1: how to keep a fork/clone in sync with course updates; notebooks in git (nbstripout/nbdime); **how to use AI assistants in VS Code and the course policy**.

### 5.4 Overlaps / redundancy
- `for` loop: 02c and 03a.
- Max-of-three: ×4 in 02c.
- Primes: 02_ukoly, 03c (solution), 03_ukoly ×2, 04_ukoly ×3.
- Factorial: 02_ukoly ×2, 03a, 03_ukoly 4.1–5.1.
- Dataclass: 03a and 04b.
- venv: 01b, 10d, 11a.
- `%prun`/`%timeit`: 03c and Week 11.
- 01d vs. 02a/02c: variables and functions introduced twice.
- 01b vs. 01c: both "tools" notebooks.

### 5.5 Correctness issues to fix (consolidated)
| Where | Issue |
|---|---|
| 02b §1.3 | `+=` documented as `x = x + y`. Wrong for mutable types (in-place `__iadd__`). |
| 02b §1.1 | `*` listed as a unary operator (it's unpacking syntax). |
| 02a §3 | "`set {}`": `{}` is an empty dict. |
| 02a §3.4/3.5 | "neměnné hodnoty" should be **hashable**. |
| 02a §2.3 | `id` demo shows rebinding, not immutability. |
| 02_ukoly 21–22 | `id` of equal small ints/strings relies on CPython interning; misleading. |
| 02c cells 14–15 | Max-of-three fails with ties (`NameError`). |
| 01d §2.2 | Format shortcut is Linux-only. 01d cell 11: string-literal backslash continuation is a poor example. |
| 03b | Returning error strings from numeric functions; "Vlastní výjimky" with no custom class. |
| 03a | Lambdas assigned to names (E731); `map`/`filter`/`sorted` promised, not shown. |
| 03c | `open()` without `encoding="utf-8"` on Czech text (breaks on Windows < 3.15); Unix-only magics; `%cd` + `%rm -rf` fragility. |
| 04b cell 10 | `f"{bod = }"` uses repr, not `__format__`; unexplained. |
| 04a §1.6 | Mutable-default pitfall without the `None` fix. |
| DU1 cell 13 | Triangle legs are ½ and √3/2, not "1 a ½". |
| DU1 cell 21 | `prec=100` vs. "1000 míst" vs. "desetinná místa" (prec = significant digits). |
| DU2 | Spec/skeleton/expected-output inconsistencies; `cst`/`identity` ignore the base `__init__`; `diff` default returns `None`. |
| DU boilerplate | "Bard" is outdated; the deadline sentence is garbled ("Kontrola probíhá vždy den (nejpozději v 6:00 …) před následujícím cvičením"). |

### 5.6 Keep / rework / drop

**Keep (core, high value, largely AI-proof when used well)**
- 01a git (GUI + CLI) and the 01_ukoly git tasks, especially the merge conflict.
- 02a references/aliasing/copy/deepcopy and slicing sequence.
- 02d plus the 02_ukoly §2 debugger tasks (conditional breakpoint, logpoint). Expand them.
- 03b generators (laziness demo) and comprehensions.
- 03c f-string formatting and `with`; `%time`/`%timeit` as an early "measure, don't guess" habit.
- 04a LEGB, UnboundLocalError, mutate-vs-rebind, `__defaults__`.
- 04_ukoly 1.1–1.9 "predict the output" tasks. Turn them into an in-class or quiz format; they are the most AI-resilient exercises in scope.
- 04b property (`Kruh`), the `__radd__` dispatch demo, and dataclass.
- **DU1** (π history: Heron → polygons → Newton series) and **DU2** (symbolic differentiation tree). Both are excellent applied-math projects. Keep the ideas, but change what is graded.

**Rework**
- Merge 01b + 01c (+ README quickstart) into one "Setup & tools" notebook. Add Codespaces, the AI-assistant setup in VS Code, the course AI policy, and repo-sync/notebook-in-git hygiene.
- Week 2: compress the type/operator catalogue (cells that just list operators). Students can look these up, or ask an AI. Spend the time instead on a new **floating-point/numerics** notebook, and on `while` (move it from 03a), `*args`/`**kwargs`, and the `None` default.
- 02b: add precedence, `@`, chained comparisons, floor-division semantics, and the correct `+=` semantics.
- 03a: demonstrate `sorted(key=lambda …)`/`map`/`filter`; drop the recursive lambda; add `match` destructuring on tuples/dicts.
- 03b: add custom exception classes (after OOP, or move them to 04b), `raise … from`, `assert`, `warnings`; use a numeric example instead of returning strings.
- 03c: split it into "IPython/Jupyter tools" and "strings & files". Use `pathlib` and `encoding="utf-8"`, the `csv`/`json` modules, and scientific format specs. Make the shell commands cross-platform, or state that they assume Codespaces/Linux.
- 04a: add closures as function factories, and modules/imports.
- 04b: replace or add numeric examples (Vector2D/Polynomial/Interval, or dual numbers, which tie in with DU2). Add classmethod/staticmethod, `__eq__`/`__hash__`, `__iter__`, `__matmul__`, `super()` in code, `field(default_factory=...)`, and explain `f"{x = }"`.
- 02_ukoly 1.1: collapse the 28 micro-tasks into ~5 "predict, then verify" items plus a couple of small numeric problems.
- Introduce **self-checking cells** (`assert` against a reference) in every `XX_ukoly`. Examples: Zlomek vs. `fractions.Fraction`, primes vs. a known list, sqrt vs. `math.sqrt`.
- DU1: grade the *analysis*, not the transcription. Examples: an error table and log-plot (or a printed convergence rate), "explain the ~4× error reduction per doubling", "how many correct digits per sqrt call". Fix the triangle statement and the `decimal` comment.
- DU2: fix the spec inconsistencies, and add `evaluate(x)` with a finite-difference check (and later a SymPy comparison in week 9). Require a short oral or in-class extension ("add `tan`/`Division` live").

**Drop or demote**
- 01d duplicate material (fold its unique parts, the formatter demo and help/dir, into 02a).
- Repetitive max-of-three variants (keep one, mention `max`).
- `%magic` / `%lsmagic` dumps and the `!!ls`/`%ll`/`%less` trivia.
- The recursive-lambda exercise (03_ukoly 1.3).
- The `.format()` subsection (one cell is enough).
- The `id()`-of-literals tasks (02_ukoly 21–22), or reframe them as "this is an implementation detail".

---

## 6. Homework system and infrastructure notes

### Homework system (DU vs. ukoly)
- **Two tiers.** `XX_ukoly` are ungraded practice: no checks, no solutions, no submission. `DU1–DU5` are graded at 10 points each, +2 bonus each, capped at 50 total. Five DUs fall in weeks 3, 4, 6, 7 and 8. Weeks 9–13 have no graded homework.
- **Two DUs in two consecutive weeks** (DU1 week 3, DU2 week 4), each with a one-week deadline. DU2 is substantially harder than DU1.
- **Submission:** students push to a **public** GitHub repo `vvp-DU`, and the instructor inspects the repo state at "6:00 the day before the next exercise".
  - Public repos let anyone copy finished solutions from classmates. Together with AI, this makes the written artifact almost worthless as evidence of competence.
  - The deadline sentence is garbled and relative ("den před následujícím cvičením"). Absolute dates are on LMS only.
  - The instructions say the notebook must be fully runnable with outputs kept, but nothing verifies this automatically.
- **No automated grading.** No asserts, tests, CI or GitHub Classroom. The AI policy ("you may use AI but must understand; otherwise 0 b") depends on an oral check whose procedure, sampling and timing are not described.
- **Recommendations:**
  - Use GitHub Classroom with private repos and autograding: hidden `pytest` tests, plus a notebook-runs check (nbmake).
  - Shift the grade weight to in-class or oral defence and live extension tasks.
  - Keep `XX_ukoly` ungraded, but add `assert` self-checks.
  - Make the AI policy concrete: what is allowed, plus a required short "how I verified this" note per DU.
  - Update "Bard".

### Infrastructure
- **README.md:** accurate syllabus that matches folder contents. It still says "LS 25/26", and the course will need the LS 26/27 header. The badge points to `ref=master` (check that the branch is still `master`).
- **.devcontainer:**
  - `python:3.14-slim` plus a heavy apt layer (full texlive, ffmpeg, openmpi, graphviz) gives a slow first Codespace build. Consider a prebuilt image or Codespaces prebuilds.
  - The single requirements file is misleadingly named `requirements-week11.txt` even though it serves the whole course. It is **unpinned** (29 packages), so semesters are not reproducible, and with Python 3.14 numba/scalene wheels may lag.
  - `setup-venv.sh` runs on both create and update. That is fine.
  - No Copilot/AI extension is listed, which is a decision point for the AI rework.
- **.vscode/settings.json:**
  - It contains personal preferences pushed to all students: forced theme `Default Dark Modern`, font `FiraCode Nerd Font Mono` (not installed in the container), `formatOnType`/`formatOnPaste`/`formatOnSave` with `autopep8 --aggressive`, and `files.autoSave`.
  - Aggressive auto-format can silently rewrite student code. That is confusing in week 1 and interacts badly with the "broken formatting" demo in 01d, which formats itself on save.
  - The line length is inconsistent: flake8 uses 200 and autopep8 uses 120.
  - `editor.inlineSuggest.enabled: true` is effectively an AI-on default.
  - `python.analysis.typeCheckingMode: off`.
  - The current ecosystem default would be Ruff (lint + format) instead of flake8 + autopep8.
- **.gitignore:**
  - It is largely **stale**: entries for the old folder scheme `Week_3`, `Week_4`, `Week_7` and `texts_source/`, `Leftovers/`, with specific `.pyc` paths instead of a generic `__pycache__/`.
  - It lists `.gitignore` itself three times (lines 40, 41, 152). The file is still tracked, so this is harmless but odd.
  - The committed version lacks `.venv/`, even though the devcontainer creates `.venv` in the repo root. The working tree currently has an **uncommitted** addition of `.venv/`.
  - Also missing: `.ipynb_checkpoints/` and files produced by the exercises (e.g. `Week_03/factorial.py`, `Week_03/test/`).
  - Recommend replacing it with a standard Python template plus a short course-specific list.
- **No CI** that executes notebooks. Adding nbmake in GitHub Actions, with `raises-exception` tags on the intentional-error cells, would catch regressions such as the ones listed in §5.5 when the material is reworked.
