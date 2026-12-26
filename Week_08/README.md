# 08 · Úlohy: integrály, vývoj v čase a měření

**Úlohy 1–4, ≈ 40 min.** Výklad najdeš v `kurz/Week_08/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_08 || cp -r kurz/Week_08 cviceni/
cd cviceni/Week_08
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [decay.py](decay.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🚫 Integrál se známou hodnotou

[u01.py](u01.py) · `python u01.py`

Pro $f(x)=x^2$ na $[0,1]$ spočítej integrál pomocí `quad` (`value`, `estimate`) a `np.trapezoid` na 21 rovnoměrných bodech (`from_samples`). Přesnou hodnotu získáš z primitivní funkce.
Vypiš obě chyby a porovnej skutečnou chybu `quad` s jeho odhadem. Kontrola použije hodnotu $1/3$.

## 2. 🧑‍🏫 Řešení a tolerance

[u02.py](u02.py) · `python u02.py`

Vyřeš $m'=-0{,}1m$, $m(0)=1$ na $[0,100]$ pomocí `solve_ivp` pro `rtol` ze skriptu. Použij `t_eval` a `atol=1e-12`. Vypiš maximální relativní chybu proti $e^{-0{,}1t}$ a `nfev`; nejpřesnější výsledek ulož do `sol_decay`.
Jednou větou napiš, co zpřísnění tolerance změnilo. Kontrola ověří časy, úspěch i známé řešení.

*Tvoje odpověď:*

Použití AI: …

## 3. 🤖 Událost v čase

**Úprava** [decay.py](decay.py) · **ověření** `python check.py`

Po doplnění spusť například `python decay.py`.

U stejného rozpadu najdi událostí čas `half_time`, kdy $m=1/2$. Událost má klesající směr a zastaví výpočet (`direction=-1`, `terminal=True`). Použij `rtol=1e-9`, `atol=1e-11`.

Než zadáš práci AI, napiš specifikaci: Kontext · Úkol · Omezení · Ověření. Nezávislou kontrolu získáš vyřešením $e^{-0{,}1t}=1/2$ na papíře.

**Rozsah a vlastní zkouška.** Agent smí doplnit funkci `solve_decay()` s událostí a jejím použitím. Ulož výsledek řešiče jako `sol_half` a čas události jako `half_time`. V samostatném skriptu `vlastni.py` zkus obdobnou úlohu s dvojnásobnou rychlostí rozpadu. Očekávaný poměr časů urči předem, původní data zachovej.

<details><summary>Varianta bez agenta · návrh k recenzi</summary>

Návrh vrací první čas na předem dané mřížce, kdy je hodnota menší než polovina. Posuď, zda zjemnění mřížky samo splní požadavek zastavit výpočet při události. Použij ukázku události z §4.

</details>

**Před změnou** · vstup a očekávání včetně důvodu … · povolený zásah … · co bude důvodem k odmítnutí …

**Po změně.** Jak odlišíš nalezenou událost od nejbližšího uloženého vzorku? Co ukázal druhý běh?

Moje pozorování … · rozhodnutí a důvod …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a a jak jsem to ověřil/a …

## 4. 🤝 Fit a rezidua

[u04.py](u04.py) · `python u04.py`

Soubor `data/kmity.csv` použij stejně jako ve výkladu. Doplň model `damped`, zavolej `curve_fit` s `p0=[1.2, 0.1, 3.9, 0.0, 0.1]` a ulož parametry do `params`. Vykresli data, fit a rezidua.

Před případným dotazem napiš specifikaci i ověření. Generátor dat má úhlovou frekvenci `4.0`; kontrola dovolí odchylku `0.03`, protože měření obsahuje šum. Vysvětli, proč samotný pěkný graf nestačí. Stačí jeden dotaz.

*Specifikace a interpretace:*

Použití AI: …

## Navíc (doma)

### 5. 🧑‍🏫 Euler: co udělá menší krok

[u05.py](u05.py) · `python u05.py`

Napiš `euler_decay(n)` pro $y'=-y$, $y(0)=1$ na $[0,1]$ s krokem `h=1/n`; vrať konečnou hodnotu. Pro počty kroků ze skriptu ulož chyby vůči $e^{-1}$ do `errors`. Vypiš pozorovaný řád, nic neodvozuj.
Kontrola použije přímo opakování vztahu $y_{k+1}=(1-h)y_k$ a ověří pokles chyby.

Použití AI: …

## Výzva

### 6. 🚫 Kořen na intervalu

[u06.py](u06.py) · `python u06.py`

Najdi pomocí `root_scalar` kořen $x^3-2$ na $[1,2]$ a ulož ho do `cube_root`. Ověř ho pomocí `np.cbrt(2.0)` a zkontroluj reziduum. Napiš, proč interval se změnou znaménka není postup pro nalezení všech kořenů libovolné funkce.

## Co dál

DU4 vypracuj v `DU4/du4.py`. V příštím bloku sestavíš řídkou matici a ověříš její řešení.
