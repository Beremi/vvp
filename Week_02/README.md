# 02 · Úlohy: objekty, čísla, funkce, chyby

**Úlohy 1–6, ≈ 50 min.** Výklad najdeš v `kurz/Week_02/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_02 || cp -r kurz/Week_02 cviceni/
cd cviceni/Week_02
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [factorial.py](factorial.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🚫 Odhadni výstup

[u01.py](u01.py) · `python u01.py`

U každého úryvku napiš do slovníku `predictions` přesně to, co vypíše `print`, například `"[1, 2]"` nebo `"True"`; výpis více hodnot odděl mezerou (`"-4 1"`). Když úryvek skončí výjimkou, napiš její název, například `"KeyError"`. Úryvky **nespouštěj**; kontrola je spustí za tebe a řekne, kde ses spletl/a.

| | Úryvek |
|---|---|
| a | `a = [1, 2]; b = a; b.append(3); print(a)` |
| b | `a = [1]; b = a; a += [1]; print(b)` |
| c | `t = (1, [2]); t[1].append(3); print(t)` |
| d | `a = [1, 2, 3]; s = a[:]; s[0] = 9; print(a)` |
| e | `print(type({}))` |
| f | `d = {(1, [2]): 1}; print(d)` |
| g | `print(0.1 + 0.2 == 0.3)` |
| h | `print(-7 // 2, -7 % 2)` |
| i | `print(round(0.5), round(1.5))` |
| j | `print(2**53 + 1 == 2**53, 2.0**53 + 1 == 2.0**53)` |

<details><summary>Vysvětlení</summary>

- **a** `[1, 2, 3]`: `b` je alias, `append` mění jediný seznam.
- **b** `[1, 1]`: `+=` u seznamu mění objekt na místě, alias to vidí.
- **c** `(1, [2, 3])`: n-tici změnit nejde, seznam v ní ano.
- **d** `[1, 2, 3]`: řez seznamu je kopie.
- **e** `<class 'dict'>`: `{}` je prázdný slovník, prázdná množina je `set()`.
- **f** `TypeError`: klíč musí být hashovatelný a n-tice se seznamem není.
- **g** `False`: 0,1, 0,2 ani 0,3 nejsou přesně reprezentovatelné.
- **h** `-4 1`: `//` zaokrouhluje dolů, `%` má znaménko dělitele.
- **i** `0 2`: `round` zaokrouhluje polovinu k sudému.
- **j** `False True`: `int` je přesný; float nad $2^{53}$ má rozestup 2, takže $+1$ se ztratí.

</details>

## 2. 🤖 Dvě cesty k faktoriálu

**Úprava** [factorial.py](factorial.py) · **ověření** `python check.py`

Po doplnění spusť například `python factorial.py 5`. Změň vstup a předem odhadni, co se změní na výstupu. Popis argumentů vypíše `python factorial.py --help`.

Výsledkem budou dvě funkce, `factorial_iter(n)` s cyklem a `factorial_rec(n)` s rekurzí. Pro záporné `n` mají obě vyvolat `raise ValueError("n musí být nezáporné")`. Kontrola porovná obě funkce s `math.factorial` pro `n = 0, …, 20` a zkusí `n = -1`.

**Rozsah a vlastní zkouška.** Nejdřív si na papíře napiš, co musí platit pro nulu, a proč jediný kladný příklad nestačí. Napiš cyklickou verzi. Agentovi předej jen rozhraní rekurzivní verze a požadavky na chyby, cyklickou označ jako neměnnou. V debuggeru sleduj volání pro malé číslo. Poznáš, kde se výpočet zastaví a která volání ještě čekají?

<details><summary>Varianta bez agenta · návrh k recenzi</summary>

Připravený návrh končí teprve při `n = 1` a jinak násobí číslem a volá funkci pro předchůdce. Najdi vstup, pro který krok směřuje od cíle. Zapiš opravenou variantu do příslušné funkce a porovnej ji s knihovnou.

</details>

**Před změnou** · vstup a očekávání včetně důvodu … · povolený zásah … · co bude důvodem k odmítnutí …

**Po změně.** Proč není shoda obou tvých funkcí sama o sobě dostatečná? Uveď vstup, průběh rekurze a nezávislou referenci.

Moje pozorování … · rozhodnutí a důvod …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a a jak jsem to ověřil/a …

## 3. 🤝 Prvních n prvočísel

[u03.py](u03.py) · `python u03.py`

Napiš pomocnou funkci `is_prime(k)` a funkci `first_primes(n)`, která cyklem `while` vrátí seznam prvních `n` prvočísel. Proč tu `for` přes `range` nestačí? Kontrola ověří `is_prime` na číslech 0–19, `first_primes(10)`, `first_primes(0)` a sté prvočíslo.

**Před návrhem kódu** urči, který malý vstup prověří hranici prvočíselnosti a kdy musí cyklus skončit. Při práci s chatem nejdřív napiš vstupy, výstupy a omezení. Návrh posuď a vlož ručně. Výsledek vysvětli bez chatu.

**Moje kontrola** · vstup … · očekávání a jeho zdroj … · výsledek …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a nebo odmítl/a a proč …

## 4. 🚫 Krácení v tabulce

[u04.py](u04.py) · `python u04.py`

Napiš `naive(x)` $= (1 - \cos x)/x^2$ a `stable(x)` $= 2\sin^2(x/2)/x^2$. **Nejdřív odhadni** a do `predicted_k` zapiš, od kterého $k$ bude naivní vzorec pro $x = 10^{-k}$ chybný o víc než 1 %. Pak vypiš tabulku pro $k = 1, \dots, 9$ (sloupce: $k$, naivní, stabilní, relativní chyba naivního vzorce vůči stabilnímu) a do `first_bad_k` ulož nejmenší $k$ s chybou nad 1 %.

Kontrola ověří oba vzorce, `first_bad_k` a napíše, jestli tvůj odhad sedí.

## 5. 🚫 Debugger: největší společný dělitel

[u05.py](u05.py) · `python u05.py`

Spusť `python -m pdb u05.py`. Příkazem `b gcd` nastav bod přerušení a přes `c` pokračuj. Příkaz `n` provede řádek, `p u` vypíše proměnnou a `q` ladění ukončí.

1. Zastav se na `u = a` také ve VS Code (Run and Debug → Python File). Krokuj pomocí F10 a ve Watch sleduj `u`, `w` a `u % w`.
2. Na `while w != 0:` nastav podmíněný bod přerušení `w == 0`. Kolikrát se program zastaví a jaké je v tu chvíli `u`?
3. Na stejný řádek nastav logpoint se zprávou `u={u}, w={w}`. Výstup z Debug Console přenes do `zapis.md`.

*Podmíněný bod přerušení (kolikrát, jaké `u`):* …

*Výstup logpointu:* …

## 6. 🧑‍🏫 Traceback a tutor

[u06.py](u06.py) · `python u06.py`

Skript má záměrně skončit výjimkou. Spusť jej a přečti si traceback odspodu. **Nejdřív bez AI** napiš: typ chyby, funkci a řádek, kde vznikla, a kde je skutečná příčina.

> **Záměrná chyba.** Skript skončí výjimkou – čti traceback odspodu.

*Typ chyby, místo vzniku, skutečná příčina:* …

Bez chatu sděl příčinu sousedovi a ověř ji v debuggeru. Pokud chceš vysvětlení, **teprve teď** se zeptej agenta `tutor` (prompt níže, vlož do něj traceback a kód). Zapiš jednu věc, kterou tutor tvrdil a kterou sis **ověřil/a** malým pokusem v kódu (třeba `type(...)` nějaké hodnoty).

```text
Mám tuto chybu (traceback níže) v kódu níže. Vysvětli mi, co znamená, ve které
funkci a proč vzniká a kde je její skutečná příčina. Neopravuj mi kód.

<traceback>
<kód tří funkcí>
```

*Co tutor tvrdil a jak jsem to ověřil/a:* …

Použití AI: …

## Navíc (doma)

### 7. 🚫 Spoření

[u07.py](u07.py) · `python u07.py`

Na začátku máš na účtu 0 Kč. Na konci každého roku banka připíše 9 % z aktuálního zůstatku a hned poté vložíš 12 000 Kč. Napiš funkci `years_to_target(target, rate, deposit)`, která vrátí, po kolika celých letech zůstatek poprvé dosáhne aspoň částky `target`. Spočítej to pro 1 000 000 Kč.

Nezávislá kontrola bez cyklu: po $n$ letech je zůstatek $12\,000 \cdot \frac{1{,}09^n - 1}{0{,}09}$ (součet geometrické řady). Podmínka $\ge 10^6$ dává $1{,}09^n \ge 8{,}5$, tedy $n \ge \ln 8{,}5 / \ln 1{,}09 \approx 24{,}8$.

### 8. 🚫 Průměr a rozptyl

[u08.py](u08.py) · `python u08.py`

Napiš `mean(values)`, `pvariance(values)` (populační rozptyl **dvouprůchodově**: nejdřív průměr, pak průměr čtverců odchylek) a `pvariance_one_pass(values)` jako průměr čtverců minus čtverec průměru. Porovnej všechny se `statistics.pvariance` na datech `[1, 2, 3, 4, 5]` a `[1e8 + 1, 1e8 + 2, 1e8 + 3]`.

### 9. 🚫 Sčítání

[u09.py](u09.py) · `python u09.py`

Pro $n = 10$, $100$ a $10^6$ porovnej čtyři způsoby, jak spočítat $n \cdot 0{,}1$: cyklus `total += 0.1`, `sum([0.1] * n)`, `math.fsum([0.1] * n)` a `n * 0.1`. Které výsledky se shodují a proč? Nápověda: přesný součet $n$ kopií floatu `0.1` je přesně $n \cdot$ `0.1`; `fsum` i násobení ho zaokrouhlí jen jednou. Kontrola ověří, že `fsum` a násobení dávají totéž.

*Které výsledky se shodují a proč:* …

### 10. 🚫 `is` vs. `==`

[u10.py](u10.py) · `python u10.py`

Vysvětli (2–4 věty), proč pro dva prázdné seznamy `a, b = [], []` platí `a == b`, ale ne `a is b`, a proč se na `None` ptáme `x is None`, ne `x == None`. Skript výsledky ukáže.

*Moje vysvětlení:* …

### 11. 🚫 Najdi chybu v kódu od asistenta

[u11.py](u11.py) · `python u11.py`

Tento kód napsal asistent na zadání „Napiš funkci `max_of_three(x, y, z)`, která vrátí největší ze tří čísel“. Běží a na třech zkouškách vrací správně.

1. Najdi vstup, na kterém funkce selže, a ulož ho do `failing_input` (trojice čísel). Nezkoušej náhodná čísla: rozmysli, kdy neplatí ani jedna ze tří podmínek.
2. Napiš opravenou funkci `max_of_three_fixed` bez vestavěné `max`.

Kontrola ověří, že původní funkce na `failing_input` opravdu selže (výjimkou nebo špatným výsledkem) a že tvoje oprava souhlasí s `max` pro všechna pořadí několika trojic, i se shodnými čísly.

<details><summary>Kde je chyba</summary>

Ostré nerovnosti selžou při **rovnosti** dvou největších hodnot: pro `(2, 2, 1)` neplatí žádná ze tří podmínek, `result` se nikdy nepřiřadí a `return result` skončí chybou `UnboundLocalError`. Na „náhodných“ číslech se rovnost skoro nevyskytne, proto chyba projde. Oprava: průběžné maximum (jako výše), nebo `>=` se strukturou `if/elif/else`; v praxi prostě vestavěné `max`.

</details>

## Výzva

### 12. 🚫 Hornerovo schéma

[u12.py](u12.py) · `python u12.py`

Polynom $p(x) = c_0 + c_1 x + \dots + c_n x^n$ lze vyhodnotit **Hornerovým schématem** $p(x) = c_0 + x\,(c_1 + x\,(c_2 + \dots + x\,c_n))$: stačí $n$ násobení a $n$ sčítání, žádné mocniny.

1. Napiš `polyval(coeffs, x)` (koeficienty od $c_0$) Hornerovým schématem.
2. Porovnej ho s naivním `naive_polyval` a s přesnou hodnotou `exact_polyval` (počítá se zlomky `Fraction`, tedy bez zaokrouhlení) ve dvou situacích: (a) náhodné koeficienty, $x = 1000$; (b) koeficienty rozvinutého polynomu $(x - 1)^{20}$, $x = 1{,}01$ (přesná hodnota je $\approx 10^{-40}$; ne přesně, protože ani `1.01` není ve floatu přesně $1{,}01$).
3. Který způsob je přesnější a proč? Pozor, odpověď není „Horner, protože je chytřejší“.

*Který způsob je přesnější a proč:* …

<details><summary>Vysvětlení</summary>

Na náhodných koeficientech oba způsoby vycházejí blízko přesné hodnoty. U rozvinutého $(x-1)^{20}$ blízko jedničky ale oba odečítají velké členy, aby získaly nepatrný výsledek. Zaokrouhlování ho může úplně překrýt. Pomůže jiný zápis: `(x - 1) ** 20`. Horner šetří operace, samotný problém krácení tím nezmizí.

</details>

## Co dál

- Blok 3: iterace, výjimky, ověřování a vlastní moduly. Vychází **DU1** (iterační metody, floaty, funkce z tohoto bloku); repozitář `vvp-DU` musí být připravený.
- Ústní kontroly a obhajoby DU vypadají jako úloha 1: předpověz výstup, vysvětli float – bez AI.

Před odchodem si přečti návrh z úlohy 11. Stačí si na papíře připravit případ, který bys před schválením vyzkoušel/a. Podrobnou opravu si nech na doma.
