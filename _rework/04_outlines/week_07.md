# Week 07 — Matplotlib: vědecká grafika a první práce s AI (+ Checkpoint 2)

**Work package:** WP4. **AI mode:** 🤝 (first week; inline completions are switched **on** in this lecture; §1 of the lab is 🚫).
**Prerequisites:** W5–W6 (arrays, meshgrid, broadcasting), W3 (finite differences, f-strings, raw strings). **Lecture:** 07a (35 min), 07b (35 min), 07c (20 min). **Lab:** `07_cviceni.ipynb` (first 20 min = Checkpoint 2). **Homework:** DU3 in progress (due W8).

## Learning goals
- Build figures with the OO API (`Figure`/`Axes`/`Artist`), label them properly (units), choose scales (log-log convergence plots with reference slopes), ticks, legends, mathtext, `savefig`; keep global state clean (`rc_context`, styles); write figure-producing functions.
- Use layouts (`subplots` with sharing, `subplot_mosaic`, insets, twin axes) and the scientific plot types: `errorbar`, `scatter` with alpha, `hist` with density, `fill_between`, `step`, `bar`, polar, `quiver`/`streamplot`, `pcolormesh` vs `imshow` (`origin`, `extent`), `contour(f)` + `clabel`, `matshow`/`spy`, 3-D surface and parametric curve, a short `FuncAnimation`; choose colormaps (sequential/diverging/qualitative, perceptual, colour-blind safe; no `jet`).
- Specify a figure for an assistant, review the generated code with a checklist (labels, units, honest axes, colormap, deprecated API), compare outputs, critique misleading figures; keep the AI log.

## Reuse / fix notes
- `07a`: keep the object model, `Line2D`/`Text` returns, `savefig` variants, column-wise plotting; **OO API only** (pyplot shown once in a comparison cell); drop `add_axes` as the first example and platform fonts.
- `07b`: keep inset and `twinx`; replace `subplot2grid` with `subplot_mosaic`; add `sharex/sharey`, `layout="constrained"`, `suptitle`, `axes.flat`; fix the `rowspan` comment issue by dropping the cell.
- `07c`: keep the raw-string/mathtext demo; **fix** the log-scale example (positive data only; `nonpositive="clip"` note); **fix** the `plt.rc` global leak → `rc_context`; `legend(loc="upper left")` strings; drop `usetex` (no TeX in the image); add `plt.style.use`.
- `07d`: keep the line/marker showcase as a cheat-sheet cell; **fix** `'steps'` (drawstyle), smart quotes, `$x^2$` labels; `set_xticks(ticks, labels=)`; add `annotate` with arrows and `transform=ax.transAxes`; **add the missing colormap section**.
- `07e`: keep non-uniform grid imshow vs pcolormesh, contour+contourf+clabel; **fix** `imshow` without `origin`, arbitrary extent; no `import numpy.random as random`; no `jet`; add `errorbar`, `loglog`, `quiver/streamplot`, `matshow/spy`, `boxplot`.
- `07f`: **fix** `rcsetup.all_backends` (removed) → `matplotlib.backends.backend_registry.list_builtin()`; **fix** `Z = Z.T` (wrong); drop `Axes3D` import, `rstride` → `rcount`; add `view_init`, parametric 3-D curve, `FuncAnimation`; `%matplotlib widget` cell tagged `skip-execution` and placed last with a restore note.
- `07_ukoly`: fix the missing answer cells; keep Lissajous grid (named), twin axes, π-ticks, polar rose (negative r note), pcolormesh+contours, histogram, wireframe sin(r)/r (0/0 handled) — each now with a programmatic figure check; drop the nonsense axis labels.
- DU4 spirograph → lab task 5.1 (spelled "spirograf"); the old "prvočíselná spirála" (sunflower) is dropped.

---

## `07a_anatomie_grafu.ipynb` — „Anatomie grafu“ (~36 cells; runtime < 15 s; figures to `tmp/`)

1. **Objektový model** — `Figure` → `Axes` → artists (`Line2D`, `Text`, `Legend`); `fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")` as *the* idiom; `ax.plot` returns a list of `Line2D`; `ax.set_title` returns `Text`; one comparison cell "the same via `plt.plot`" with the sentence "pyplot drží globální stav; v kurzu používáme objekty".
2. **Základní graf** — `x = np.linspace(…)`; multiple series; `ax.set(xlabel="čas t [s]", ylabel="výchylka y [m]", title=…)`; `ax.legend()` with `label=`; `ax.grid(True, alpha=0.3)`; `ax.set_xlim/ylim`; `ax.axhline/axvline`; markers only for discrete data (⚠️ box).
3. **Měřítka** — `ax.set_yscale("log")`, `ax.semilogy`, `ax.loglog`; positive data only (`nonpositive="clip"` note; the old example plotted `x²−1` with negatives); **the convergence plot**: central-difference error vs h (W3 data recomputed here) on log-log with reference lines `C·h²` and `ε/h`; reading the slope = order; 🧮 box: "every numerical method in this course gets this plot".
4. **Popisky a matematika** — mathtext `r"$\frac{1}{2}\sigma^2$"`, raw strings (keep the `"\alpha"` vs `r"\alpha"` demo, with a 💥 for an invalid escape → actually a `SyntaxWarning`/`ValueError` depending on string — implementer: use `"\t"` vs `r"\t"` to show the difference safely), `ax.set_xticks(ticks, labels=[r"$0$", r"$\pi/2$", …])`, `ax.tick_params`, `ax.annotate("maximum", xy=(x, y), xytext=(…), arrowprops=dict(arrowstyle="->"))`, `ax.text(0.05, 0.95, "…", transform=ax.transAxes)`.
5. **Styl bez globálního stavu** — `with plt.rc_context({"lines.linewidth": 2, "font.size": 12}): …`; `plt.style.available`, `plt.style.use("seaborn-v0_8-whitegrid")` inside `rc_context`; ⚠️ the old notebook changed `plt.rc` globally and never reset it — 🪤 AI past: assistant code calling `plt.rcParams.update(...)` at the top of a function (side effect on every later figure); `mpl.rcdefaults()`.
6. **Uložení** — `fig.savefig(TMP / "graf.pdf", bbox_inches="tight")`, `dpi=200` for PNG, SVG for vector; `transparent`; `IPython.display.Image` to show a saved PNG; closing figures `plt.close(fig)` in loops; memory warning when > 20 figures open.
7. **Graf jako funkce** — `def plot_convergence(h, err, *, order=None, ax=None) -> Axes` pattern (create axes if `None`, return it); used for the rest of the course.
8. Shrnutí / Ověř se (`vvp.figcheck.check_figure` demo: run on a figure with and without labels).

## `07b_rozlozeni_a_typy_grafu.ipynb` — „Rozložení a typy grafů pro vědu“ (~48 cells; runtime < 40 s; animation cell ≤ 10 s)

1. **Rozložení** — `plt.subplots(2, 2, sharex=True, sharey="row", layout="constrained")`, iterate `axes.flat`, `fig.suptitle`; `plt.subplot_mosaic([["a", "a"], ["b", "c"]])` with `per_subplot_kw`; inset `ax.inset_axes([0.6, 0.6, 0.35, 0.35])` (keep the idea); `twinx` with coloured labels (keep); `fig.colorbar(mappable, ax=ax, label=…)`.
2. **Bodové a sloupcové** — `scatter(x, y, s=4, alpha=0.1)` with `N` growing (overplotting lesson), `c=` + colormap + colorbar; `bar` with `yerr`; `errorbar(x, y, yerr, fmt="o", capsize=3)` (measurement data; the DU4 fit); `hist(data, bins=40, density=True)` + analytic pdf overlay; `boxplot` one cell; `step`; `fill_between` as an uncertainty band (`mean ± std`).
3. **Pole a mřížky** — `X, Y = np.meshgrid(x, y)` (`indexing="xy"` → `Z.shape == (len(y), len(x))`); `pcolormesh(X, Y, Z, shading="auto")` + colorbar; `imshow(Z, origin="lower", extent=(x0, x1, y0, y1), aspect="auto")` — ⚠️ without `origin="lower"` the image is flipped (show side by side; the DU3 trap); non-uniform grid: `imshow` vs `pcolormesh` (keep); `contour` + `contourf` + `clabel` (keep); `ax.set_aspect("equal")`; `matshow(A)` and `spy(A_sparse)` for matrices (the Hilbert matrix and a banded matrix; preview W9); the rank-k image approximation from 06c as pictures now.
4. **Barevné mapy** — sequential (`viridis`, `cividis`), diverging (`RdBu_r` with `TwoSlopeNorm(vcenter=0)`), qualitative (`tab10`) — when which; perceptual uniformity; colour-blind safety (`cividis`); `LogNorm` for dynamic range; 🪤 AI past: `cmap="jet"` on a diverging field (misleading) **and** `plt.cm.get_cmap("viridis")` (removed in Matplotlib 3.9 → `matplotlib.colormaps["viridis"]`; 🕰️ box); discrete levels via `BoundaryNorm` one line.
5. **Vektorová pole** — `quiver(X, Y, U, V)` and `streamplot` for `y' = f(t, y)` direction field of `y' = y·(1 − y)` (logistic; W8 link); `ax.set_aspect("equal")`.
6. **Polární** — `plt.subplots(subplot_kw={"projection": "polar"})`, rose `r = 2 sin 3θ` (note negative r is reflected).
7. **3-D krátce** — `projection="3d"`, `plot_surface(X, Y, Z, cmap="viridis", rcount=50, ccount=50)` with **correct** `Z = f(X, Y)` (no `.T`), `plot_wireframe`, parametric helix `ax.plot(x, y, z)`, `ax.view_init(elev=30, azim=45)`, `scatter` 3-D; `backend_registry.list_builtin()` one line.
8. **Animace** — `FuncAnimation` of a travelling wave `sin(x − t)` (60 frames), displayed via `HTML(anim.to_jshtml())`; ⚠️ keep frames small; `anim.save("tmp/wave.gif", writer="pillow")` optional.
9. **Interaktivně** — last cell tagged `skip-execution`: `%matplotlib widget` + rotate a surface; note "restart the kernel to return to inline" (`%matplotlib inline`).
10. Shrnutí / Ověř se.

## `07c_grafy_s_AI.ipynb` — „Grafy s asistentem: zadej, zkontroluj, porovnej“ (~22 cells; short)

1. **Zapni doplňování** — how to toggle inline completions (status bar / settings); in 🤝 mode they are allowed; what they are good at (boilerplate) and bad at (deprecated kwargs, silent defaults).
2. **Šablona zadání grafu** (the spec template, also in `docs/ai_tahak.md`): *Data* (names, shapes, dtypes, units) · *Typ grafu* · *Osy* (labels, units, limits, scales) · *Série* (styles, legend) · *Velikost/uložení* · *Omezení* (OO API, `layout="constrained"`, no global rc changes, viridis, Matplotlib ≥ 3.11) · *Ověření* (what I will check). Worked example: the damped oscillator with envelope — the spec, then **captured** assistant code (in a 🪤-style box, labelled "zachyceno leden 2027"), then the review with `docs/checklist_grafu.md` (labels+units? honest axes? colormap? deprecated API — e.g. `get_cmap`, `tight_layout` instead of constrained, `plt.*` state?), then the fixed version.
3. **Porovnej tři výstupy** — method: same spec to (a) Copilot Chat, (b) a chat assistant, (c) a second prompt with constraints added; rank by checklist; the lesson: constraints in the spec raise quality more than model choice. (Captured examples provided so the notebook is self-contained.)
4. **Kritika zavádějících grafů** — three generated-in-notebook bad figures: truncated y-axis bar chart, `jet` on a smooth field, log scale without saying so / mixed units; students write what is wrong (answers in `<details>`).
5. **AI log** — show a filled `AI_LOG.md` row for the figure task.
6. Shrnutí.

---

## `07_cviceni.ipynb` — „Cvičení 7: grafy“

**§0 Kontrolní test 2** (20 min, paper, 🚫; sample in `Week_07/kontrolni_test_2_ukazka.md`).

Programmatic figure checks use `from vvp.figcheck import check_figure`.

| # | Task | Diff. | Mode | Self-check |
|---|---|---|---|---|
| 1.1 ⭐ Konvergenční graf | Forward, central and second-derivative central differences for `exp` at 0.5; errors vs `h = 10.**-np.arange(1, 13)`; one log-log figure with three series + reference slopes `h`, `h²`; fit slopes on the decreasing part with `np.polyfit(log h, log err, 1)` → ≈ 1, 2, 2. Function `plot_convergence` returning `ax`. | medium | 🚫 | `check_figure(fig, xscale="log", yscale="log", n_lines=5, legend=True)`; asserts on fitted slopes ± 0.2 |
| 2.1 ⭐ Sinus na míru | sin on [−2π, 2π], red, lw 3, 10×5 in, labels with units, title, π-multiple ticks with LaTeX labels, saved to `tmp/graf.pdf`. | easy | 🤝 | `check_figure(...)`; `Path("tmp/graf.pdf").exists()` |
| 2.2 ⭐ Lissajousovy obrazce | 3×3 grid: subplot (i, j) plots `sin(i·t)` vs `sin(j·t)`, shared axes, equal aspect, suptitle; markdown: why the diagonal is a line and (1,2) a parabola-like curve. | medium | 🤝 | `check_figure(fig, n_axes=9, aspect_equal=True)` |
| 2.3 ⭐ Dvojí osa | `sin(x)` and `100**sin(x)` (log y on the right axis) with `twinx`, coloured labels. | easy | 🤝 | check: two axes, right y log |
| 2.4 ⭐ Pole a kontury | `pcolormesh` of `sin x · sin y` on [0, 2π]² with 5 labelled contours and a colorbar; `imshow` of the same with correct `origin`/`extent`: assert the two agree at a chosen point visually **and** by reading `ax.images[0].get_extent()`. | easy | 🤝 | check extent & origin via `im.origin == "lower"` |
| 2.5 ⭐ Histogram s hustotou | 10⁴ normals: `hist(density=True, bins=50)` + analytic pdf; markdown on bin choice. | easy | 🤝 | check 1 line + patches present |
| 2.6 ➕ Polární růže | `r = 2 sin 3θ`; explain the negative-r reflection. | easy | 🤝 | check projection polar |
| 2.7 ➕ 3-D | wireframe `sin(r)/r` with the origin handled (`np.sinc`-like via `np.where`/`np.divide(where=)`, no warnings) + surface `cos(r)`. | medium | 🤝 | assert no warnings (`warnings.simplefilter("error")`) |
| 2.8 ➕ Chybové úsečky | Noisy "measurements" (seed 42) with `errorbar` + fitted line (`np.polyfit`) + `fill_between` band. | easy | 🤝 | check |
| 3.1 ⭐ Prompt cvičení | Write the spec (template) for "damped oscillator + envelope + zero crossings marked", generate with the assistant, review with the checklist (write the review in markdown), fix, log in `AI_LOG.md` (students create one in `cviceni/`). | medium | 🤝 | `check_figure` + teacher reads the review |
| 3.2 ⭐ Porovnej | Same spec to a second tool/prompt; table: labels/units/axes honesty/colormap/deprecated API/length; which is better and why. | easy | 🤝 | none |
| 4.1 ⭐ 🪤 Tři pasti | (a) `imshow` of a field without `origin` (flipped vs pcolormesh), (b) `label="x^2"` without `$`, (c) `plt.cm.get_cmap("viridis")` → `AttributeError`; find, fix, explain. | easy | 🤝 | asserts on `im.origin`, label text, no exception |
| 4.2 ⭐ Zavádějící graf | Take the provided truncated-axis bar chart; produce the honest version; one sentence on when a truncated axis is acceptable. | easy | 🤝 | check y-limit starts at 0 |
| 5.1 ⭐ Spirograf | Hypotrochoid for (R, r, d) = (10, 3, 1) and (7, 2, 5): closed curve (θ ∈ [0, 2π·r/gcd(R, r)]), thin blue line, equal aspect; markdown on the closure period. | medium | 🤝 | `assert_allclose(first_point, last_point)`; `check_figure(aspect_equal=True)` |
| 5.2 🏆 Animace | Animate the spirograph drawing (`FuncAnimation`, 100 frames, `to_jshtml`). | medium | 🤝 | runs < 15 s |

**`Week_07/kontrolni_test_2_ukazka.md`** (8 items with answers): 2 broadcasting shapes (one invalid), 2 view/copy predictions (slice vs fancy; `a.T.reshape(-1)`), 1 dtype promotion (`float32 + 3.0`), 1 float semantics (`np.isclose(1e-10, 2e-10)` with defaults → True; why), 1 "which line is wrong": `inv(A) @ b` / `det(A)==0`, 1 short calculation: lose ~`log10(cond)` digits for `cond = 1e12`. Real variants A/B/C in `_solutions/kontrolni_testy/`.

Teacher notes: masters in `_solutions/Week_07/`; captured AI outputs in 07c are written by the implementer as plausible assistant code with realistic flaws (`tight_layout`, missing units, `get_cmap`, `jet`).

**Data files:** none (all synthetic, seeded).
