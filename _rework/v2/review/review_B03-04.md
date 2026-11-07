# Review v2 – bloky 03 a 04 (+ DU1, DU2)

Rozsah: `Week_03/`, `Week_04/`, `_solutions/Week_03/`, `_solutions/Week_04/`; osnovy `block_03.md`, `block_04.md`.
Mastery upravené přes nbformat (id buněk zachována, výstupy prázdné), veřejné kopie znovu vygenerované
`tools/strip_solutions.py`. Doplňky `03x`, `04x` upravené přímo.

## Opraveno

### Časový plán (B03 §1–§2 přetékaly)
- **03 §1** (30 → 21 min podle heuristiky):
  - 🔮 „`list(g)` dvakrát“ zrušeno. Jednorázovost generátoru teď ukazuje přímo buňka `squares_verbose` (`print("znovu:", list(gen))`). Predikce zůstává v úloze 1a.
  - 🔮 `all([])` nahrazeno dvouvětým textem; okamžikem „odhadni“ je teď samotné ✏️ cvičení s prvočísly („`primes_upto_buggy` vrací i 1 – zkus říct proč“).
  - Buňka se `zip` už nekončí výjimkou: 🔮 se ptá „kolik řádků cyklus vypíše?“ a `ValueError` při `strict=True` (ověřené znění) je ve vysvětlení. Odpadl tím jeden box ⚠️.
  - Fibonacciho generátor z výkladu vypuštěn (zůstává jako úloha 8, která teď není opisem výkladu). `takewhile` se ukazuje na Heronových iteracích.
  - Comprehension je přesunuté těsně před ✏️, které ho procvičuje. Díky tomu se `zip(*m, strict=True)` už nepoužívá dřív, než se `zip` vyloží; u `enumerate` v Heronově tabulce přibyl komentář.
  - `match` (rozklad n-tic a slovníků) přesunut do `04x` §1. Buňka navíc odkazovala na „match (→ 02 §3)“, jenže B02 `match` vůbec neprobírá.
  - `functools.cache` + `%timeit` přesunuto do §4 „Měření času“, kde nahradilo trojici faktoriálů. `%timeit` se tak vykládá na jednom místě. Měření běží s `cache_clear()` a `-n 1 -r 1`, takže zmizela hláška IPythonu „slowest run took 27× longer“.
- **03 §2** (≈ 20 + ukázka → 15 + ukázka): `raise` a `raise … from` jsou v jedné buňce. `newton_sqrt` + `ConvergenceError` přesunuty na začátek §3 („funkce, kterou budeme ověřovat“). `warnings` přesunuty do §3 za box o `-O`, jako třetí způsob hlášení problému (aserce → chyba programu, `raise` → špatný vstup, varování → podezřelý výsledek).
- Následné úpravy odkazů: ✏️ `numerics` („jako v §3“), úloha 6 (`→ 03 §3`), B04 „Navazuje na“ (`ConvergenceError` → 03 §3), B04 §1 `functools.cache` (`→ 03 §4`).

### Správnost / tok
- 03 §4: „`conftest.py` je prázdný“ → „obsahuje jen komentář“ (soubor má dva řádky komentáře). Spouštění testů DU1 je teď sjednocené s `docs/odevzdavani.md` (`python -m pytest -q` ve složce, nebo `uv run pytest DU1` z kořene).
- 03 §3 🧮: věta „tenhle graf … uvidíš od bloku 7 v každém bloku“ (tady jde o tabulku) přeformulována.
- 03 Shrnutí: doplněno `warnings.warn`, `%timeit` a `@functools.cache` (8 odrážek).
- 04 §5 (bod c): `sym.lambdify(x, d_expr, "numpy")` → `"math"`, vrací obyčejný `float` (ověřeno: 0.9689124217106447). Text říká, že modul `"numpy"` pro celá pole přijde v bloku 5. Znalost NumPy už není potřeba.
- `04x` §1: `match` se nově zavádí od začátku (vzory n-tice, slovníku, `if`, `_`) a teprve pak přijde vzor třídy. Hlavička uvádí, že §1 používají úlohy 7 **a 10**.

### AI části
- 💬 v 03 §2 i 04 §3: přidána buňka `solution-note`, že záloha (a v B04 i předvyplněný „krátký návrh“) zatím není skutečný záznam a po testovacím kole (leden 2027) se má nahradit. Buňka obsahuje i odhad kreditů a co dělat, když model odpoví jinak. Rozpočet: B03 ≈ 3 kredity, B04 ≈ 5 kreditů (podle osnov).

### DU1, DU2 (bod b)
- Sekce „Instrukce k odevzdávání“ teď věcně i doslovně odpovídá standardnímu textu z `docs/odevzdavani.md`. Liší se jen doplněné údaje DU (týden, modul, obsah skrytých testů) a jedna úprava: místo emoji `🧑‍🏫` v odrážce stojí „režim AI jako tutor“, protože §4.1 povoluje emoji v DU jen v hlavičce. Obhajoba: „5 minut v bloku, bez AI“, tutor: „agent `tutor` v Copilot Chatu, nebo prompt z `docs/tutor_prompt.md`“.
- DU2: věta o „drobném rozšíření na místě“ přesunuta z instrukcí do „Příprava na obhajobu“.
- DU1: hlavička sjednocena s DU2/DU3 (`**🧑‍🏫 Režim: AI jako tutor.** · …`). Následující odstavec už vysvětluje, že tutor kód nepíše.
- Buňka „Použití AI“ v DU1 i DU2 výslovně zmiňuje agenta `tutor`.
- Odkazy ověřené proti v2 (→ 02 §2, 02 §3, 03 §1, 03 §3, 03x §1, 04 §2–§4, 04 §5). Spec, kostra a testy beze změny.

## Časový plán

Heuristika `0,5·slova/130 + 0,8·kód + 2·boxy + ✏️`; ukázka 💬 je počítaná zvlášť (≈ 5 min, v B04 dva prompty ≈ 6 min).

**B03** (plán osnovy: §1 5–30, §2 30–50, přestávka, §3 60–90, §4 90–108)

| sekce | po úpravě | před | plán |
|---|---|---|---|
| Cíle + úvod | 1 | 1 | – |
| §1 Iterátory, generátory, comprehension | **21** | 30 | 20 (okno 25) |
| §2 Výjimky | **15 + 💬 5** | 17 + 💬 5 | 15 + ukázka (okno 20) |
| §3 Aserce a orákula | 23 | 21 | 25 (okno 30) |
| §4 Moduly, pytest, `%timeit` | 15 | 15 | 15 (okno 18) |
| celkem | ≈ 81 + 5 | ≈ 90 + 5 | ≤ 95 |

Část A ≈ 5 + 42 → přestávka kolem 47.–50. minuty, část B ≈ 39 min. Úlohy: jádro 1–7 = 6 + 8 + 10 + 7 + 6 + 6 + 7 = **50 min**. Běh hlavního notebooku 3,4 s.

**B04** (beze změny struktury)

| sekce | min | plán |
|---|---|---|
| §1 Prostory jmen, uzávěry | 25 | 25 |
| §2 Třídy: základ | 19 | 25 |
| §3 Dunder metody + 💬 | 21 + 6 | 25 |
| §4 Dědičnost, dataclass | 3 | } 15 |
| §5 SymPy jako orákulum | 17 | } |
| celkem | ≈ 92 | ≤ 95 |

Část A ≈ 45 (plán 50), část B ≈ 47 (plán 45). Přestávka tedy přirozeně padne kolem 50. minuty a blok se vejde. Úlohy: jádro 1–5 = 10 + 5 + 10 + 8 + 15 = **48 min**.

## Ponecháno záměrně
- Odchylky implementátora, které přijímám: úloha 2 v B04 je `make_taylor_exp` místo `make_polynomial` (to je už ve výkladu); `converged(iterates, a, tol, max_iter)` v B03; 🧑‍🏫 úloha 5 v B04 nechá asistenta vygenerovat dva návrhy jako **materiál ke kritice**. Vlastní třída se píše bez AI a zadání to výslovně říká.
- Boxy v úlohách a DU bez emoji (`> **AI past.**`, `> **Pozor.**`, `> **Numerika.**`): §4.1 povoluje v úlohách emoji jen v nadpisech a v DU jen v hlavičce.
- Úloha 1 v B03 obsahuje predikce `list(g)`, `all([])` a `zip`, které výklad teď ukazuje bez 🔮. Výklad je předvede, úloha je procvičí zpaměti (§4.3: „zbytek patří do úloh jako predikce“).
- B04 §5 je o ≈ 5 min delší, než říká osnova (🪤 `1/3` i 🔮 `==` vs `.equals` jsou v osnově předepsané). Část A má rezervu, viz výše.
- Číslo `± 0 ns` u měření `%timeit -n 1 -r 1` (jeden běh) je v pořádku; podstatné je `misses=25`.

## Pro jiné rozsahy
- `docs/odevzdavani.md` (WP0): standardní text DU má v odrážce o AI `(režim 🧑‍🏫, …)`. §4.1 ale v DU povoluje emoji jen v hlavičce, doporučuji „režim AI jako tutor“ (tak to teď mají DU1, DU2).
- DU3 (B06): v instrukcích je stále `(režim 🧑‍🏫` a „5 minut během samostatné práce v bloku“. DU4, DU5 (B08, B09): „5 minut **na cvičení**“ je v1 formulace, standard říká „5 minut v bloku“.
- B02 (`02_ukoly.ipynb`): v úloze je box `> ⚠️ **Záměrná chyba.**` s emoji, kdežto B03/B04 v úlohách emoji v boxech nepoužívají. Je potřeba sjednotit jedním směrem.
- B02 neprobírá `match`, `enumerate` ani `zip`. B03 je teď zavádí samo (`enumerate`, `zip`); `match` je jen v `04x`. Kdyby měl `match` patřit do jádra, musel by se doplnit do B02 §3.

## Rozhodnutí pro vyučujícího
- Má `match` (rozklad dat) zůstat jen v doplňku `04x` (návrh), nebo ho chceš v jádru? Pokud v jádru, pak do B02 §3, ne do B03 (§1 by znovu přetekl).
- B04: chceš držet přestávku pevně v 55. minutě? Pak by se z §5 měla jedna z pastí (🪤 `1/3` nebo 🔮 `==`) přesunout do úloh. Návrh: nechat a dát přestávku po §2 (≈ 50. minuta).

## Ověření
- `tools/run_notebooks.py Week_03 _solutions/Week_03 --check-clean`: 7/7 OK; totéž pro Week_04: 7/7 OK.
- `strip_solutions.py --check`: Week_03 12/12, Week_04 6/6.
- DU1 master: viditelné + skryté testy 55 passed; DU2 master: 40 passed. Veřejné kostry: 11 a 13 testů se nasbírá (kostra DU1 podle očekávání selhává).
- `ruff check` na všech čtyřech složkách: OK. Audit emoji (markdown i kód, všechny notebooky v rozsahu): žádné emoji mimo §4.1.
- Smazány složky `tmp/`, které vytvořily běhy. `git status` v rozsahu neukazuje žádné zbloudilé soubory.
