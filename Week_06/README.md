# 06 · Úlohy: broadcasting, redukce a lineární algebra

**Úlohy 1–5, ≈ 45 min.** Výklad najdeš v `kurz/Week_06/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_06 || cp -r kurz/Week_06 cviceni/
cd cviceni/Week_06
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [reductions.py](reductions.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🤝 Vektorizuj

[u01.py](u01.py) · `python u01.py`

Funkce `*_loop` jsou referenční implementace. Napiš verze **bez pythonovských cyklů**:
- (a) `cauchy(x, y)` – Cauchyho matice `C[i, j] = 1 / (x[i] − y[j])`;
- (b) `to_polar(P)` – z kartézských souřadnic `(n, 2)` pole `(n, 2)` se sloupci `r` a `φ` (`np.hypot`, `np.arctan2`);
- (c) `standardize(X)` – každý sloupec posuň na průměr 0 a vyděl jeho směrodatnou odchylkou (`ddof=0`);
- (d) `outer(a, b)` – vnější součin přes broadcasting.

Kontrola porovná výsledky s referencemi (`rtol=1e-12`) a `outer` s `np.outer`.

**Před návrhem kódu** urči tvar každého výsledku a vyber nestejně dlouhé vstupy, které odhalí omyl v broadcastingu. Při práci s chatem nejdřív napiš vstupy, výstupy a omezení. Návrh posuď a vlož ručně. Výsledek vysvětli bez chatu.

**Moje kontrola** · vstup … · očekávání a jeho zdroj … · výsledek …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a nebo odmítl/a a proč …

## 2. 🚫 Histogram součtů dvou kostek

[u02.py](u02.py) · `python u02.py`

Nasimuluj `N = 100 000` hodů dvěma kostkami (`rng.integers`, semínko 42) a spočítej četnosti součtů 0 … 12 (pole délky 13) dvěma způsoby: `counts_bincount` pomocí `np.bincount` a `counts_at` pomocí `np.add.at`. Do `expected` spočítej očekávané četnosti součtů 0 … 12: pro součet `s` ∈ 2 … 12 je pravděpodobnost `(6 − |s − 7|) / 36`, jinak 0.

Kontrola ověří, že se obě metody shodují a že se četnosti od očekávaných neliší víc, než dovoluje náhoda.

Poměry získáš i bez pravděpodobnostních vzorců: vypiš si všech 36 uspořádaných dvojic a spočítej, kolik z nich dává každý součet. Statistický rozbor odchylek není součástí úlohy.

## 3. 🤖 Co znamená jedna položka výsledku

**Úprava** [reductions.py](reductions.py) · **ověření** `python check.py`

Po doplnění spusť například `python reductions.py --rows 3 --cols 2`. Změň vstup a předem odhadni, co se změní na výstupu. Popis argumentů vypíše `python reductions.py --help`.

Pro matici `X` a vektor `s` z argumentů funkce spočítej bez cyklů: `row_argmax` (index maxima v každém řádku), `col_mean` a `col_std` (průměr a směrodatná odchylka s `ddof=1` (dělí se `n − 1`) každého sloupce), `running_mean` (průběžný průměr: `running_mean[k] = mean(s[:k+1])`, pomocí `np.cumsum`) a `steps` (rozdíly sousedních prvků `s`). Kontrola porovná výsledky s cykly.

**Rozsah a vlastní zkouška.** Předem u každého výsledku napiš jeho tvar. Agent smí doplnit jen výpočet pěti redukcí ve funkci `summarize(X, s)`. Generátor, data i kontroly zachovej. V samostatném skriptu `vlastni.py` prověř význam os na vlastní malé obdélníkové tabulce. Nevystačíš s počtem prvků.

<details><summary>Varianta bez agenta · návrh k recenzi</summary>

Návrh počítá všechny statistiky přes jednu společnou osu a u směrodatné odchylky používá výchozí dělitel. Načrtni dva řádky se třemi sloupci a porovnej ruční výsledek pro jeden sloupec. Oprav návrh podle významu každého výstupu.

</details>

**Před změnou** · vstup a očekávání včetně důvodu … · povolený zásah … · co bude důvodem k odmítnutí …

**Po změně.** Který omyl by mohl zůstat skrytý na čtvercové matici? Jaká čísla jej odhalila?

Moje pozorování … · rozhodnutí a důvod …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a a jak jsem to ověřil/a …

## 4. 🚫 Soustava a reziduum

[u04.py](u04.py) · `python u04.py`

Sestav symetrickou pozitivně definitní matici `A = M.T @ M + n * I` pro náhodnou `M` (`n = 1000`) a vyřeš `A x = b` pomocí `np.linalg.solve`. Spočítej relativní reziduum `rel_res = ‖Ax − b‖ / ‖b‖`. Pak změř (`time.perf_counter`) dobu `solve` a dobu `np.linalg.inv(A) @ b` a ulož je do `t_solve` a `t_inv`.

Kontrola ověří symetrii, reziduum pod 10⁻¹² a že máš obě měření.

## 5. 🧑‍🏫 Tři chyby od asistenta

[u05.py](u05.py) · `python u05.py`

Asistent dostal zadání „Vyřeš soustavu, zkontroluj singularitu matice a zrychli výpočet funkce na poli“ a vrátil tři úryvky ve skriptu. Všechny běží a vypadají rozumně. U každého napiš **jedno měření nebo kontrolu**, který chybu prokáže, a výsledek ulož do uvedené proměnné:
- (a) `err_inv`, `err_solve`: relativní chyby řešení pomocí `inv(A) @ b` a `solve(A, b)` vůči `x_true`;
- (b) `cond_I`: číslo podmíněnosti matice, kterou `is_singular` označí za singulární;
- (c) `speedup`: kolikrát je `np.vectorize` rychlejší než obyčejný cyklus (`time.perf_counter`, pole `xs`).

Tutora se smíš zeptat, *proč* je některý postup špatný; co napsat, ti říkat nemá.

<details><summary>Kde jsou chyby</summary>

(a) `inv(A) @ b` u špatně podmíněné matice ztratí víc číslic než `solve` (a je pomalejší). (b) Determinant `0.01 · I₁₀` je 10⁻²⁰, ale matice je dokonale podmíněná (`cond = 1`); singularitu kontroluj `cond` nebo `matrix_rank`. (c) `np.vectorize` volá pythonovskou funkci pro každý prvek, výrazné zrychlení proto neočekávej; skutečná vektorizace: `np.clip(xs, 0, 1) ** 2`.

</details>

Použití AI: …

## Navíc (doma)

### 6. 🚫 SVD správně

[u06.py](u06.py) · `python u06.py`

Nejdřív projdi hotovou ukázku SVD (→ 06x §7). Rozklad si představ jako recept na složení matice; jeho teorii zde neodvozujeme. Pro matici `A` ze skriptu spočítej `U, S, Vh = np.linalg.svd(A, full_matrices=False)` a rekonstrukci `A_rec`. Pak pro `k = 1 … 5` spočítej pole `rank_k_errors`, kde `rank_k_errors[k - 1] = ‖A − A_k‖_F` pro aproximaci hodnosti `k` (`A_k` z prvních `k` singulárních trojic), a vypiš tabulku. Nakonec do `wrong_ok` ulož výsledek `np.allclose` pro „učebnicovou“ rekonstrukci `U @ np.diag(S) @ Vh.T`.

Kontrola ověří rekonstrukci, že chyba aproximace je rovna `sqrt(Σ_{i>k} σ_i²)` a že učebnicová verze neprojde.

### 7. 🚫 Nejmenší čtverce

[u07.py](u07.py) · `python u07.py`

Data `y = 1 - 2*x + 0.5*x**2 + šum` (šum s normálním rozdělením, σ = 0,1; 100 bodů na `[0, 3]`). Sestav Vandermondovu matici `V` (sloupce `1, x, x²`), odhadni koeficienty `c_lstsq` pomocí `np.linalg.lstsq` a `c_normal` z normálních rovnic. Vypiš `cond(V)` a `cond(V.T @ V)`. Kontrola ověří, že koeficienty jsou od pravdy blíž, než dovoluje šum.

Zadaný šum jen napodobuje nepřesná data. Statistický význam odhadu v připravené kontrole teď nepotřebuješ; pro další vlastní kontrolu zopakuj výpočet s nulovým šumem a známými koeficienty.

### 8. 🚫 `(n,)` vs `(n, 1)`

[u08.py](u08.py) · `python u08.py`

Měření `measured` přišla jako sloupec `(50, 1)`, model vrací `(50,)`. Funkce `mae_naive` počítá střední absolutní chybu a výsledek vypadá věrohodně. Napiš `mae_fixed(a, b)`, která nejdřív **ověří tvary** (`assert` s českou zprávou) a pak spočítá průměr `|a − b|`, a do `mae_correct` ulož správnou hodnotu – tvary sjednoť **před** voláním.

### 9. 🚫 Bez mezivýsledků (`out=`)

[u09.py](u09.py) · `python u09.py`

Spočítej `(A + B) * (−A / 2)` **na místě** – jen voláním ufunc s parametrem `out=` do polí `A` a `B` (žádné nové pole velikosti `A`). Výsledek má skončit v `A`.

### 10. 🚫 Hodnost

[u10.py](u10.py) · `python u10.py`

Spočítej `rank30 = np.linalg.matrix_rank(np.arange(30).reshape(5, 6))`. Pak **bez počítače** vysvětli, proč vyjde právě tolik.

*Tvoje vysvětlení:*

### 11. 🚫 Past v `eigh`

[u11.py](u11.py) · `python u11.py`

Pro nesymetrickou matici `N = [[1, 0], [4, 3]]` spočítej vlastní čísla pomocí `np.linalg.eig` (`lam_eig`, reálné části vzestupně) a pomocí `np.linalg.eigh` (`lam_eigh`). Vysvětli, odkud se vzala čísla z `eigh`. Kontrola ověří, že se liší, a zeptá se, kterou matici `eigh` ve skutečnosti rozložila.

## Výzva

### 12. 🚫 Vandermonde vs `Polynomial.fit`

[u12.py](u12.py) · `python u12.py`

Data `y = sin(x / 150) + šum` na `[0, 1000]` (200 bodů). Proložení polynomem stupně 12: (1) `res_raw` = norma rezidua `‖V c − y‖` pro surovou Vandermondovu matici (`x**j`) a `np.linalg.lstsq`; (2) `res_fit` = norma rezidua pro `Polynomial.fit` (blok 8). Vypiš i `cond(V)` a rozdíl vysvětli.

## Co dál

- **DU3** (spirála a Mandelbrot) právě vychází: zkopíruj `kurz/Week_06/DU3` do svého repozitáře a řeš `DU3/du3.py`, termín v neděli 8. týdne. **DU2** odevzdáváš tuto neděli.
- Příští blok: grafy a zadání grafu agentovi. Pohledy a kopie, broadcasting, tvary a masky se vracejí v DU3 a u ústních kontrol – zopakuj si společná cvičení z obou hlavních notebooků.
