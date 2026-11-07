# Review v2 – bloky 05 a 06 (vč. DU3, ukázky KT1 a variant A–C)

Rozsah: `Week_05/`, `Week_06/`, `_solutions/Week_05/`, `_solutions/Week_06/` (vč. `DU3/`), `_solutions/kontrolni_testy/test1_{A,B,C}.md`. Prošel jsem master hlavních notebooků jako výuku (s řešeními), úlohy jako student (veřejná kopie), doplňky 05x/06x, DU3 a všechny úryvky KT1 (ukázka + 3 varianty). Každý úryvek jsem spustil a každé číslo v textu porovnal s výstupem v tomto prostředí (Python 3.14.7, NumPy 2.5.4, SciPy 1.18.1).

Celkový dojem: oba bloky jsou v dobrém stavu. Paměťový model (buffer + dtype + shape + strides, pohled/kopie) a broadcasting jsou vyložené jasně, s ASCII obrázky offsetů, a procvičené ve třech, resp. dvou cvičeních ✏️ s kontrolou, která počítá skutečnost (`shares_memory`, tvary). Opravy proto řeší hlavně tok výkladu, čísla v textu a klíče testů.

## Opraveno

### Tok výkladu a odkazy dopředu
- **B06 §1 → §2, `axis`/`keepdims` použité před vysvětlením.** V §1 se buňka `keepdims=True` a položky f, g v ✏️ „odhadni tvar“ (`M.sum(axis=0)`, `M.sum(axis=1, keepdims=True)`) objevily dřív, než §2 vysvětlí redukce podél osy (B05 `axis=` vůbec nepoužívá). Buňky `keepdims` jsem přesunul do §2 hned za obrázek „která osa zmizí“ (text upravený, odkaz zpět na §1). Položky f, g v ✏️ 1 jsem nahradil čistým broadcastingem ve více osách: `(5, 1, 4) * (3, 1)` → `(5, 3, 4)` a `(8, 1, 6, 1) + (7, 1, 5)` → `(8, 7, 6, 5)`. Upravil jsem i kontrolu a vysvětlení. Ve standardizaci sloupců (§1) přibyl komentář, že `X.mean(axis=0)` je vektor průměrů sloupců a podrobnosti přijdou v §2.
- **B06 §1, `np.ogrid[0:2:3j, …]`.** Komplexní „krok“ nebyl nikde vysvětlený, studenti by se zarazili. Doplnil jsem komentář `# krok 3j = 3 body (jako linspace)`.
- **B05, 💬 ukázka NEP 50 přesunuta z §3 na konec §1** (hned za ✏️ „odhadni datový typ a kroky“ a jeho vysvětlení). Ukázka ověřuje pravidla povýšení typů z §1, ne indexování. Za ✏️ už neprozradí položku c (stejný výraz `np.float32(1) + 1.0`). A převádí asi 4 min z přetížené části B do části A (viz Časový plán).
- **B05 ✏️ tabulka pohledů a kopií.** Položka `np.broadcast_to(v, (3, 3))` se předpovídala bez jakéhokoli výkladu. Do zadání jsem přidal jednu větu: „zopakuje vektor do tří řádků (podrobně v bloku 6)“.

### Správnost tvrzení
- **B05 §4 „Proč“.** „Pohled vznikne *právě tehdy*, když … konstantní krok“ neplatí, protože pokročilé indexování kopíruje i při konstantním kroku (tabulka to sama říká). Nově „může vzniknout *jen tehdy*“ + „řez podmínku splní vždy, pokročilé indexování a maska vracejí kopii vždy“. Odpovídající odrážku Shrnutí jsem srovnal.
- **B05 🪤 chained indexing.** Formulace „`data[idx] += 1` se přeloží na jedno `__setitem__`“ byla nepřesná. Nově: přeloží se na `data[idx] = data[idx] + 1` a zapíše přímo do `data`.
- **B06 §3, reziduum `solve`.** „mělo by být řádu strojového epsilon“ neodpovídalo výstupu (6,3 · 10⁻¹³ pro n = 2000). Nově „zhruba `n · ε` (pro n = 2000 asi 10⁻¹³)“.
- **B06 závěr Hilbertova cvičení.** Text tvrdil „κ ≈ 10¹³ mezi n = 10 a 11“ a „reziduum řádu 1e-16“, které tabulka nevypisuje. Nově: κ ≈ 10¹³ ↔ n = 10, pravidlo popisuje nejhorší případ, skutečný práh vyšel n = 11. K reziduu je odkaz na buňku s n = 8 a ověřil jsem, že pro všechna n = 2…14 je ≤ 6 · 10⁻¹⁶. Přidal jsem `solution-note`: chyba u n = 11 je jen 1,1 · 10⁻³, s jiným BLAS může vyjít práh 12 (kontrola to toleruje). Pokles `cond` u n = 14 je artefakt.
- **B06 💬 „tři způsoby, jak to může být špatně“.** Nezávislá kontrola slibovala, že „ukáže všechny tři problémy“, ale `inv` od normálních rovnic neoddělila. Přidal jsem sloupec „normální rovnice + `solve`“. Výstup teď ukazuje všechny tři zvlášť: `lstsq` 1,6 · 10⁻¹⁰ | normální rovnice 2,8 · 10⁻⁵ | `inv` 7,5 · 10⁻³ na [0, 3], na [0, 1] `fit_poly` odmítne dobře řešitelnou úlohu. Text zálohy a „Co čekáme“ jsem srovnal s výstupem.
- **KT1 varianta A, klíč úlohy 2.** Tvrdil, že rozdíl odmocnin „přijde asi o 5 z 16 platných číslic“. Ve skutečnosti mu zbude jen asi 5 správných číslic (relativní chyba 7,6 · 10⁻⁶). Opraveno a doplněny přesné vytištěné hodnoty.
- **KT1 varianta C, úloha 8** používala `map(lambda …)` a `map` se v B02–B04 v2 neučí. Nahradil jsem ji generátorovým výrazem `(v * 2 for v in [1, 2, 3])`; výstup i pointa (`in` spotřebuje část iterátoru) zůstávají.
- **KT1 ukázka, hlavička** si odporovala („na papíře (nebo na zamčeném počítači) … bez počítače“). Sjednotil jsem ji s variantami: na papíře, bez poznámek, bez počítače, bez AI.

### Čeština a formát
- Desetinná čárka a tečka podle §4.8: KT1 A/C „0.5 b“, „1.5 b“ → „0,5 b“, „1,5 b“. B05 „včetně 0.4“, hmotnosti částic v úloze 10 a čísla v 05x §3 jsem dal do backticků jako pythonovské hodnoty. B06 „1e-7“, „1e-8“, „1e-16“ v prose → 10⁻⁷, 10⁻⁸, 10⁻¹⁶. Úlohy B06 „pod 1e-12“ → 10⁻¹². Úloha 7 B06: vzorec dat jsem dal do kódu, šum „σ = 0,1“. DU3 poznámka „0 → 1.5“ → „0 → 1,5“.
- DU3, instrukce k odevzdávání: emoji 🧑‍🏫 uprostřed odrážky (mimo hlavičku, §4.1) → „režim AI jako tutor“, stejně jako DU2.
- 06x: „tridiagonální matici z bloku 6“ (napsané v doplňku bloku 6) → „z hlavního notebooku (→ 06 §4)“.

### Ověřeno bez nutnosti změny
- Všechna čísla v prose B05/B06 sedí s výstupy, např. rychlost 50–200× (naměřeno 190×), 21! přeteče, kopie 100 MB „jednotky ms“ (5,8 ms), MSE 0,16 vs 0,01, float32 součet o 9 % vs 10⁻⁷, ddof 33 %/0,1 %, timing `solve`/`inv` ≈ 3×, `eigh` na nesymetrické matici 1,38/3,62, Hilbert κ tabulka, `vectorize` ≈ cyklus a `np.where` ≈ 30× rychlejší.
- NEP 50 tvrzení včetně ⚠️ Verze o NumPy 1.x. `np.trapz` ani `np.in1d` v 2.5.4 neexistují.
- KT1: všech 28 úryvků (ukázka + A, B, C) spuštěno, výstupy a typy výjimek odpovídají klíčům. Numerické úlohy (krácení, `isclose`, 2⁵³) přepočítány. Každá položka je řešitelná z B02–B04 v2: aliasy, mělká kopie, n-tice s `+=` (B02 §1), `for … else`, `isclose`/`abs_tol`, krácení (B02 §2–3), `try/except/else/finally`, generátory, `zip`, vyčerpání iterátoru (B03 §1–2), LEGB, `nonlocal`, pozdní vazba, měnitelná výchozí hodnota (B04 §1). Výjimkou byl `map` ve C8, který je opravený.
- DU3: hlavička a instrukce odpovídají `docs/odevzdavani.md` (termín neděle 8. týdne, příkazy pytest, 2 min, obhajoba, strop 40 b). Spec ↔ kostra ↔ viditelné testy (20) ↔ skryté testy ↔ master jsou konzistentní, master projde 33/33 (viditelné + skryté).
- Odkazy `(→ 05 §n)` / `(→ 06 §n)` z B07, B08, B09, B11 a `projekt/temata.md` míří na správné sekce, i po přesunu `keepdims` (B07 cituje „broadcasting a redukce (→ 06 §1–2)“).

## Časový plán

Heuristika §2 (`0,5·slova/130 + 0,8·kódové buňky + 2·🔮/🪤 + minuty ✏️`). U 💬 počítám navíc asi 3 min reálné režie (zadání promptu, čekání, diskuse); heuristika ji nezahrnuje.

**B05 (blok s KT1, cíl 80 min):**

| sekce | heuristika | plán outline | poznámka |
|---|---|---|---|
| §1 Anatomie pole a dtype (+ ✏️ 6, + 💬) | 29,8 (+3 za 💬) ≈ 33 | 25 | 💬 přesunuta sem ze §3 |
| §2 Vytváření polí | 6,4 | 15 | |
| **část A (20–60)** | **≈ 39** | 40 | |
| §3 Indexování a masky (+ ✏️ 7) | 18,0 | 20 | |
| §4 Pohled, nebo kopie? (+ ✏️ 10) + Shrnutí | 25,3 | 20 | |
| **část B (70–110)** | **≈ 43** | 40 | o 3 min víc, v mezích odhadu |
| celkem | 80,7 (+3 💬) | 80 | |

Bez přesunu 💬 by byla část A ≈ 35 a část B ≈ 47 min. Úlohy B05: jádro 5 + 10 + 6 + 8 + 7 + 8 = **44 min** (≤ 45). Doba běhu hlavního notebooku 4,2 s.

**B06 (cíl 95 min):**

| sekce | heuristika | plán outline |
|---|---|---|
| §1 Broadcasting (+ ✏️ 5, ✏️ 8) | 31,3 | 25 |
| §2 ufunc a redukce (+ ✏️ 7) | 24,3 | 20 |
| §3 Lineární algebra (+ ✏️ 8, + 💬) | 20,8 (+3) ≈ 24 | 35 |
| §4 Rozklady + Shrnutí | 10,4 | 10 |
| celkem | 88,0 (+3) ≈ 91 | 90 (5–105) |

Celkem se B06 vejde, ale přestávka podle outline (50–60) by přišla uprostřed §2. Doporučuji **přestávku až po ✏️ 3 na konci §2**: úvod 0–5, §1 5–37, §2 37–60, přestávka 60–70, §3 70–94, §4 94–105, úlohy 105–165, závěr (DU3) 165–180. Úlohy B06: jádro 12 + 8 + 7 + 6 + 6 + 10 = **49 min**. Doba běhu 2,5 s.

## Ponecháno záměrně
- 4 sekce v obou hlavních notebookech (§4.2 doporučuje 5–7). Outline určuje 4 a outline má pro obsah přednost.
- B05 ✏️ 1 zkouší dtype a `strides`, ne tvar (outline: „dtype a tvar“). Kroky v paměti jsou jádro bloku a tvary procvičuje B06 ✏️ 1.
- Některé ⚠️ **Záměrná chyba** z outline (zubatý seznam, nesladitelná indexová pole v B05 §2/§3) jsou jen větou v prose, ne buňkou. Šetří to čas a chyba je popsaná přesně.
- Kontrola úlohy 6 v B05 bere hodnotu `np.array([np.nan]).astype(int)` napevno jako „nedefinováno“ (výsledek závisí na procesoru). To je správně.
- Obě zálohy 💬 nejsou skutečné záznamy. Jejich `solution-note` „nahraď po testovacím kole“ jsem ponechal.
- Rozpočet kreditů: B05 ≈ 3, B06 ≈ 3 (vyučující 1 ukázka + úloha 🧑‍🏫 + vysvětlování), v limitu §3.4.

## Pro jiné rozsahy
- `_rework/v2/outlines/block_06.md`, časový plán: přestávku posunout za §2 (viz výše). `block_05.md`: 💬 je nově v §1. Outline jsem neupravoval.
- `curriculum_v2.md` §2, heuristika: v praxi se počítají jen 🔮/🪤 (podle auditu v1), ne všechny boxy, a 💬 se nepočítá. Stálo by za to to v textu zpřesnit, aby recenzenti různých bloků počítali stejně.

## Rozhodnutí pro vyučujícího
1. **Přestávka v B06** po §2 (asi 60. minuta) místo 50. minuty, aby §1 a §2 nebylo nutné rozdělovat.
2. **B05 část B** vychází asi o 3 min delší než 40 min. Když nestihneš, Shrnutí nech na studentech a `%timeit big.copy()` jen okomentuj.
3. **Hilbertovo cvičení:** práh `n_first_bad` je na hraně (1,1 · 10⁻³ u n = 11). Na jiném hardwaru může vyjít 12, kontrola to přijme a prose to říká.
4. **KT1 „zamčený počítač“:** z ukázky jsem ho odstranil, aby souhlasila s variantami („bez počítače“). Pokud chceš variantu na počítači, doplň ji jednotně do ukázky i variant.
5. **KT1 C8** je nově s generátorovým výrazem (místo `map`). Pokud chceš `map` zkoušet, je potřeba ho zařadit do B03.

## Ověření
- `tools/run_notebooks.py Week_05 _solutions/Week_05 Week_06 _solutions/Week_06 --check-clean`: 12/12 OK.
- `strip_solutions.py --check` pro Week_05 i Week_06: OK.
- DU3: master viditelné i skryté testy 33 passed, veřejná kopie 20 testů se nasbírá.
- `ruff check` na všech čtyřech složkách: čisté.
- Audit emoji: jen sada §4.1 na povolených místech. Žádné zakázané API mimo boxy ⚠️ a Shrnutí.
- Žádné zbloudilé `tmp/`, `__pycache__` ani `.pytest_cache`.
