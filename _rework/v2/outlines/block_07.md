# Block 07 – Grafy a první párová práce s AI (+ Kontrolní test 2)

**WP:** WP4. **Files:** `Week_07/07_grafy.ipynb` (main; master), `Week_07/07_ukoly.ipynb` (tasks; master), `Week_07/07x_doplnek_grafy.ipynb` (supplement, created by WP7), `Week_07/kontrolni_test_2_ukazka.md` (keep; `🚫`, 15 min). **Homework:** DU3 in progress (due W8). **Credits:** ≈ 8 (first 🤝 block).

## Learning goals
- Build figures with the OO API (`fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")`), label with units, choose scales; draw the **log-log convergence plot with reference slopes** and read the order.
- Use layouts (`subplots` sharing, `subplot_mosaic`), `errorbar`, `hist(density=True)`, `fill_between`, `pcolormesh`/`imshow(origin, extent)`, `contour`, colormaps (sequential/diverging; no `jet`); `rc_context`, `savefig`, figures as functions.
- Work with Copilot in 🤝 mode: specify a figure (Kontext · Úkol · Omezení · Ověření), generate, review with `docs/checklist_grafu.md`, compare a constrained vs unconstrained prompt, verify with `vvp.figcheck.check_figure`, write the one-line log; toggle completions on/off deliberately.

## Time plan (checkpoint block)
| min | segment |
|---|---|
| 0–5 | Úvod. |
| 5–20 | **Kontrolní test 2** (paper, 🚫, 15 min; B05–B06). |
| 20–45 | §1 Anatomie grafu a konvergenční graf (+ ✏️ 1). |
| 45–60 | §2 Rozložení a typy grafů (part 1). |
| 60–70 | Přestávka. |
| 70–85 | §2 (part 2: fields, colormaps) (+ ✏️ 2). |
| 85–110 | §3 Graf s asistentem: zadej, zkontroluj, porovnej (💬 demo 1, 💬 demo 2, ✏️ 3). Shrnutí. |
| 110–170 | Samostatné úlohy (3 DU defences). |
| 170–180 | Závěr: two students' figures from task 5 on the projector with the checklist; DU3 due Sunday of W8. |

## Main notebook `07_grafy.ipynb` (≈ 80 min walkable; runtime < 30 s; ≈ 55 cells; figures saved to `tmp/`)

First cell: `import numpy as np; import matplotlib.pyplot as plt; from pathlib import Path; TMP = Path("tmp"); TMP.mkdir(exist_ok=True); from vvp.figcheck import check_figure`.

### 1. Anatomie grafu a konvergenční graf (≈ 25 min) — reuse 07a condensed
1. Object model: `Figure` → `Axes` → artists; the one idiom; one comparison cell "totéž přes `plt.plot`" with "pyplot drží globální stav; používáme objekty".
2. Basic plot: multiple series, `ax.set(xlabel="čas t [s]", …)`, legend, grid, limits, `axhline`; ⚠️ **Pozor.** markers only for discrete data.
3. Scales: `semilogy`, `loglog` (positive data only); **the convergence plot**: central-difference error vs h (B03 data recomputed) with reference lines `C·h²` and `ε/h`; 🧮 **Numerika.** "every numerical method in this course gets this plot; slope = order".
4. Labels and math: mathtext `r"$…$"`, raw strings (`"\t"` vs `r"\t"` demo), `set_xticks(ticks, labels=)`, `annotate` with arrow, `transform=ax.transAxes`.
5. Style without global state: `rc_context`; 🪤 **AI past.** `plt.rcParams.update(...)` inside a plotting function (side effect on every later figure).
6. Saving: `fig.savefig(TMP / "graf.pdf", bbox_inches="tight")`, dpi, `plt.close(fig)` in loops. Figures as functions: `plot_convergence(h, err, *, order=None, ax=None) -> Axes`. `check_figure` demo (with/without labels).
- **✏️ Společně: konvergenční graf tří diferencí (8 min)** – stub: forward, central, second-derivative central for `exp` at 0.5, `h = 10.**-np.arange(1, 13)`, one log-log figure with reference slopes `h`, `h²`; fit slopes on the decreasing part (`np.polyfit(log h, log err, 1)` → ≈ 1, 2, 2); check `check_figure(fig, xscale="log", yscale="log", n_lines=5, legend=True)` + slopes ± 0.2. (v1 lab 1.1; needed for DU4.)

### 2. Rozložení a typy grafů pro vědu (≈ 25 min) — reuse 07b §1–§5 condensed; §6–§9 → `07x`
1. `plt.subplots(2, 2, sharex=True, layout="constrained")` + `axes.flat`, `suptitle`; `subplot_mosaic` one cell; `fig.colorbar(mappable, ax=ax, label=…)`.
2. Scientific plot types, one cell each: `scatter(alpha=)` overplotting lesson; `errorbar(fmt="o", capsize=3)` (measurement data → DU4); `hist(density=True)` + analytic pdf; `fill_between` band.
3. Fields: `meshgrid(indexing="xy")` → `Z.shape == (len(y), len(x))`; `pcolormesh(shading="auto")`; `imshow(Z, origin="lower", extent=…)` ⚠️ **Pozor.** without `origin="lower"` the image is flipped (side by side; the DU3 question); `contour` + `contourf` + `clabel`; `set_aspect("equal")`; `matshow`/`spy` for matrices (the Hilbert matrix; B09 preview).
4. Colormaps: sequential (`viridis`), diverging (`RdBu_r` + `TwoSlopeNorm`), qualitative (`tab10`); colour-blind safety; 🪤 **AI past.** `cmap="jet"` on a diverging field **and** `plt.cm.get_cmap("viridis")` (⚠️ **Verze.** removed in Matplotlib 3.9 → `matplotlib.colormaps["viridis"]`).
5. `quiver`/`streamplot` direction field of `y' = y(1 − y)` (B08 link) – 1 cell.
- **✏️ Společně: pole a kontury (7 min)** – stub: `pcolormesh` of `sin x · sin y` on [0, 2π]² with 5 labelled contours + colorbar; `imshow` of the same with correct `origin`/`extent`; check `im.origin == "lower"` and `im.get_extent()`.

### 3. Graf s asistentem: zadej, zkontroluj, porovnej (≈ 25 min) — reuse 07c; this is the 🤝 onboarding
1. md: toggling completions (status bar) – allowed in 🤝; good at boilerplate, bad at deprecated kwargs and silent defaults; completions count toward 2,000/month → on only during 🤝 tasks.
2. md: the figure spec template (Data · Typ · Osy · Série · Uložení · Omezení · Ověření) with the worked spec for "tlumený oscilátor s obálkou".
- **💬 Ukázka 1: zadej a zkontroluj** – Chat → Ask (or inline chat `Ctrl+I` in an empty code cell, Session Target *Local*), Auto. Prompt = the worked spec verbatim (≈ 8 lines, Czech) ending with „Vrať jen kód (OO API Matplotlib ≥ 3.11, `layout="constrained"`, žádné globální `rcParams`).“ Expected: working code, typically with 1–2 checklist misses (missing units, `tight_layout`, `get_cmap`, `plt.*` state). Students review with `docs/checklist_grafu.md` aloud. Check cell: paste the code, run `check_figure(fig, xlabel=True, ylabel=True, n_lines=3, legend=True)`; "kontrola musí umět selhat": run it on a figure without labels to see it fail. Fallback: captured code with `tight_layout` + missing units in `<details>`. ≈ 2–3 credits.
- **💬 Ukázka 2: bez omezení vs s omezeními** – new chat, Ask, Auto. Prompt: the same spec **without** the Omezení block. Expected: more deprecated/global-state code. Table on the projector: labels/units · honest axes · colormap · deprecated API · length. Lesson: constraints in the spec raise quality more than model choice. Fallback: captured pair. ≈ 2 credits.
3. Misleading figures (07c §4): three bad figures generated in the notebook (truncated y-axis bars, `jet` on a smooth field, log scale unlabelled); students say what is wrong (answers in `<details>`).
4. The log line: `Použití AI: Copilot Ask (model …) · graf podle zadání · upraveno (jednotky, rc_context) · check_figure + vizuálně`.
- **✏️ Společně: oprav vygenerovaný graf (8 min)** – stub = the captured flawed code from demo 1 in a cell; students fix it to pass `check_figure(...)` and the checklist (units, no `tight_layout`, `rc_context` if styling); check cell.

### Shrnutí
7 bullets. Last line: `Doplněk (nepovinné): 07x_doplnek_grafy.ipynb – 3-D, animace, polární graf, vložené osy, dvojitá osa.`

## Task notebook `07_ukoly.ipynb` (core ≈ 45 min)

| # | Mode | Task | Statement | Diff. | min | Self-check | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 🚫 | Sinus na míru | sin on [−2π, 2π], red, lw 3, 10×5 in, labels with units, π-multiple ticks with LaTeX labels, saved to `tmp/graf.pdf`. (Completions off: this is the fundamentals task.) | easy | 8 | `check_figure`; file exists | v1 2.1, mode changed to 🚫 |
| 2 | 🤝 | Lissajousovy obrazce | 3×3 grid, subplot (i, j) = `sin(i t)` vs `sin(j t)`, shared axes, equal aspect, suptitle; markdown why the diagonal is a line. | medium | 10 | `check_figure(fig, n_axes=9, aspect_equal=True)`; `Použití AI:` | v1 2.2 |
| 3 | 🤝 | Histogram s hustotou | 10⁴ normals, `hist(density=True, bins=50)` + pdf; markdown on bin choice. | easy | 6 | 1 line + patches | v1 2.5 |
| 4 | 🤝 | Prompt cvičení: graf podle zadání | Write your own spec (template) for "tlumený oscilátor + obálka + vyznačené průchody nulou", generate (Ask or inline chat; ≤ 2 turns), review with the checklist in markdown, fix, log. | medium | 15 | `check_figure(...)`; teacher reads the review | v1 3.1; ≈ 3–4 credits |
| 5 | 🚫 | Tři pasti | (a) `imshow` without `origin` (flipped vs pcolormesh), (b) `label="x^2"` without `$`, (c) `plt.cm.get_cmap("viridis")` → `AttributeError`; find, fix, explain. | easy | 7 | asserts on `im.origin`, label text, no exception | v1 4.1, mode → 🚫 |
| **Navíc** | | | | | | | |
| 6 | 🤝 | Porovnej dva prompty | Same spec as task 4 without the Omezení block; table of differences; which is better and why. | easy | home | none; log | v1 3.2; ≈ 2 credits |
| 7 | 🤝 | Zavádějící graf | Honest version of the truncated-axis bar chart; when is a truncated axis acceptable. | easy | home | y-limit starts at 0 | v1 4.2 |
| 8 | 🤝 | Chybové úsečky | Noisy data (seed 42), `errorbar` + fitted line + `fill_between` band. | easy | home | check | v1 2.8 |
| 9 | 🤝 | Dvojí osa | `twinx` with coloured labels (needs `07x`). | easy | home | two axes, right log | v1 2.3 |
| 10 | 🤝 | Spirograf | Hypotrochoid for (10, 3, 1) and (7, 2, 5), closed curve, equal aspect; markdown on the closure period. | medium | home | first point ≈ last; `check_figure(aspect_equal=True)` | v1 5.1 |
| **Výzva** | | | | | | | |
| 11 | 🤝 | Animace | Animate the spirograph (`FuncAnimation`, 100 frames, `to_jshtml`; `07x`). | medium | home | runs < 15 s | v1 5.2 |

"Co dál": DU3 due Sunday of W8 (its plots use `imshow(origin="lower", extent=…)` from today); next block releases DU4 (`curve_fit` on measured data + your convergence plot).

## Homework
None released. Checkpoint 2: sample `kontrolni_test_2_ukazka.md` and banks unchanged (header `🚫`, 15 min).

## Doplněk `07x_doplnek_grafy.ipynb` (WP7; no master; runtime < 40 s; `%matplotlib widget` cell last, tagged `skip-execution`)
07b §6 polar rose (negative r note), §7 3-D (`plot_surface` with correct `Z = f(X, Y)`, `rcount`, `view_init`, parametric curve), §8 `FuncAnimation` travelling wave via `to_jshtml()`, §9 interactive; 07b §1 inset axes and `twinx`; `boxplot`, `step`, `bar(yerr=)`; `plt.style.use` inside `rc_context`; `BoundaryNorm`, `LogNorm`.

## v1 → v2 mapping and deletions
07a → §1; 07b §1–5 → §2 (insets/twinx/polar/3-D/animation → `07x`); 07c → §3. Lab: 0 → checkpoint; 1.1 → ✏️ 1; 2.1 → 1; 2.2 → 2; 2.3 → 9; 2.4 → ✏️ 2; 2.5 → 3; 2.6 → dropped (in `07x`); 2.7 → dropped; 2.8 → 8; 3.1 → 4; 3.2 → 6; 4.1 → 5; 4.2 → 7; 5.1 → 10; 5.2 → 11. Delete `07a…07c`, `07_cviceni` (+ master).

## Copilot credit estimate
Teacher: 2 generation turns ≈ 4–6. Students: task 4 ≈ 3–4, task 2/3 optional generation ≈ 2, explanations ≈ 1 → ≈ 8 (≤ 15).

## Stav po implementaci (review v2, listopad 2026)

- `subplot_mosaic`, direction fields (`quiver`/`streamplot`) and the 🔮 „log axis and negative data“ moved to `07x` §1–§3; the main notebook keeps one sentence with a reference. Main ≈ 80 min.
- Task header states the budget (≈ 6 Ask turns ≈ 15 credits).
