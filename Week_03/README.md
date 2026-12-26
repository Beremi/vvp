# 03 · Úlohy: iterace, výjimky, ověřování

**Úlohy 1–7, ≈ 50 min.** Výklad najdeš v `kurz/Week_03/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_03 || cp -r kurz/Week_03 cviceni/
cd cviceni/Week_03
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [safe_log.py](safe_log.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🚫 Odhadni výstup

[u01.py](u01.py) · `python u01.py`

U každého výrazu **bez spouštění** napiš, co vrátí, jako text ve tvaru, v jakém by ho vypsal `repr` (např. `"[1, 2]"`, `"True"`). Pokud podle tebe skončí výjimkou, napiš jen její jméno (např. `"ValueError"`). Kontrola výrazy spustí a řekne, které odhady nesedí.

| klíč | kód |
|---|---|
| `a` | `g = (x * x for x in range(3))`, pak `list(g)` a **znovu** `list(g)` – co vrátí to druhé? |
| `b` | `all([])` |
| `c` | `list(zip([1, 2, 3], "ab"))` |
| `d` | `sorted("bca")` |
| `e` | `{x % 3 for x in range(10)}` |
| `f` | `next(iter([]))` |

<details><summary>Vysvětlení</summary>

- `a`: generátor je jednorázový; první `list(g)` ho vyčerpá, druhé vrátí `[]`.
- `b`: `all` hledá protipříklad; v prázdném seznamu žádný není → `True` (`any([])` je `False`).
- `c`: `zip` skončí s **nejkratším** vstupem; neshodu délek odhalí jen `strict=True`.
- `d`: `sorted` přijme cokoli iterovatelného a vrátí vždy **seznam**, tady seznam znaků.
- `e`: množina zbytků po dělení třemi → `{0, 1, 2}`.
- `f`: prázdný iterátor nemá další prvek → `StopIteration`.

</details>

## 2. 🤝 Newtonovy iterace jako generátor

[u02.py](u02.py) · `python u02.py`

1. Napiš nekonečný generátor `newton_sqrt_iter(a)`, který vydá $x_0 = a$ a pak iterace $x_{k+1} = (a/x_k + x_k)/2$.
2. Napiš `converged(iterates, a, tol, max_iter=100)`, která prochází iterace a vrátí dvojici `(x, k)`: první iteraci s $|x^2 - a| <$ `tol` a její index $k$. Když kritérium nesplní žádná z prvních `max_iter` iterací, vyhoď `RuntimeError`.

Kontrola ověří výsledek pro $a = 2$, `tol = 1e-12` proti `math.sqrt` a známému počtu kroků.

**Před návrhem kódu** dohodni, jestli se počáteční odhad započítá do limitu, a uveď případ s vyčerpáním limitu. Při práci s chatem nejdřív napiš vstupy, výstupy a omezení. Návrh posuď a vlož ručně. Výsledek vysvětli bez chatu.

**Moje kontrola** · vstup … · očekávání a jeho zdroj … · výsledek …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a nebo odmítl/a a proč …

## 3. 🚫 Druhá derivace a nejlepší krok

[u03.py](u03.py) · `python u03.py`

Druhou derivaci odhadne $D^2_h f(x) = \dfrac{f(x+h) - 2f(x) + f(x-h)}{h^2}$. Pro druhou derivaci se znovu odečítají blízké hodnoty, tentokrát se dělí $h^2$. Malý krok proto může výsledek zhoršit ještě výrazněji.

1. Napiš `d2_central(f, x, h)`.
2. Spočítej chyby pro $f = \exp$, $x = 0{,}5$ (přesně $f''(0{,}5) = e^{0{,}5}$) a $h = 10^{-k}$, $k = 1, \dots, 8$; vypiš tabulku a programově najdi `best_k2`.
3. Do `zapis.md` napiš 2–3 věty: proč je optimum jinde než u první derivace ve výkladu (→ 03 §3)? Opři se o tabulku a všimni si dělení $h^2$.

Kontrola ověří, že nejlepší $h$ leží v $[10^{-5}, 10^{-3}]$ a že pro $f = x^2$ vychází druhá derivace 2.

**Tvoje vysvětlení:** *(doplň)*

## 4. 🧑‍🏫 Polykání výjimek

[u04.py](u04.py) · `python u04.py`

> **AI past.** Tento kód napsal asistent na zadání „Spočítej průměr naměřených hodnot. Data jsou řetězce z CSV, ať to nespadne.“ Běží, vypadá správně. Najdi chybu.

<details><summary>Kde je chyba</summary>

Holé `except: pass` tiše zahodí **každou** chybu – i hodnotu `"3,5"`, což je platné měření s desetinnou čárkou. Průměr tak vyjde ze tří hodnot místo čtyř (`2.0` místo `2.375`) a nikdo se nedozví, že se něco ztratilo. „Ať to nespadne“ je špatný požadavek: numerický kód má raději spadnout s jasnou zprávou než vrátit věrohodné, ale špatné číslo.

</details>

**Úloha.** Tutora se smíš zeptat, *proč* je holé `except` problém a jak vypadá hierarchie výjimek; kód piš sám/sama.

1. Doplň `mean_of_measurements_fixed(raw)`: hodnoty převádí funkcí `parse_number` (hotová, stejná jako ve společném cvičení ve výkladu, takže desetinná čárka projde). U nepřevoditelné položky vyhodí `ValueError`, v jehož zprávě je **index** položky.
2. Do `zapis.md` napiš 2–3 věty: proč je verze asistenta nebezpečná a kdy by bylo rozumné chybné položky přeskakovat (a co by funkce měla vrátit navíc).

Kontrola ověří průměr čtyř platných hodnot a `ValueError` s indexem pro `"n/a"`.

**Tvoje vysvětlení:** *(doplň)*

Použití AI: …

## 5. 🚫 Rozbij a oprav kontrolovaný výpočet

[u05.py](u05.py) · `python u05.py`

Skript obsahuje odhad derivace a krátkou kontrolu proti známé derivaci sinu.

1. Spusť ji a přečti, co kontroluje.
2. Ve své kopii ve jmenovateli změň `2 * h` na `h`. Skript spusť znovu a přečti zprávu aserce.
3. Vrať vzorec zpět. Do `zapis.md` napiš, proč kontrola chybu odhalila a proč by samotný výpis čísla nestačil.

**Výpis selhání a tvůj komentář:** *(doplň)*

## 6. 🤖 Hodnota i varování

**Úprava** [safe_log.py](safe_log.py) · **ověření** `python check.py`

Po doplnění spusť například `python safe_log.py 2.5`. Změň vstup a předem odhadni, co se změní na výstupu. Popis argumentů vypíše `python safe_log.py --help`.

Napiš `safe_log(x)`, která pro $x > 0$ vrátí `math.log(x)`, pro $x \le 0$ vrátí `math.nan` **a zároveň** vydá varování `RuntimeWarning` (→ 03 §3). Takovou smlouvu volíme pro naši funkci. Přímo `np.log(0.0)` by vracel záporné nekonečno. Kontrola zachytí varování pomocí `warnings.catch_warnings(record=True)`.

**Rozsah a vlastní zkouška.** Napiš dvě věty o chování funkce na hranici a za ní. Povol změnu jen těla `safe_log`. Vedle průchodu kontrol vyzkoušej další kladný vstup a zkontroluj také počet hlášení při tomto volání. Zprávu v terminálu a skutečné varování lze snadno zaměnit.

<details><summary>Varianta bez agenta · návrh k recenzi</summary>

Návrh pro neplatný vstup vypíše na obrazovku „RuntimeWarning“ a vrátí `nan`. Posuď, jak to pozná volající program. Doplň vlastní verzi podle ukázky varování z výkladu.

</details>

**Před změnou** · vstup a očekávání včetně důvodu … · povolený zásah … · co bude důvodem k odmítnutí …

**Po změně.** Co přesně musí být kromě návratové hodnoty pozorovatelné a jak jsi to zjistil/a?

Moje pozorování … · rozhodnutí a důvod …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a a jak jsem to ověřil/a …

## 7. 🧑‍🏫 Comprehension s tutorem

[u07.py](u07.py) · `python u07.py`

Zkus výraz přečíst sám/sama nebo požádej tutora o vysvětlení, třeba „Vysvětli mi krok po kroku, co dělá `{k: [x for x in v if x % 2] for k, v in d.items()}` a v jakém pořadí se vyhodnocuje. Nepiš mi kód.“ Pak výraz sám/sama přepiš do obyčejných cyklů `for` ve funkci `odd_values_loops(d)`. Kontrola porovná obě verze i očekávaný slovník. Použití cyklů si prohlédni přímo v kódu.

Použití AI: …

## Navíc (doma)

### 8. 🚫 Fibonacciho generátor

[u08.py](u08.py) · `python u08.py`

Napiš nekonečný generátor `fibonacci()` ($0, 1, 1, 2, 3, 5, \dots$) a funkci `first_n(gen, n)`, která z libovolného iterátoru vrátí seznam prvních `n` prvků (použij `itertools.islice`). Kontrola porovná prvních 10 členů se známým seznamem.

### 9. 🚫 Identity jako kontroly

[u09.py](u09.py) · `python u09.py`

Funkce `heron_sqrt(a)` ve skriptu počítá odmocninu Heronovou metodou (podobně jako v bloku 2). Nevěř jí. Napiš **aspoň tři** `assert`y, které ji ověří **bez** jiné implementace odmocniny:
- identitu $\left(\sqrt{a}\right)^2 \approx a$ pro řádově různá $a$,
- multiplikativitu $\sqrt{ab} \approx \sqrt{a}\,\sqrt{b}$,
- monotonii: pro rostoucí $a$ roste i výsledek (pomůže `itertools.pairwise`).

Tolerance vol relativní (→ 02 §2).

### 10. 🚫 Tabulka do CSV a zpět

[u10.py](u10.py) · `python u10.py`

Zapiš do `tmp/tabulka.csv` hlavičku `n,n2,sqrt_n` a řádky $n, n^2, \sqrt n$ pro $n = 1, \dots, 20$. Použij `csv.writer`, soubor otevři s `newline=""` a `encoding="utf-8"` a $\sqrt n$ formátuj jako `f"{x:.10g}"` (jak na to, ukazuje doplněk `03x_doplnek_soubory.ipynb`). Pak soubor načti přes `csv.reader` do seznamu trojic `(int, int, float)` s názvem `table`. Kontrola ověří hlavičku, počet řádků a hodnoty.

### 11. 🚫 Transpozice a zploštění

[u11.py](u11.py) · `python u11.py`

Matice je seznam řádků. Napiš `transpose(m)` **vnořenou** list comprehension (bez `zip`) a `flatten(m)`, která vrátí všechny prvky po řádcích v jednom seznamu. Kontrola porovná transpozici se `zip(*m)`.

## Výzva

### 12. 🚫 Řada pro $e$

[u12.py](u12.py) · `python u12.py`

$e = \sum_{k=0}^{\infty} \frac{1}{k!}$. Napiš `e_series(eps)`, která sčítá členy $1/k!$ od $k = 0$, dokud je člen $\ge$ `eps`, a vrátí dvojici `(součet, počet_sečtených_členů)`. Další člen počítej z předchozího dělením, ne voláním `math.factorial`.

Vypiš počet členů a chybu `součet - math.e` pro `eps` $= 10^{-6}, 10^{-12}, 10^{-16}, 10^{-20}$. Proč se chyba pod určitou hodnotou už nezmenší, ať zvolíš `eps` jakkoli malé? Jak velká je ta hodnota v porovnání s `math.ulp(math.e)`?

## Co dál

- **DU1 „Tři cesty k π“** je zveřejněný (termín: neděle 5. týdne). Ještě dnes zkopíruj `kurz/Week_03/DU1` do svého repozitáře `vvp-DU`, otevři `DU1/du1.py` a pushni první rozpracovanou verzi. Využiješ Heronovy iterace, tabulky s f-stringy a konečné diference z tohoto bloku.
- Blok 4: funkce, uzávěry a třídy.
