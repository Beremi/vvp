# 05 · Úlohy: pole v paměti, indexování, pohled a kopie

**Úlohy 1–6, ≈ 45 min.** Výklad najdeš v `kurz/Week_05/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_05 || cp -r kurz/Week_05 cviceni/
cd cviceni/Week_05
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [normalize.py](normalize.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🚫 Kolik paměti

[u01.py](u01.py) · `python u01.py`

**Bez alokace** (jen výpočtem) urči, kolik **GB** (10⁹ B) zabere matice 20 000 × 20 000 typu `float64`, `float32` a `complex128` – výsledky ulož do slovníku `gb`. Do slovníku `fits` zapiš `True`/`False` podle toho, zda se samotná matice vejde do prostředí s celkovou pamětí 8 GB RAM (modelový příklad). Nakonec vzorec ověř skutečnou alokací menší matice `small` tvaru 2000 × 2000 (`float64`) a jejím `nbytes`.

Kontrola porovná velikosti s přesnými hodnotami a ověří tvar `small`.

**Poznámka.** Vejde se všechno – ale každá operace jako `A + B` nebo `A @ A` vytvoří další matici stejné velikosti. S `complex128` (6,4 GB) by paměť vyčerpal už první mezivýsledek.

## 2. 🤝 Konstrukce

[u02.py](u02.py) · `python u02.py`

Bez cyklů vytvoř:
- (a) `border`: matici 5 × 5 (`int`) s jedničkami na okraji a nulami uvnitř;
- (b) šachovnici 8 × 8 (`int`, `board[0, 0] == 0`) dvakrát: `board_slices` z `np.zeros` a přiřazení do řezů, `board_tile` pomocí `np.tile`;
- (c) `sub`: matici 5 × 5 s čísly 1, 2, 3, 4 na první poddiagonále (jinde nuly);
- (d) `inner`: 10 rovnoměrně rozložených hodnot z intervalu (0, 1) **bez** obou krajních bodů;
- (e) `m9`: matici 3 × 3 s čísly 0 … 8 a `m9_f32`: její kopii typu `float32`.

Kontrola porovná výsledky s pevně zadanými maticemi.

**Před návrhem kódu** načrtni si jednu matici, uveď tvar a typ a navrhni zkoušku nezávislosti kopie. Při práci s chatem nejdřív napiš vstupy, výstupy a omezení. Návrh posuď a vlož ručně. Výsledek vysvětli bez chatu.

**Vysvětli:** proč `Z[1::2, ::2] = 1` nastaví právě polovinu jedniček šachovnice a který druhý řez doplní zbytek? Proč přiřazení do řezu mění `Z`? A proč `inner` nedostaneš jako `np.linspace(0, 1, 10)` ani s `endpoint=False`?

*Tvoje odpověď:*

**Moje kontrola** · vstup … · očekávání a jeho zdroj … · výsledek …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a nebo odmítl/a a proč …

## 3. 🚫 Indexování

[u03.py](u03.py) · `python u03.py`

Pro `m = np.arange(30).reshape(5, 6)` vytvoř **jedním indexovým výrazem** každý z výsledků: `row3` (třetí řádek), `last_col` (poslední sloupec jako 1-D pole), `every_second_col` (každý druhý sloupec, začni prvním), `sub` (podmatice z řádků 0, 2, 4 a sloupců 1, 3 – použij `np.ix_`) a `rev_rows` (matice s řádky v opačném pořadí).

## 4. 🚫 Transpozice a diagonála

[u04.py](u04.py) · `python u04.py`

`a = np.zeros((3, 5))` a `t = a.T`. Do slovníku `predictions` napiš (jako řetězec), co podle tebe vyjde: `t.base is a` (`"True"`/`"False"`), `t.strides` (např. `"(8, 8)"`), zda `t.reshape(-1)` sdílí paměť s `a` (`"True"`/`"False"`) a co udělá `d = np.diag(A); d[0] = 100` pro matici `A` ze skriptu (`"změní A"`, `"nezmění A"`, nebo `"chyba"`).

Pak zapiš do kopií `A1` a `A2` na diagonálu hodnotu 100 **dvěma platnými způsoby**: do `A1` pomocí `np.fill_diagonal`, do `A2` přes `A2.flat` s vhodným krokem.

**Vysvětli pomocí offsetů:** proč `t.reshape(-1)` nesdílí paměť s `a`? Vypiš si offsety (v bajtech) prvních šesti prvků, které má `t.reshape(-1)` vyjmenovat.

*Tvoje vysvětlení:*

## 5. 🤖 Normalizace bez ztráty vstupu

**Úprava** [normalize.py](normalize.py) · **ověření** `python check.py`

Po doplnění spusť například `python normalize.py 3 7 5 11`. Změň vstup a předem odhadni, co se změní na výstupu. Popis argumentů vypíše `python normalize.py --help`.

Asistent dostal zadání „Napiš funkci, která přeškáluje data do intervalu [0, 1]“ a vrátil funkci `normalize` ve skriptu. Výsledek vypadá správně, ale funkce má vedlejší účinek.

1. Napiš `input_unchanged(func, x)`, která vrátí `True`, právě když volání `func(x)` **nezmění** pole `x` – to je tvá kontrola.
2. Doplň opravenou `normalize_fixed(x)`, která vrací nové pole, vstup nemění a funguje i pro celá čísla.

**Rozsah a vlastní zkouška.** Nejdřív napiš vlastní `input_unchanged` a proveď ji na původním návrhu. Ulož ji a teprve pak předej agentovi jen `normalize_fixed`. Pracuj s nekonstantními konečnými daty. Ověř i to, že při předání řezu většího pole zůstane jeho okolí a celé původní pole beze změny.

<details><summary>Varianta bez agenta · návrh k recenzi</summary>

Druhá verze „pro jistotu“ uloží `before = x`, provede původní výpočet na místě a porovná `before` s `x`. Zkus, zda by taková kontrola rozpoznala chybu. Pro opravu se vrať k pohledům a kopiím v §4.

</details>

**Před změnou** · vstup a očekávání včetně důvodu … · povolený zásah … · co bude důvodem k odmítnutí …

**Po změně.** Která dvě pole sdílela paměť? Uveď pozorování před a po volání a účinek celočíselného vstupu.

Moje pozorování … · rozhodnutí a důvod …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a a jak jsem to ověřil/a …

## 6. 🚫 Sémantika floatů

[u06.py](u06.py) · `python u06.py`

Do slovníku napiš, co výraz vrátí, **tak, jak by to vypsal `print`** (např. `"True"`, `"nan"`, `"0"`). Pokud NumPy kromě výsledku vypíše varování, přidej `" + varování"` (např. `"inf + varování"`). Je-li výsledek nedefinovaný (závisí na procesoru), napiš `"nedefinováno"` (případně s varováním). Pak pod kontrolu napiš ke každému výrazu jednu větu vysvětlení.

*Tvoje vysvětlení (jedna věta ke každému výrazu):*

## Navíc (doma)

### 7. 🚫 Reprodukovatelná náhoda

[u07.py](u07.py) · `python u07.py`

Vytvoř `rng = np.random.default_rng(42)` a z něj `samples`: 1000 čísel z normálního rozdělení se střední hodnotou 10 a směrodatnou odchylkou 2. Pak z **nového** generátoru se semínkem 42 vytvoř stejným voláním `samples_again`. Nakonec odhadni do `same_next` (`True`/`False`): bude `rng.random()` (další číslo z prvního generátoru) rovno `np.random.default_rng(42).random()`?

### 8. 🚫 Poloha maxima ve 2-D

[u08.py](u08.py) · `python u08.py`

Pro matici `R` ze skriptu najdi `pos` = dvojici `(řádek, sloupec)` jejího největšího prvku – bez cyklu, pomocí `np.argmax` a `np.unravel_index`.

### 9. 🚫 `+=` a datový typ

[u09.py](u09.py) · `python u09.py`

Pro `a = np.arange(3)` odhadni výsledek `a += 0.5` a `a = a + 0.5`: do slovníku zapiš `"chyba"`, nebo výsledný `dtype`.

### 10. 🚫 Strukturované pole

[u10.py](u10.py) · `python u10.py`

Strukturované datové typy najdeš v doplňku (→ 05x §1). Vytvoř pole `particles` s typem `[("name", "U10"), ("mass", "f8"), ("charge", "i1")]` a třemi částicemi (hmotnosti v kg): proton (`1.6726e-27`, `+1`), elektron (`9.109e-31`, `-1`), neutron (`1.6749e-27`, `0`). Pak (1) oprav hmotnost neutronu na `1.67493e-27` přiřazením do `particles["mass"]` s maskou podle jména (ne indexem 2); (2) vytvoř `by_mass` – částice seřazené podle hmotnosti vzestupně (`np.sort(..., order=...)`).

## Výzva

### 11. 🚫 Indexy sousedů na mřížce

[u11.py](u11.py) · `python u11.py`

Uzly čtvercové mřížky `n × n` očíslujeme po řádcích: `idx = np.arange(n * n).reshape(n, n)`. **Vodorovná hrana** spojuje uzel `(i, j)` s uzlem `(i, j + 1)`, **svislá** uzel `(i, j)` s `(i + 1, j)`. Napiš `grid_edges(n)`, která **jen pomocí řezů** (bez cyklů) vrátí čtyři 1-D pole: `left, right` (čísla uzlů na koncích všech vodorovných hran) a `up, down` (svislé hrany). Pořadí hran je po řádcích matice `idx`. Přesně tohle budeš potřebovat při sestavování řídkých matic v DU5.

## Co dál

- **DU1** odevzdáváš tuto neděli, na **DU2** pracuješ (termín v neděli 6. týdne).
- Příští blok: broadcasting, ufunc a lineární algebra; vyjde **DU3**. DU3 stojí na tabulce pohledů a kopií (→ 05 §4) – zopakuj si ji.
