# 11 · Úlohy: výkon, Numba a JAX

**Úlohy 1–3, ≈ 50 min.** Výklad najdeš v `kurz/Week_11/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_11 || cp -r kurz/Week_11 cviceni/
cd cviceni/Week_11
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [moments.py](moments.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🤖 Jedna optimalizace v `moments.py`

**Úprava** [moments.py](moments.py) · **ověření** `python check.py`

Po doplnění spusť například `python moments.py --radius 0.4`. Změň vstup a předem odhadni, co se změní na výstupu. Popis argumentů vypíše `python moments.py --help`.

`workload.slow_moments(points, r=0.1)` vrací pro každý bod ve 3-D počet ostatních bodů ve vzdálenosti **menší** než `r`, průměrnou vzdálenost a rozptýlení vzdáleností (odmocninu průměru čtverců odchylek od průměru). Bod bez sousedů má samé nuly. Vstup může být pole nebo seznam seznamů; výstup je nové pole `float64` tvaru `(n, 3)`.

Doplň `fast_moments` v `moments.py`. Referenci ve `workload.py` ani kontroly neměň. Cíl je stejný výsledek (`rtol=1e-10`, `atol=1e-12`) a pro 2000 bodů aspoň 10× rychlejší běh na tomto stroji. Kontroly v `check.py` jsou smlouva a podmínka zastavení agenta.

Nejprve sám/sama změř a profiluj referenci na 300 bodech příkazem `python profile_moments.py`. Do „Můj profil“ napiš, který řádek stojí nejvíc času a co dělá. Potom ulož výchozí stav commitem ve svém `vvp-DU`.

**Můj profil:** do `zapis.md` zapiš měření, nejpomalejší řádek a jeho práci.

**Specifikace pro agenta:** Kontext · rozhraní v `moments.py`, `workload.py` a řádky profilu. Úkol · doplnit pouze tělo `fast_moments`. Omezení · referenci, kontroly ani tolerance neměnit, žádné nové závislosti. Ověření · známý případ, několik velikostí proti referenci a měření před/po v `check.py`.

Vyžádej plán, který pojmenuje drahý řádek a největší pomocné pole. Pokud agent nabízí matici všech vzdáleností, odhadni její paměť ještě před během. Povol pouze jedno tělo funkce. Zachovej přesnost i definici souseda. Po dvou neúspěšných pokusech pokračuj s malým příkladem.

**Bez připojení** posuď návrh „započítám všechny nenulové vzdálenosti až do poloměru včetně“. Které dva případy porušují smlouvu? Využij rozbor profilu a jednu z technik hlavního notebooku.

**Můj postup:**

| krok | řádek profilu | změna | čas | kontrola |
|---|---|---|---|---|
| 0 | – | `slow_moments` | … | reference |
| 1 | … | … | … | … |

Změnil se kromě času typ pole nebo paměť? Co by změnilo tvé rozhodnutí? …

Použití AI · plán … · nástroj/model nebo práce bez AI … · přijato či odmítnuto a proč … · nezávislá kontrola …

## 2. 🚫 Sčítání a tolerance

[u02.py](u02.py) · `python u02.py`

`sum_plain` a `sum_fast` se liší volbou `fastmath=True`, která dovoluje přeuspořádat aritmetiku (→ 11z §7). V kontrolní funkci `check_sum` porovnej výsledek s přesnější referencí `math.fsum` pro zadané kladné vstupy. Použij `rtol=1e-12`; jde o tato data, nikoli obecnou záruku při krácení kladných a záporných členů.

Kontrola ověří rychlou variantu i to, že odhalíš uměle přidanou relativní chybu `1e-9`. Toleranci neodvozuj od přání, aby rychlá varianta prošla. Vyhraď si přibližně 6 min.

## 3. 🚫 `grad` jako orákulum pro ruční derivaci

[u03.py](u03.py) · `python u03.py`

Pro $g(x) = \dfrac{e^{\sin x}}{1 + x^2}$:

1. Odvoď derivaci **ručně** a zapiš ji jako `dg_hand(x)` pomocí funkcí `jnp`.
2. Vyrob `dg_ad = jax.grad(g)` (→ 11 §6).
3. V bodě $x_0 = 0{,}8$ spočítej chybu centrální diference (→ 03 §3) vůči `dg_ad` pro $h = 10^{-1}, 10^{-2}, \dots, 10^{-10}$; chyby ulož do pole `fd_errors` (10 čísel, v tomto pořadí) a nejlepší krok do `best_h`.

Kontrola: `dg_hand` souhlasí s `jax.grad` v bodech `X_TEST` na `rtol=1e-13`; nejlepší krok diference leží v $[10^{-6}, 10^{-4}]$ a její nejmenší chyba mezi $10^{-14}$ a $10^{-9}$.

Vyhraď si přibližně 12 min; navazuješ na derivaci a rozbor chyb z [DU2](../Week_04/DU2/du2.py).

**Tvoje odpověď:** Kde má naměřená chyba diference minimum a pro malá $h$ zase roste? Kdyby `dg_hand` a `dg_ad` nesouhlasily, jak bys rozhodl/a, kdo má pravdu? Derivuje `jax.grad` vzorec, nebo kód – a co z toho plyne v bodě, kde funkce není hladká (`jnp.abs` v nule)?

…

## Navíc (doma)

### 4. 🤝 Prvočísla: najdi úzké místo

[u04.py](u04.py) · `python u04.py`

Profiluj `primes_test` (`line_profiler.LineProfiler`), která hledá prvočísla menší než `n` zkusmým dělením. Najdi zbytečně drahý řádek a napiš `primes_test_fast`. Pak opravenou funkci i síto přelož pomocí `@njit`, ověř shodu a změř přínos.

Specifikace pro AI: Kontext · dané funkce a profil. Úkol · jedna lokální oprava ve `primes_test_fast`. Omezení · výstup i kontroly stejné, žádné nové závislosti. Ověření · nezávislé Eratosthenovo síto. Stačí jeden dotaz v Ask, další kroky ověřuj lokálně. Kontrola ověří shodu a cíl zrychlení lokální opravou aspoň 3× pro zadanou velikost.

Proč byl původní řádek drahý? Porovnej naměřený přínos překladu u zkusmého dělení a síta a zdůvodni rozdíl.

Tvoje odpověď: …

Použití AI: …

### 5. 🧑‍🏫 Kolik stojí matice vzdáleností?

[u05.py](u05.py) · `python u05.py`

Plná matice vzdáleností má `n*n` prvků. Pro `n=100_000` odhadni velikost samotné matice `float64` v bajtech a desetinných GB; pole nevytvářej. Kolik dalších polí navíc vytváří tvoje `fast_moments`? Vysvětli, proč rychlé řešení malé úlohy nemusí jít použít pro velkou. Tutor ti může vysvětlit tvar a `itemsize`, odhad napiš sám/sama.

Použití AI: …

## Výzva

### 6. 🚫 Recenze měření JAX

Spolužák zapsal do AI logu: „Po výměně NumPy za JAX jsem změřil první volání bez čekání na výsledek; výpočet je rychlejší a kontroly ve `float32` procházejí s `rtol=1e-3`. Přebírám.“

Napiš, co bys potřeboval/a vědět, než závěr přijmeš. Navrhni poctivé porovnání při stejné přesnosti, jak oddělit překlad od běhu a čím nezávisle ověřit výsledek. Volitelně prozkoumej paralelismus v `11z`; nativní kód a MPI najdeš v `11x` a `11y`.

Tvoje odpověď: …

## Co dál

Blok 12 používá gmsh a FEniCSx. V terminálu kontejneru ověř importy přes `python -c "import gmsh, dolfinx"`.
