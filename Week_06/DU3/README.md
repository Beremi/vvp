# DU3 · NumPy bez cyklů: spirála a Mandelbrot

**🧑‍🏫 Režim: AI jako tutor.** · 10 b + 2 b bonus · odevzdání v neděli 8. týdne · odhad práce 5–7 h

Tutora (Copilot Chat → agent `tutor`) se smíš ptát na vysvětlení pojmů, chybových hlášek a daného kódu; **řešení v řešení ani odpovědi za tebe psát nesmí** (ani „ukázku, která je skoro řešením“). Doplňování kódu měj vypnuté.

## Práce v terminálu

V kořeni `vvp-DU` zkopíruj zadání jen jednou. Příkazy spusť v kontejneru kurzu.

```bash
test -e DU3 || cp -r kurz/Week_06/DU3 .
cd DU3
python du3.py
python check.py
```

Doplň [du3.py](du3.py) v místech `raise NotImplementedError("TODO")`. Zachovej názvy a parametry funkcí i tříd. První příkaz s Pythonem spustí výpočty a experimenty, druhý načte tvé funkce v novém procesu. Zpočátku se zastaví u nehotové části. Po každé změně soubor ulož a spusť kontroly znovu. Neměň [check.py](check.py), data ani tolerance. Přidej vlastní nezávislý případ. Vyučující ověří i další vstupy.

Odhady, tabulky, odpovědi a **Použití AI** piš do [zapis.md](zapis.md). Uveď i práci bez AI. Výstupy v `tmp/` se neodevzdávají, musí jít znovu vytvořit. Před odevzdáním spusť oba příkazy a projdi `git diff`. Volitelnou část zapneš pomocí `python du3.py --bonus`. Pro samotnou Juliovu množinu (B1) použij `--bonus-a`, pro Ulamovu spirálu (B2) `--bonus-b`. U `python check.py` zvol stejný přepínač. Výpočty včetně zvolených bonusů mají doběhnout do dvou minut.

- Do poslední části „Použití AI“ napiš, na co ses ptal/a tutora a co sis ověřil/a sám/sama. Doplňování kódu měj vypnuté; pravidla najdeš v `docs/pravidla_AI.md`.

- Alespoň jeden DU během semestru ústně obhájíš (pět minut v bloku, bez AI). Musíš umět vlastní kód vysvětlit i drobně upravit.

- Bonusové body nahrazují body ztracené v DU; za všechny DU dohromady můžeš získat nejvýš 50 b.

### Hodnocení (10 b + 2 b bonus)

| Část | Body |
|---|---|
| Správnost výsledků podle kontrol a dalších kontrol vyučujícího | 5 b |
| Vlastní ověření, měření a komentáře k výsledkům | 4 b |
| Přehlednost řešení a část „Použití AI“ | 1 b |
| Bonus: Juliova množina a Ulamova spirála | +2 b |

## Motivace

Oba úkoly trénují dvě dovednosti z bloků 5 a 6: **přiřazování do řezů** (každý řez je pohled, takže zápis jde rovnou do matice) a **vektorizaci s maskou** (pracujeme jen s prvky, které ještě „žijí“). A obě končí otázkou, která se týká skoro každého vědeckého obrázku: *který index pole odpovídá které ose?*

## 1. Celočíselná spirála

Čtvercová matice lichého řádu `n` obsahuje čísla `1 … n²`: číslo 1 je uprostřed a čísla rostou po spirále **proti směru hodinových ručiček** (první krok vede doprava, pak nahoru). Níže je hotová pomalá referenční funkce `spiral_reference(n)`, která matici vyplňuje prvek po prvku – ta je **specifikací**:

**Úkol 1a.** Ve skriptu doplň `spiral(n)`, která vrací totéž (dtype `int64`) a dodrží tato **omezení**:
- matici vyplňuješ po **„kruzích“** okolo středu – jediný cyklus přes kruhy, žádný cyklus přes prvky;
- v každém kruhu do matice vstoupíš **přesně čtyřikrát**: jedním přiřazením do řezu za každou hranu (hrana = strana kruhu bez jednoho rohu, má `2r` prvků pro `r`-tý kruh);
- hodnoty hrany vytvoříš pomocí `np.arange`, směr hrany řešíš řezem s krokem `-1`;
- pomůže ti nulový okraj kolem matice (velikost `n + 2`), který nakonec ořízneš – rozmysli si, proč řez `P[a:b:-1]` bez okraje u vnějšího kruhu selže;
- pro sudé nebo nekladné `n` vyhoď `ValueError`.

Rada: nakresli si spirálu 5 × 5 a pro kruh `r = 1` a `r = 2` si zapiš, které indexy řádků a sloupců tvoří každou hranu a kterým číslem začíná. Kolik čísel leží uvnitř kruhu `r − 1`?

V kostře už máš vytvoření pole, okraj a střed. Doplň cyklus přes kruhy od 1 do `n // 2` včetně. V každém urči první číslo a proveď čtyři zápisy do řezů. U jednoho kruhu zkontroluj délku a směr každé strany.

**Úkol 1b – měření.** Změř obě funkce pro `n = 101, 1001, 2001` pomocí připraveného měření. Pro každou velikost počítá jedno volání každé funkce. Zapiš časy a jejich poměr do své odpovědi; při nečekaném výsledku měření zopakuj. Velikost `n = 10001` nealokuj: samotná výsledná matice typu `int64` by zabrala přibližně 800 MB.

**Otázka 1c.** Jak roste doba běhu obou funkcí s `n` (odhadni z měření i z kódu)? Proč je verze s řezy rychlejší, když obě musí zapsat stejných `n²` čísel? Odpověz pomocí počtu operací, které provede **interpret Pythonu**, a počtu operací, které proběhnou **uvnitř NumPy (v C)**.

*Tvoje odpověď:*

## 2. Mandelbrotova množina

Pro komplexní číslo `c` uvažuj posloupnost

$$z_0 = 0, \qquad z_{i+1} = z_i^2 + c.$$

**Mandelbrotova množina** obsahuje ta `c`, pro která posloupnost zůstane omezená. Dá se ukázat, že jakmile `|z_i| > 2`, posloupnost už jde do nekonečna – proto stačí sledovat, kdy poprvé opustí kruh `|z| ≤ 2`.

**Konvence počtu iterací** (používají ji i kontroly): `counts` je počet členů `z_1, …, z_k`, které leží v kruhu `|z| ≤ 2`, **než** posloupnost kruh poprvé opustí. Bod, který kruh během `k` iterací neopustí, dostane `k`. Například:

| `c` | posloupnost `z_1, z_2, …` | `counts` (pro `k = 50`) |
|---|---|---|
| 0 | 0, 0, 0, … | 50 |
| −1 | −1, 0, −1, 0, … | 50 |
| 1 | 1, 2, 5, … (z₃ je venku) | 2 |
| 3i | 3i (venku hned) | 0 |

**Úkol 2a.** Ve skriptu doplň tři funkce:
1. `complex_grid(xmin, xmax, ymin, ymax, n)` – mřížka `n × n` komplexních čísel z `np.linspace` a **broadcastingu** (žádné `meshgrid`): `c[i, j] = x[j] + 1j * y[i]`. **Řádek ↔ osa y, sloupec ↔ osa x**, řádek 0 odpovídá `ymin`.
2. `escape_counts(z0, c, k)` – vektorizovaná iterace s **aktivní maskou**: v každém kroku iteruj jen body, které ještě kruh neopustily (`z[active] = …`). Vstupní pole neměň.
3. `mandelbrot(xmin, xmax, ymin, ymax, n, k)` – spojí obojí.

Proč maska? Hodnoty mimo kruh by se zbytečně dál umocňovaly a mohly přetéct na `inf` či `nan`. Aktivní maska je vyřadí z dalších kroků. V části 3 zkontroluješ, že výpočet nevypisuje varování.

**Recenze návrhu.** Přípravu polí v `escape_counts` přebíráš. Někdo chce ušetřit kopii a nechat proměnnou `z` odkazovat na stejná data jako `z0`. Zvaž, co musí platit po zavolání funkce, i kdyby obrázek vycházel správně. Do části 3 zahrň krátký pokus s vlastní nenulovou počáteční hodnotou. Zapiš očekávání předem, stav po volání a verdikt. Které dva objekty by nesměly sdílet stejná data, aby tvoje kontrola něco odhalila?

**Zobrazení.** Matplotlib podrobně probereme v bloku 7 – tady stačí spustit připravenou funkci. Všimni si v ní parametrů `origin="lower"` a `extent=…`.

**Otázka 2b – orientace.** Připravený experiment zobrazí **horní polovinu** množiny ($\operatorname{Im} c \in [0; 1{,}5]$) dvakrát: vlevo s `origin="lower"`, vpravo s výchozím `origin="upper"`. Co se stalo vpravo a proč? Co přesně dělá `extent`? A co by se stalo, kdyby `complex_grid` (chybně) dávala `c[i, j] = x[i] + 1j * y[j]`?

*Tvoje odpověď:*

## 3. Ověření

Obrázek, který „vypadá jako Mandelbrot“, není důkaz správnosti. Napiš do skriptu **nezávislé kontroly** (`assert` s českou zprávou) – vlastnosti, které musí platit a které neodvozuješ ze svého kódu:
1. **symetrie** podle reálné osy: pro okno se `ymin = −ymax` platí `counts[::-1] == counts` (skoro všude – proč jen skoro?);
2. **speciální body**: `c = 0` a `c = −1` neuniknou nikdy, `c = 1` má `counts = 2`, body s `|c| > 2` mají 0;
3. **žádná varování** při výpočtu (`warnings.simplefilter("error")`);
4. **rychlost**: `mandelbrot(-2, 1, -1.5, 1.5, n=1000, k=100)` doběhne pod 3 s.

*Proč symetrie platí jen „skoro všude“? (1–2 věty)*

## Bonus (+2 b)

**B1 – Juliova množina (1 b).** Pro pevné `c` iteruj `z_{i+1} = z_i² + c`, ale počáteční hodnota `z_0` je bod mřížky. Doplň `julia(c, xmin, xmax, ymin, ymax, n, k)` (stačí znovu použít `complex_grid` a `escape_counts`) a zobraz ji pro $c = -0{,}8 + 0{,}156i$ na $[-1{,}5; 1{,}5] \times [-1; 1]$.

**B2 – Ulamova prvočíselná spirála (1 b).** Doplň `prime_mask(m)` (Eratosthenovo síto: `np.ones(m + 1, dtype=bool)` a přiřazování do řezů s krokem `p`), `ulam_spiral(n)` (booleovská matice „je na tomto místě spirály prvočíslo?“ – jediný řádek s pokročilým indexováním) a `diagonal_prime_count(n)`. Zobraz `ulam_spiral(201)` a vysvětli, proč jsou vidět diagonální čáry.

Pokud bonus řešíš, spusť i jeho výpočty a zkontroluj výsledek.

*Proč jsou ve spirále vidět diagonální čáry?*

## Příprava na obhajobu

U ústní obhajoby (bez AI) se tě můžeme zeptat například:
- Ukaž na papíře čtyři řezy pro kruh `r = 2` spirály 7 × 7: které řádky a sloupce, jaké hodnoty z `np.arange`, kde je krok `-1`?
- Proč se v `spiral` hodí nulový okraj? Co by udělal řez `P[a:-1:-1]` u vnějšího kruhu bez okraje?
- Proč aktivní maska v `escape_counts` zabrání přetečení? Co by se stalo bez ní?
- Co přesně dělají `origin="lower"` a `extent` v `imshow`? Mění data, nebo jen jejich zobrazení?
- Uprav živě malou kopii `escape_counts` tak, aby místo kruhu `|z| ≤ 2` používal kruh `|z| ≤ 4`. Které kontroly se změní a proč?

## Použití AI

*Napiš 1–3 věty: použil/a jsi AI? Na co ses ptal/a (v režimu tutora) a co sis ověřil/a sám/sama? „AI jsem nepoužil/a“ je také platná odpověď.*
