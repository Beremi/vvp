# Week 10 — Inženýrství kódu: testy, typy, prostředí, práce s agentem (+ Project released)

**Work package:** WP6. **AI mode:** 🤝 → 🤖 (the lab's §6 is the first agentic task).
**Prerequisites:** W3 (pytest as a user, modules), W4 (classes), W8 (verification toolkit), W9. **Lecture:** 10a (35 min), 10b (20 min), 10c (15 min), 10d (20 min). **Lab:** `10_cviceni.ipynb`. **Homework:** **Project released** (`projekt/zadani.md`); DU4 due Sunday; DU5 in progress.

## Learning goals
- Write pytest tests: `assert`, `pytest.approx`, `np.testing.assert_allclose` with justified tolerances, `pytest.raises(match=)`, `parametrize`, fixtures, `conftest.py`, `tests/` layout; numerical test types (analytic, convergence order, invariants/properties, reference library, regression); `hypothesis` property tests; coverage; mutation testing by hand; recognise test smells (assert-free, behaviour-copying, shape-only, loosened tolerances, order-dependent).
- Use type hints that matter for numerics (`float | None`, `Sequence`, `Callable`, `NDArray[np.float64]`, `Self`, PEP 695 generics, `Protocol`) and **run** mypy/pyright; write NumPy-style docstrings; use ruff (lint+format) and pre-commit; apply habits (naming, DRY verified by tests, KISS, magic numbers, specific exceptions, logging, notebook→module discipline).
- Manage environments and packages with `uv` (`init/add/sync/run/lock/build`), `pyproject.toml`, src layout, editable install, lock files, GitHub Actions CI; know conda/pixi exist for compiled stacks.
- Run the agent protocol: context (AGENTS.md) → plan → small step → tests → diff → commit; use Copilot agent mode / CLI; keep the AI log; name the failure modes and stop conditions.

## Reuse / fix notes
- `10a`: keep the typing core (updated for 3.14), add `collections.abc`, `Callable`, `Self`, PEP 695, `Protocol`; drop `Annotated` metadata; **run a checker in the notebook**.
- `10b`: keep before/after pairs; **fix** the NumPy docstring (English headers), the DRY example that changed behaviour (make it behaviour-preserving and test it), the KISS `abs` example; add ruff/pre-commit, magic numbers, logging, specific exceptions, review checklist.
- `10c`: pytest-first; **fix** bare `Exception`/exact float `==`/Python-2 relics; add approx/allclose/parametrize/fixtures/hypothesis/coverage/CI/numerical tests; replace `mujbalik` (uninstallable, buggy, order-dependent tests) with **`numkit`**, a small numerical package — its old tests are reused as the **anti-pattern exhibit**.
- `10d`+`11a` (venv) → one `uv` lecture; `10e` (`setup.py`) → `pyproject.toml`/`uv build`; `10f` Sphinx → dropped (docstrings + README + a one-line pointer to `pdoc`/MkDocs; no destructive `rm -rf` cells).
- `10_ukoly`: keep `statistiky.py` (sharpened: population variance stated; `None` vs raise discussed; mutants), typing tasks now **checked by mypy**, refactoring tasks require tests proving behaviour preserved.

---

## Running example: `Week_10/numkit/` (installable package; also the project template)

```
numkit/
├── pyproject.toml          # [project] name="numkit", hatchling, deps numpy, scipy; [tool.ruff], [tool.pytest.ini_options], [tool.mypy]
├── README.md               # spec of the API + how to run tests
├── AGENTS.md               # the student-template version
├── src/numkit/__init__.py
├── src/numkit/quadrature.py    # trapezoid(f, a, b, n), simpson(f, a, b, n), gauss_legendre(f, a, b, n); cumulative_trapezoid to be added in the lab
├── src/numkit/odesolve.py      # euler_step, rk4_step, integrate_fixed (from W8)
├── src/numkit/rootfind.py      # bisect(f, a, b, tol, max_iter) raising ConvergenceError; newton(f, df, x0, …)
└── tests/{conftest.py, test_quadrature.py, test_odesolve.py, test_rootfind.py}
```
All functions typed and documented (NumPy style, Czech text). Tests demonstrate every test type below. CI workflow identical to the student template's.

## `10a_testovani_pytest.ipynb` — „Testování numerického kódu s pytest“ (~44 cells; runs `pytest` on `numkit/`)

1. **Proč testy jsou specifikace** — in the AI era tests are the contract an agent is held to; the loop red → green → refactor; what a test can and cannot prove.
2. **pytest základy** — file/func naming, `assert` with introspection (show the failure diff), `pytest -q/-x/-k/-v`, `pytest.approx(0.3)` vs `==` (🔮 `0.1 + 0.2 == pytest.approx(0.3)`), `np.testing.assert_allclose(actual, desired, rtol, atol)` (and the asymmetry), `pytest.raises(ValueError, match="musí být")` (🪤 the old tests used bare `Exception` → a typo-`TypeError` would pass), `@pytest.mark.parametrize("n, expected", [...])`, fixtures (`@pytest.fixture` returning a matrix; `tmp_path`), `conftest.py`, `tests/` layout, `pytest.mark.slow` + `-m "not slow"`.
3. **Typy numerických testů** (each shown on `numkit`): (a) analytic value (`simpson(sin, 0, π, 10) ≈ 2`), (b) **convergence order** (`observed_order ≥ 3.8` for Simpson), (c) exactness classes (Gauss n=3 exact for degree 5), (d) invariants/properties (linearity `∫(f+g) = ∫f + ∫g`, symmetry, `bisect` result bracketed), (e) reference library (`scipy.integrate.quad` with its own tolerance), (f) regression (a stored value with a comment on provenance), (g) error paths (`ConvergenceError` raised with the right attributes), (h) shapes/dtypes at boundaries.
4. **Property-based testy (`hypothesis`)** — `@given(st.floats(min_value=1e-6, max_value=1e6))` for `sqrt(x)**2 ≈ x`; `hypothesis.extra.numpy.arrays` for `sort` invariants or `trapezoid` linearity; `@settings(max_examples=200, deadline=None)`; shrinking shown on a planted bug.
5. **Pokrytí a mutace** — `pytest --cov=numkit` (if `pytest-cov` added; else skip) → coverage ≠ quality; **mutation test by hand**: change `h/3` to `h/2` in Simpson — does a test fail? (the lab automates this with `mutants/`).
6. 🪤 **Testy, které nic netestují** — the old `mujbalik` test file as exhibit: module-level shared state, order dependence, two assert-free tests, bare `Exception`, exact float equality; plus AI patterns: tests that encode current (buggy) behaviour, shape-only asserts, loosened `rtol=0.5`. Rule for the project: **the agent does not write or edit tests**; if the student lets it draft tests, they must rewrite the oracle.
7. **Testy a notebooky** — logic in modules, notebooks call; `nbmake` for "notebook runs" (one line).
8. Shrnutí / Ověř se.

## `10b_typy_a_kvalita.ipynb` — „Typy, docstringy, ruff a návyky“ (~34 cells; runs `mypy` and `ruff` via `!{sys.executable} -m …` on files in `tmp/`)

1. **Type hints, které se vyplatí** — builtins, `list[float]`, `X | None`, `collections.abc.Sequence/Iterable/Mapping/Callable[[float], float]`, `numpy.typing.NDArray[np.float64]` (no shape typing; `jaxtyping` mention), `TypeVar` + PEP 695 `def first[T](xs: Sequence[T]) -> T`, `Self` (for `Ratio.__add__`), `Literal["RK45", "BDF"]`, `Protocol` (a `Stepper` protocol), `@dataclass` as typed record, `TypedDict` skip. Run **`mypy`** on a `%%writefile tmp/typed.py` with 3 planted errors (float for int, wrong array dtype, missing return) and show the report; note pyright/Pylance in VS Code shows the same inline ("basic" mode is on in the repo settings).
2. **Docstringy** — NumPy style with **English headers** (`Parameters`, `Returns`, `Raises`, `Examples`) and Czech text; one full example on `simpson`; `doctest` one line; docs tools pointer (`pdoc`, MkDocs) — no Sphinx lecture.
3. **ruff** — `ruff check` (E/F/I/B/NPY/UP rules; `NPY002` flags legacy random!), `ruff format`, `--fix`, the config in `pyproject.toml`, `# noqa` sparingly; **pre-commit** (`.pre-commit-config.yaml`: ruff, ruff-format, nbstripout) — install and run once; VS Code integration (format on save for `.py`).
4. **Návyky** — naming; DRY with a behaviour-preserving refactor **verified by a test** (fix the old BMI example: same output); KISS (`abs(x) + abs(y)`; flatten nesting; early return); magic numbers → named constants; specific exceptions, never bare `except`; `logging` vs `print` (one cell: `logging.basicConfig(level=INFO)`); reproducibility (seeds, versions in the README); notebook → module discipline; **reviewing code you didn't write** (`docs/review_checklist.md`: scope, correctness, numerics, tests, API currency, side effects).
5. Shrnutí / Ověř se.

## `10c_prostredi_a_balicky.ipynb` — „Prostředí a balíčky s `uv`“ (~26 cells; shell cells in `tmp/`; network needed for `uv add` — tag those `skip-execution` and show captured output)

1. **Co je virtuální prostředí** — interpreter + site-packages; `python -m venv` and activation shown once (`which python`); `python -m pip` vs `pip`; why one env per project.
2. **`uv`** — `uv init demo`, `uv add numpy scipy`, `uv add --dev pytest ruff`, `uv sync`, `uv run pytest`, `uv lock` and the lock file (exact versions + hashes), `uv python install 3.14`, `uv pip install -e .`; how the course repo and the student template use it (`setup.sh`); `requirements.txt` export for others.
3. **`pyproject.toml`** — `[project]` (name, version, requires-python, dependencies, optional-dependencies), `[build-system]` (hatchling), `[tool.*]` sections; src layout and why (the old demo package was not importable from its own tests — 🪤); `uv build` → `dist/*.whl`; installing the wheel in a throwaway env (`uv venv tmp/x && uv pip install --python tmp/x dist/*.whl`) and running tests there; entry points one line; TestPyPI mention — do **not** upload course packages.
4. **CI** — `.github/workflows/tests.yml` of the student template line by line (checkout, `astral-sh/setup-uv`, `uv sync --frozen`, `uv run pytest -q`); reading a red run; badges; `uv run ruff check` in CI.
5. **Conda/pixi** — one cell: when (MPI/CUDA/compilers), not in this course.
6. Shrnutí / Ověř se.

## `10d_prace_s_agentem.ipynb` — „Práce s agentem: plán, malé kroky, testy, diff“ (~30 cells; mostly markdown + captured transcript)

1. **Co agent dělá** — reads context, plans, edits files, runs commands, iterates; Copilot agent mode in VS Code (Chat → Agent; `#file`/`#codebase` context; Keep/Undo per file; "ask for a plan first" prompt), Copilot CLI (`copilot`, `/login`, `/plan`-style prompting), quota awareness (credits; completions and chat are cheap, agents are not).
2. **Protokol** (`docs/ai_tahak.md`): (1) context first — `AGENTS.md` (versions, conventions, how to test), the prompt names files, shapes, dtypes, constraints, an example/analytic check; (2) ask for a **plan**, review method & scope; (3) small steps with `git commit` checkpoints, one function/test at a time; (4) **verification loop**: "run `pytest -q`; if it fails show me the failure, do not change the tests"; (5) adversarial review in a fresh session: "find three ways this could be numerically wrong", "which APIs are deprecated in NumPy 2.4/SciPy 1.18"; never "is this correct?"; (6) stop conditions: two failed iterations → read it yourself, write an MRE.
3. **`AGENTS.md`** — anatomy of the course file; the student-template file; what to add for your project (API spec, how to run tests, forbidden actions); `CLAUDE.md`/`copilot-instructions.md` pointers.
4. **Git jako záchranná síť** — branch per task, `git diff` reading (hunks; look for scope creep and changed tests), `git restore`, `git stash`, `git log -p -- tests/`.
5. **Katalog selhání** (each with a one-line example and the detection): scope creep, sycophancy, outdated API, test gaming (loosened tolerance, skipped test, `xfail`), over-engineering, hidden notebook state (agent edits cells without re-running), package hallucination (`uv add` of a non-existent package → slopsquatting), "fix it" loops, confident wrong explanations, performance cargo-cult (`@njit` on vectorised code).
6. **Zachycená relace** (captured transcript, ≈ 60 lines, labelled as captured): task "add `cumulative_trapezoid` to numkit" with tests written by the student first; the agent's plan; the first attempt fails `test_cumulative_matches_scipy` (off-by-one: result length n−1); the diff; the fix; `git diff` review; commit; AI_LOG row. Teacher live-demo plan: run the same task live; whatever the agent does, the tests decide (§7.9 rule).
7. **AI log** — the template, a good vs a useless entry.
8. Shrnutí.

---

## `10_cviceni.ipynb` — „Cvičení 10: testy, typy, nástroje, agent“

Supporting files: `Week_10/statistiky/{statistiky.py (buggy), README.md (spec), mutants/statistiky_m1.py … m4.py, check_mutants.py}`, `Week_10/messy/messy.py` (+ `test_messy.py`), `Week_10/numkit/`.

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Testy nejdřív: `statistiky` | Spec (README): `mean(xs)` (empty → `ValueError`), `median` (even length → average of middle two), `pvariance` (**population**, divide by n). Write `tests/test_statistiky.py` (≥ 8 tests incl. `approx`, `raises(match=)`, `parametrize`) **before** reading the code; run → 3 bugs (float index, sample variance, empty input); fix. | medium | 🚫 (tests) / 🤝 (fix) | `pytest -q` passes on the fixed module |
| 1.2 ⭐ Zabij mutanty | `check_mutants.py` runs your tests against `mutants/*.py` (m1: median returns upper middle; m2: variance ddof=1; m3: mean of empty returns 0; m4: median unsorted); your suite must fail on all four. | medium | 🚫 | script prints `4/4 mutantů zabito` |
| 2.1 ⭐ Numerické testy pro `numkit.simpson` | Add tests: analytic, `observed_order` ≥ 3.8, exactness for cubics, linearity property, `ValueError` for odd n. | medium | 🚫 | `pytest numkit -q` |
| 2.2 ⭐ `hypothesis` pro `bisect` | Property: for random continuous `f` with a sign change the result is bracketed and `|f(root)| < tol`. | medium | 🤝 | passes with 200 examples |
| 2.3 ➕ Regresní test | Store a reference value for `gauss_legendre(exp, 0, 1, 5)` with a provenance comment. | easy | 🤝 | passes |
| 3.1 ⭐ Typy + mypy | Annotate 5 given functions (incl. `Callable`, `NDArray`, `Self` on `Ratio`, a PEP 695 generic); `!mypy tmp/typed.py` must report 0 errors; then introduce a deliberate type error and show mypy catches it. | easy | 🤝 | cell checks mypy exit code 0 |
| 3.2 ⭐ ruff na nepořádek | `messy/messy.py`: run `ruff check`, fix all (incl. `NPY002` legacy random, unused imports, `B006` mutable default); `ruff format`; the given `test_messy.py` must still pass (behaviour preserved). | easy | 🤝 | ruff exit 0 and pytest passes |
| 3.3 ⭐ Refaktor s testem | Refactor the given nested-if / magic-number function (from the old H1/H4/H5 tasks) into clean code; the provided tests must pass before and after. | easy | 🤝 | pytest |
| 4.1 ⭐ `uv build` | Build `numkit`, install the wheel into `tmp/env` (`uv venv`), run its tests there. | easy | 🤝 | `pytest` passes in the fresh env (cell runs `tmp/env/bin/python -m pytest`) |
| 4.2 ➕ CI červená | In your `vvp-DU`, push a failing test on a branch; look at the red run; fix; green. Paste the link. | easy | 🤝 | none |
| 5.1 ⭐ `AGENTS.md` pro projekt | Write the `AGENTS.md` for your project topic (choose one from `projekt/temata.md`): environment, API spec draft, how to run tests, forbidden actions. | easy | 🤝 | teacher reads |
| 6.1 ⭐ 🤖 První agentní úkol | In your repo, with tests written **by you** first (3 tests: matches `scipy.integrate.cumulative_trapezoid`, length n, first element 0), let the agent add `cumulative_trapezoid` to a copy of `numkit`; follow the protocol (plan → step → tests → diff → commit); `AI_LOG.md`. | medium | 🤖 | tests pass; teacher reads the log and the diff |
| 6.2 ➕ Adversariální review | Fresh session: "find three ways `simpson` could be numerically wrong"; verify each claim; log. | easy | 🤖 | none |
| 7 🏆 Mutanti pro `numkit` | Write 3 mutants of `simpson` that your current tests do **not** catch; add tests that do. | hard | 🚫 | script |

Teacher notes: masters in `_solutions/Week_10/` (full test suites, fixed `statistiky.py`, cleaned `messy.py`). `check_mutants.py`: copies each mutant over `statistiky.py` in a temp dir, runs pytest, reports killed count.

---

## Project — „Numerický mini-balík“ (`projekt/zadani.md`, `projekt/temata.md`, `projekt/rubrika.md`; released W10; 🤖; due in the exam period; 40 b; effort ≈ 25–30 h)

**Deliverable:** a folder `projekt/` in the student's `vvp-DU` repo (or a separate private repo) containing an installable package (src layout, `pyproject.toml`, `uv.lock`), `tests/` (≥ 3 oracle types; not agent-written), `README.md` (spec: problem, API with shapes/dtypes/tolerances, how to run), `AGENTS.md`, `AI_LOG.md`, `report.ipynb` (verification evidence with convergence plots and observed orders, invariants, comparison with SciPy; performance evidence: profile before/after, one measured optimisation, scaling plot; honest limits), green CI, ruff/mypy clean, "Restart & Run All" works.

**Topics (`temata.md`; each with required oracles and a performance angle):**
- A. **Vedení tepla 1-D/2-D** — explicit & implicit (DU5 matrix) schemes; manufactured solution, order in h and δt, stability limit, mass conservation; performance: sparse vs dense, `splu` vs `cg`, Numba stencil.
- B. **Rodina ODR řešičů** — Euler, RK2/RK4, adaptive RK45 with error control; orders, stiff test problem, energy invariant on the pendulum; performance: Numba RHS, vectorised batches of initial conditions.
- C. **Kvadratura** — composite rules, Gauss–Legendre (via `roots_legendre`), adaptive Simpson; exactness classes, orders, non-smooth integrands; performance: vectorised evaluation, Numba.
- D. **N-částicová interakce** — pairwise forces (12e), Verlet integration; energy/momentum conservation, comparison with 2-body analytic orbit; performance: broadcasting vs Numba vs `cdist`, `prange`.
- E. **Spektrální Poissonův řešič** — FFT on a periodic domain; manufactured solution, spectral convergence; performance: `rfft2` vs dense solve, scaling in n.
- F. **Vlastní téma** — approved by the teacher by the end of W11 (must have an analytic/manufactured oracle and a measurable performance component).

**Timeline:** W10 choose topic + `AGENTS.md` + API draft; W11 lab: 10-min consultations, first tests written; W12: performance part after the lecture; W13 lab: pre-defence consultations; exam period: submission + 10-min defence (explain a random function; live modification; predict before running).

**Rubric:** curriculum §3.4. **Oral defence** can override downwards. The AI log must show plan requests, at least one rejected/corrected agent output and how verification was done.
