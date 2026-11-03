# Review W09 + W11 (sparse, FFT, DU5; SymPy, pandas, file I/O)

Scope: `Week_09/`, `Week_11/`, `_solutions/Week_09/`, `_solutions/Week_11/`.
Method: ran every notebook (master and public) with outputs saved and read them cell by cell against
the outline and §7. Checked the numbers quoted in prose against what the code prints. Ran separate
scripts for: scipy.sparse `*`/`@` semantics, the FutureWarning for int `diags_array`, CG iteration
counts (59/119/239 for n = 32/64/128), cond(L2), leakage peak and far-leakage values, the
moving-average response, sensor-data counts, the DU2 API, and the numkit API. I also wrote a correct
alternative DU5 implementation (kron-based, `sigma=-0.01`) and ran it against the visible and hidden
tests. It passes all 31.

## Opraveno

### Week 09 – lectures
- **09a §1 (09a-004)**: the cross-reference for the 1-D Laplacian pointed to `06c`, which does not contain it. It now points to `(→ 06_cviceni, úloha 3.5)`.
- **09a Předpoklady (09a-002)**: made the references precise (`06c §2–3`, `07b §3`) and changed `vs` to `vs.`.
- **09a §6 Numerika (09a-047)**: the prose said "κ ≈ 7000 (n = 128)" but the cell prints 6744. Changed to "κ ≈ 6700 (viz tabulka níže)".
- **09a §6.1 (09a-049)**: "je zázračné" → "výrazně pomůže" (register).
- **09a §7 (09a-053)**: "Lanczos je pro ně stavěný špatně" → "Lanczos k nim konverguje velmi pomalu".
- **09a Ověř se, odpověď 4**: the old answer said the smallest eigenvalues are "nahuštěná u nuly". That is misleading, because the largest ones (near 4) are just as clustered by symmetry, yet LM converges. The real difference is that ARPACK uses a stopping test relative to |λ|. Rewrote the answer and kept the shift-invert explanation.
- **09b Předpoklady**: complex numbers are not in 06b, and log plots are in 07a, not 07b. Now reads `02b §8, 06c §8`, `07a §3`, `03b §7.1, 08a §3.1`. Also changed the ref in §8 to `03b §7.1`.
- **09b §3 Numerika**: the sampling theorem now says "neobsahuje frekvence f ≥ f_s/2" (previously "nad f_s/2", which is imprecise).
- **09b §5**: removed the reference to the "starší verze tohoto notebooku" (students never saw it). It now explains why an absolute threshold is a magic number.
- **09b §6**: "(fáze se odečte)" → "(posuny obou průchodů se navzájem vyruší)".
- **09b §7 (moving average)**: the text said the sinc response damps "the harmonics at 1600 and 2400 Hz". In fact the first zero is at f_s/k ≈ 889 Hz, so all three harmonics, including 800 Hz, keep only about 11 % of their amplitude (verified). Corrected the text.

### Week 09 – lab (master `_solutions/Week_09/09_cviceni.ipynb`, public regenerated)
- **Header**: "90 min" → "~90 min", consistent with the other labs.
- **1.1 check**: `list(None)` crashed with a TypeError when the student had not filled the prediction. Added a guard so the check prints ❌ instead.
- **1.3 demoted ⭐ → ➕**: the ⭐ load was about 85 min (12 core tasks), and 1.3 is almost a verbatim repeat of 09a §5.1.
- **3.2 explanation**: 19 Hz does not "mirror" like 11 Hz does. Rephrased: 19 Hz is 1 Hz below 2f_s, and 11 Hz is 1 Hz above f_s.
- **3.4**: the task asked for a markdown answer but there was no answer cell. Added `09cv-053b` ("**Tvoje odpověď (bod 3):** …").
- **Co dál**: clarified what task 4.1 provides (a kron oracle for the assembly and for the bonus).

### DU5
- **zadani §2 (du5-010)**: the wording "svislé hrany (vlevo–vpravo) / vodorovné hrany (nahoře–dole)" clashed with graph-edge terminology. The skeleton docstring and the solution comment also used the opposite convention. Now it says neighbours "vlevo–vpravo" / "nahoře–dole" everywhere, including the `du5.py` docstring.
- **zadani §2 (du5-010)**: the W05 task was referenced as „Síťová matice“. Its real title is „Indexy sousedů na mřížce“ (úloha 7 🏆 in `05_cviceni` is correct). Fixed.
- **zadani**: decimal points in math changed to decimal commas (`$\varepsilon = 0{,}1$` etc.; the ε set now uses semicolons). This matches the rest of the course. Code values are unchanged.
- **zadani**: the „Příprava na obhajobu“ section was missing; DU1 and DU2 have one, and the brief requires one. Added `du5-038b` with five oral questions, including the three from the outline (ε physically; row sums; an 8-neighbour stencil).
- **AI_LOG.md**: the columns ("Převzato / upraveno / odmítnuto") and layout differed from `docs/AI_LOG_sablona.md` and from the DU4 log. Rewritten to the DU4/template format: Jméno/Režim line, a "Výsledek" column, a DU5-specific example row and links to the docs.

### Week 11 – lectures
- **11a**: `vs` → `vs.` in two places. In the §5 Numerika box, "nenulová hodnota je důkaz nerovnosti" now reads "hodnota zřetelně větší než zaokrouhlovací chyba".
- **11c**: the forward reference "(→ Týden 12)" is now phrased "podrobně ho rozebereme ve 12a". Fixed the grammar error "úspora jsou jen řádově jednotky volání". Heading changed to `## 5. DU2 vs. SymPy`.
- **11d §5 (factual error)**: the prose said the drop from condition 5 to 100 is smallest for type A. The data say otherwise: A ≈ 196, B ≈ 349, C ≈ 249, D ≈ 147, so D is smallest and B largest. Corrected the text.
- **11d aku.csv wording**: hedged the description ("nejspíš o kapacity; přesný význam … zatím není potvrzený"). Renamed the melted column `cykly` to `podminka`, because "cycles" asserted an unconfirmed meaning.
- **11d §3.3**: removed the reference to the "délka filmu 0 minut" (old IMDB dataset, now dropped from the course) and replaced it with a pointer to §4.
- **11d §3.2**: "vrátíme se v sekci 5" → "v §6" (the outliers are discussed in §6).
- **11d §6**: "hodinový průměr je posune o pár stupňů" → about 1.25 °C (a 15 °C jump spread over 12 samples).
- **11d Shrnutí**: "`to_numpy()` vrací pole jen pro čtení" was too general, because multi-column `to_numpy()` is writable, as the notebook itself shows. Now says "jednoho sloupce".
- **11d Ověř se**: "Načetl(a)" → "Načetl/a" (the course uses "/a").

### Week 11 – lab (master `_solutions/Week_11/11_cviceni.ipynb`, public regenerated)
- **Header**: the `**Týden 11 · cvičení · ~90 min**` line was missing. Added it, noting the ~10 min project consultation.
- **1.4 (P₅) demoted ⭐ → ➕**: the ⭐ load plus the consultation came to about 85 min.
- **1.2**: the cross-ref "(→ Týden 02, …)" now points to `02b §6`. In the teacher note, the rounding threshold was wrong (ε/2). Below 1 the correct threshold is half the spacing, ε/4 ≈ 5.6e-17; 5e-17 is below that, which is why `cos(1e-8)` rounds to 1.
- **1.3 teacher note**: the derivation "součet = 2, odtud sin x + cos x = 1" was a non-sequitur. Rewritten with the two branches (y ≡ x or y ≡ 3π/2 − x) and the contradiction in the second branch.
- **1.4**: the cross-ref now points to `08a §2.1`.
- **1.5, 2.2 headings**: `vs` → `vs.`.
- **2.3**: the AI-log template row had columns that did not match `docs/AI_LOG_sablona.md`. Aligned them.
- **3.1**: hedged the description of aku.csv.
- **Gender forms**: "(a)" → "/a" in task text and check messages.

## Ponecháno záměrně
- **09a §6 GMRES demo**: the 2·kron(I, Dx) term is not scaled by h, so "c" is not physical. That is fine for a convergence demo.
- **09 lab 1.4 (Jacobi)**: gives identical iteration counts (the diagonal of L2 is constant). This is deliberate and is asked as a question. 09a §6.1 shows Jacobi on a badly scaled matrix.
- **09 lab 🏆 5 manufactured solution**: uses `(1+x) sin πx sin πy` instead of the outline's `sin πx sin πy`. The deviation is justified: the latter is an exact discrete eigenvector, so CG converges in one iteration.
- **DU5 hidden test**: `assemble_vectorized(500) < 0.5 s` (the outline had 300 < 1 s). The master takes 0.02 s and the loop version about 3 s, so the margin is ×25 and I kept it.
- **DU5 9-matrix preview in 09a §4**: only described, not printed. This avoids handing out the DU solution, and the outline intent is satisfied by the reference in the DU.
- **11 lab 2.2 (DU2 vs SymPy)**: matches the real DU2 API: `Var()` takes no arguments; `Sin`, `Cos`, `Pow(base, int)`, `Exp`; `diff()` takes no arguments; `evaluate(x)`; `2 * X` works through `__rmul__`. The three expressions are identical to `Week_04/DU2/zadani.ipynb` and `tests`. The default path `../Week_04/DU2` (public skeleton → `NotImplementedError` → skipped) and the hint `Path("../DU2")` (for a copy in `cviceni/`) match the layout in student_template.
- **11 lab 🏆 4**: `numkit.quadrature.simpson(f, a, b, n)` matches `Week_10/numkit` (vectorised f, even n); the import path `../Week_10/numkit/src` exists.
- **11c sycophancy**: the "captured" assistant replies are clearly labelled illustrative, with no named model (§7.9 OK).
- **11 lab 2.3**: uses a 🧑‍🏫 "Zeptej se tutora" box in a 🤝 week. Kept, because it is a harmless hint.
- **Mixed `(a)` vs `/a` gender forms**: the mix exists across the course. I unified only my scope.

## Pro jiné rozsahy
- `Week_08/08a_scipy_mapa_a_overovani.ipynb`: §4 has subsections 4.2 and 4.3 but no `### 4.1` heading. Numbering gap.
- Course-wide: gender forms are mixed between "(a)" and "/a". `docs/` uses "/a"; worth unifying.
- `docs/AI_LOG_sablona.md` uses a "Výsledek" column, while `03_curriculum.md` §3.3 names it "převzato / upraveno / odmítnuto". DU4, DU5 and the 11 lab now follow the docs template, so the curriculum text is the outlier.
- Labs 12 and 13 (`_solutions/Week_12/12_cviceni.ipynb`, `13_cviceni`) lack the `**Týden XX · cvičení · ~90 min**` line that all other labs have.

## Rozhodnutí pro vyučujícího
- **`Week_11/data/aku.csv` column meaning is unknown.** The outline guessed C/5 and C/100 discharge rates; `data/README.md` guesses mAh after the 5th and 100th cycle. All texts are now hedged ("dvě podmínky 5 a 100, nejspíš kapacity"), and the melted column is called `podminka`. Once you confirm, update `data/README.md`, 11d §2.1 and 11_cviceni 3.1, and possibly the histogram label "kapacita (hodnota v aku.csv)".
- **⭐ load**: even after the demotions (09: 1.3 → ➕; 11: 1.4 → ➕), both labs are at the upper edge: about 75–80 min in W09, and about 70 min plus 10 min consultation in W11. Further candidates to move to ➕: 09 lab 3.3 (close to the lecture) and 11 lab 3.4.
- **Wall-clock asserts**: 09 lab 1.3 asserts `t_splu < t_spsolve` and 11 lab 2.4 asserts `t_cse <= 1.2·t_plain`. Both have wide margins locally (×15 and ×0.83), but they are timing asserts.

## Verification (final)
- `run_notebooks.py Week_09 Week_11 _solutions/Week_09 _solutions/Week_11 --check-clean`: 12/12 OK, 46 s total. The largest is 11b at 12 s.
- `strip_solutions.py … --check`: OK for both weeks (8 + 5 files).
- `pytest _solutions/Week_09/DU5` (visible + hidden): 31 passed. The public skeleton collects 16 tests.
- `ruff check` on all four dirs: clean.
