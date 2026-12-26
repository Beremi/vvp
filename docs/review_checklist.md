# Checklist pro review: čtení kódu, který jsi nenapsal/a

Kód od asistenta, agenta, spolužáka nebo z internetu čti tak, jako bys ho měl/a podepsat.
Za odevzdaný kód odpovídáš ty ([pravidla AI](pravidla_AI.md), §7).

**Postup.** (1) `git diff --stat` a `git diff`: co všechno se změnilo. (2) Přečti každý řádek a u
nejasného si nech vysvětlit *proč*, ne *co*. (3) Před spuštěním si **odhadni** výsledek na malém
vstupu, pak spusť. (4) Napiš aspoň jednu vlastní kontrolu s nezávislým orákulem
([ověřovací checklist](overovaci_checklist.md)). (5) Rozhodni: převzít / upravit / odmítnout,
a zapiš to do AI logu.

**Předání bez chatu.** Dokáže někdo druhý ze skriptů a zápisu najít vstup, změněnou funkci, důkaz správnosti a omezení závěru? Před spuštěním prohlédni i příkazy. Nepovoluj přístup ke klíčům, k originálu kurzu ani nevyžádanou instalaci.

## 1. Rozsah změny

- [ ] Prošel/prošla jsem `git status --short`, nové soubory a po `git add` také `git diff --cached`.

- [ ] Mění se jen to, co bylo v zadání? Žádné přejmenování, „úklid“ ani nové soubory navíc.
- [ ] Zůstaly dodané kontroly, tolerance a zadání beze změny? Co se změnilo v prostředí?
- [ ] Nepřibyla nová závislost? (A pokud ano, existuje opravdu na PyPI a je potřeba?)

## 2. Kontrakt funkce

- [ ] Odpovídá signatura zadání (názvy, pořadí, výchozí hodnoty, typy)? Sedí docstring s kódem?
- [ ] Co funkce vrací ve všech větvích? (Zapomenutý `return` → `None`.)
- [ ] Jak se chová na okrajích: prázdný vstup, n = 1, nula, záporná čísla, `nan`?
- [ ] Neplatný vstup → srozumitelná výjimka, ne tichý nesmysl.

## 3. Tvary a datové typy

- [ ] Jaký `shape` a `dtype` má každý mezivýsledek? Projdi to pro malý vstup (n = 3).
- [ ] Broadcasting: nesčítá se omylem `(n,)` s `(n, 1)` na `(n, n)`?
- [ ] `axis` u redukcí je ten správný? `keepdims` tam, kde se dál broadcastuje?
- [ ] Celočíselné pole tam, kde má být float (`np.zeros(n, dtype=int)` a pak přiřazení `0.5` → 0)?
- [ ] Přetečení u `int64`/`uint8`, ztráta přesnosti ve `float32`, NEP 50.

## 4. Pohledy, kopie a vedlejší efekty

- [ ] Nemění funkce svůj vstup? (`x[...] = …`, `x += …`, `x.sort()` na argumentu.) Ověř kopií
  vstupu před voláním a `np.testing.assert_array_equal` po něm.
- [ ] Řez je pohled, fancy indexing a maska vytvářejí kopii: zapisuje se tam, kam autor myslel?
- [ ] Měnitelná výchozí hodnota argumentu (`def f(x, cache=[])`) → `None` a vytvoření uvnitř.
- [ ] Globální stav: `plt.rcParams.update`, `np.random.seed`, změna pracovního adresáře, `warnings.filterwarnings("ignore")`.

## 5. Numerika

- [ ] Žádné `==` na floatech; tolerance jsou zdůvodněné (ne `rtol=1e-3` „aby to prošlo“).
- [ ] `np.linalg.solve`/`lstsq` místo `inv(A) @ b`; `eigh` pro symetrické matice; `svd` vrací `Vh`.
- [ ] Katastrofické krácení, přetečení `exp`, `log(1+x)` → `log1p`, sčítání velkého počtu členů.
- [ ] Tuhá ODR → implicitní metoda (`Radau`, `BDF`, `LSODA`); `rtol`/`atol` u `solve_ivp` nastavené.
- [ ] Polynom vysokého stupně přes Vandermondovu matici (špatná podmíněnost); interpolace vs. fitování.
- [ ] Je uveden očekávaný řád konvergence a je ověřený?

## 6. Aktuálnost API (Python 3.12, NumPy 2.5, SciPy 1.18, Matplotlib 3.11, pandas 3.1)

- [ ] Žádné `np.trapz`, `np.in1d`, `np.row_stack`, `np.float_`, `np.NaN`, `np.Inf`, `np.random.seed`/`rand`.
- [ ] Žádné `scipy.fftpack`, `csr_matrix` (→ `csr_array` a `@`), `odeint`, `interp1d`, `simps`, `cumtrapz`.
- [ ] Matplotlib: `matplotlib.colormaps[...]` místo `get_cmap`, objektové API, `layout="constrained"`.
- [ ] pandas 3: žádné řetězené přiřazení `df[df.a > 0]["b"] = …` (Copy-on-Write); `.loc[maska, "b"] = …`.
- [ ] Při pochybnosti spusť s `python -W error::DeprecationWarning`.

## 7. Zpracování chyb

- [ ] Žádné holé `except:` ani `except Exception: pass`, které schovají chybu.
- [ ] Zachytává se konkrétní výjimka a jen tam, kde se s ní dá něco rozumného udělat.
- [ ] Hlášky jsou česky a říkají, co je špatně a jaká hodnota byla čekána.

## 8. Kontroly v terminálu

- [ ] Ověřuje kontrola i hodnotu, ne jen tvar a typ?
- [ ] Je očekávaný výsledek nezávislý na výstupu ověřovaného kódu?
- [ ] Jsou tolerance zdůvodněné a dodané kontroly beze změny?
- [ ] Projdou kontroly v samostatném procesu bez předchozích výsledků v `tmp/`?

## 9. Výkon

- [ ] Je tvrzení o zrychlení podložené měřením před a po (`vvp.bench`, `%timeit`)?
- [ ] Je rychlá verze ověřená proti pomalé (`assert_allclose`)?
- [ ] Numba/Cython/paralelismus jen tam, kde profil ukázal úzké hrdlo.

## 10. Čitelnost a jednoduchost

- [ ] Je řešení tak jednoduché, jak to jde? Žádné třídy, abstrakce a konfigurace navíc.
- [ ] Pojmenování odpovídá významu; žádná magická čísla bez komentáře.
- [ ] Příkazy, vstupy a závěry jsou v `zapis.md`. Z kódu jsou patrné kroky výpočtu.
- [ ] Sám/sama jsem znovu spustil/a výpočet a kontroly v terminálu.

## 11. Hranice Python ↔ nativní kód (doplněk `11x_doplnek_cython_nativni.ipynb`: ctypes, cffi, Cython)

Při převzetí rozhraní zkontroluj, jak si Python a nativní kód předávají data.

- [ ] **dtype a velikost prvku** sedí s typem v C: `double` ↔ `float64`, `float` ↔ `float32`,
  `int32_t` ↔ `int32`, `size_t` ↔ `c_size_t` (ne `c_int`, ne `long` naslepo). Nikde tichý převod.
- [ ] **Souvislost a pořadí:** C čeká C-order (po řádcích), Fortran F-order. Řez nebo `.T` není
  souvislé → kontrola (`flags["C_CONTIGUOUS"]`), nebo vědomá kopie (`np.ascontiguousarray`).
- [ ] **Rozměry** se předávají explicitně a obal je kontroluje proti tvarům polí (funkce v C je neověří;
  kratší pole = čtení mimo paměť).
- [ ] **Vlastnictví a životnost:** kdo alokuje výstup a kdo paměť uvolňuje; ukazatel nesmí přežít pole
  (`ffi.from_buffer`, žádná holá adresa dočasného pole).
- [ ] **Chybové stavy:** návratové kódy z C se převádějí na výjimky v Pythonu, nikdy se neignorují.
- [ ] **GIL a vlákna:** dlouhé volání může GIL uvolnit (Cython `with nogil`; `ctypes` ho uvolňuje sám),
  jen když nesahá na objekty Pythonu; funkce v C musí být bezpečná pro vlákna, pokud ji voláš z více vláken.
- [ ] **Kontrola hranice:** špatný dtype, nesouvislé pole, prázdné pole, nesouhlasné tvary → buď správný
  výsledek, nebo výjimka. Nikdy tichý nesmysl.
