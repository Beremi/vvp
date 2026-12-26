# DU1 · Tři cesty k π

**🧑‍🏫 Režim: AI jako tutor.** · 10 b + 2 b bonus · odevzdání v neděli 5. týdne · odhad práce 6–8 h

Tutora (Copilot Chat → agent `tutor`) se smíš ptát na pojmy, chybové hlášky a matematiku; **kód v řešení ani odpovědi na otázky za tebe psát nesmí**. Doplňování kódu měj vypnuté.

## Práce v terminálu

V kořeni `vvp-DU` zkopíruj zadání jen jednou. Příkazy spusť v kontejneru kurzu.

```bash
test -e DU1 || cp -r kurz/Week_03/DU1 .
cd DU1
python du1.py
python check.py
```

Doplň [du1.py](du1.py) v místech `raise NotImplementedError("TODO")`. Zachovej názvy a parametry funkcí i tříd. První příkaz s Pythonem spustí výpočty a experimenty, druhý načte tvé funkce v novém procesu. Zpočátku se zastaví u nehotové části. Po každé změně soubor ulož a spusť kontroly znovu. Neměň [check.py](check.py), data ani tolerance. Přidej vlastní nezávislý případ. Vyučující ověří i další vstupy.

Odhady, tabulky, odpovědi a **Použití AI** piš do [zapis.md](zapis.md). Uveď i práci bez AI. Výstupy v `tmp/` se neodevzdávají, musí jít znovu vytvořit. Před odevzdáním spusť oba příkazy a projdi `git diff`. Volitelnou část zapneš pomocí `python du1.py --bonus`. Pro jediný bonus použij `--bonus-a` nebo `--bonus-b`.

- Poslední oddíl **Použití AI** vyplň i tehdy, když jsi AI nepoužil/a. AI smíš používat jen jako tutora na vysvětlení pojmů, chyb a zadaného kódu; řešení i odpovědi píšeš sám/sama.

- Během semestru ústně obhájíš aspoň jeden DU (5 minut v bloku, bez AI). Vysvětlíš a drobně upravíš vlastní kód.

- Bonusy nahrazují body ztracené v DU; za všechny DU získáš nejvýš 50 bodů.

### Hodnocení (10 b + 2 b)

| Část | Body |
|---|---|
| Správnost výsledků: kontroly v `check.py` a dodatečná kontrola vyučujícího | 5 b |
| Vlastní ověření, tabulky a zdůvodněné odpovědi | 4 b |
| Přehlednost řešení a vyplněné Použití AI | 1 b |
| Nepovinný bonus | +2 b |

Odpovědi piš vlastními slovy a opři je o své výpočty.

## Motivace

Na třech postupech výpočtu π porovnáš, jak rychle ubývá chyba a kolik práce výpočet potřebuje. Heronovu odmocninu znáš z bloků 2 a 3; mnohoúhelníky využijí Pythagorovu větu. Pro Newtonovu řadu dostaneš hotový předpis, který naprogramuješ jako průběžný součet.

Nejde o co nejdelší číslo π. Cílem je vysvětlit, proč se některý výpočet zlepšuje a jiný začne ztrácet přesnost.

Pracuj ve skriptu `du1.py`. Po každé úpravě spusť `python check.py`.

## 1. Heronova odmocnina

Hledáme $x > 0$ takové, že $x^2 = a$. Přičteme $x^2$ k oběma stranám a vydělíme $2x$ (pro $x \neq 0$):

$$x^2 = a \iff 2x^2 = a + x^2 \iff x = \frac{1}{2}\left(\frac{a}{x} + x\right).$$

Z pevného bodu uděláme iteraci: zvolíme počáteční odhad $x_0$ (u nás $x_0 = a$) a opakujeme

$$x_{k+1} = \frac{1}{2}\left(\frac{a}{x_k} + x_k\right).$$

Je to přesně **Newtonova metoda** pro $f(x) = x^2 - a$: $x_{k+1} = x_k - f(x_k)/f'(x_k) = x_k - \frac{x_k^2 - a}{2x_k}$. Ověř si, že dostaneš totéž. Iteraci znáš z bloků 2 a 3 (→ 02 §3, 03 §1); Newtonovu metodu potkáš znovu v bloku 8 (`scipy.optimize`).

### Úkol 1a – implementace (ve skriptu)

- `heron_sqrt(a, n_iter)` – `n_iter` kroků z $x_0 = a$. Pro `a == 0` vrať `0.0`, pro `a < 0` nebo `n_iter < 0` vyhoď `ValueError` se srozumitelnou zprávou.
- `heron_sqrt_history(a, n_iter)` – seznam všech iterací $[x_0, x_1, \dots, x_{n}]$.

Rychlá kontrola po implementaci:

### Úkol 1b – tabulka chyb

Pro $a = 2$ vypiš tabulku pro $k = 0, 1, \dots, 8$ se sloupci: $k$, $x_k$ (formát `.17g`), chyba $|x_k - \sqrt{2}|$ (formát `.3e`, referenci ber z `math.sqrt`) a počet správných desetinných číslic $\approx -\log_{10}|x_k - \sqrt 2|$ (pro nulovou chybu vypiš `-`). Použij `heron_sqrt_history` a f-stringy se zarovnáním (→ 03x §1).

**Otázka Q1.**
1. Od kterého kroku se přestane zmenšovat rozdíl vůči `math.sqrt(2)`? Porovnej ho s `math.ulp(math.sqrt(2))`. Rozliš tento rozdíl od chyby vůči skutečné iracionální odmocnině.
2. Ukaž úpravou zlomku, že pro přesnou aritmetiku a $e_k=x_k-\sqrt a$ platí $e_{k+1}=e_k^2/(2x_k)$. Odpovídá rychlost zmenšování chyby tvé tabulce?
3. Porovnej historie pro $a=2$, $10^8$ a $10^{-18}$. Najdi první krok s relativním rozdílem vůči `math.sqrt(a)` menším než $10^{-14}$. Stačí zde 60 kroků a proč nejsou další kroky užitečné?

**Tvoje odpověď (Q1):**

*(doplň)*

## 2. Archimédovy mnohoúhelníky

Do jednotkové kružnice (poloměr 1, obsah $\pi$) vepíšeme pravidelný šestiúhelník a budeme zdvojnásobovat počet stran. Obsah vepsaného mnohoúhelníku je vždy menší než $\pi$, takže dostáváme **dolní odhady**.

![Zdvojení počtu stran: z trojúhelníku ABC (strana n-úhelníku) vzniknou trojúhelníky ACE a AEB](data/mnohouhelnik.png)

Pravidelný $N$-úhelník se skládá z $N$ rovnoramenných trojúhelníků se středem $A$. Ramena mají délku 1 (poloměr), základna $|BC| = b_n$ je strana mnohoúhelníku a výška $|AM| = v_n$. Podle Pythagorovy věty v trojúhelníku $AMC$:

$$v_n = \sqrt{1 - \left(\tfrac{b_n}{2}\right)^2}, \qquad S_N = N\cdot\frac{b_n v_n}{2}.$$

Bod $E$ je průsečík polopřímky $AM$ s kružnicí, tedy nový vrchol $2N$-úhelníku a $|CE| = b_{2n}$ je jeho strana. Protože $|AE| = 1$, je $|ME| = 1 - v_n$, a z pravoúhlého trojúhelníku $CME$:

$$b_{2n} = \sqrt{\left(\tfrac{b_n}{2}\right)^2 + (1 - v_n)^2}, \qquad v_{2n} = \sqrt{1 - \left(\tfrac{b_{2n}}{2}\right)^2}.$$

Začínáme šestiúhelníkem: trojúhelník $ABC$ je rovnostranný, takže $b = 1$ a $v = \sqrt{3}/2$. Po $n$ zdvojeních máme $6\cdot 2^n$-úhelník.

### Úkol 2 – implementace a tabulka

Ve skriptu doplň `pi_polygon_history(n_max, sqrt=None)` (obsahy pro $n = 0, \dots, n_{\max}$ v jednom průchodu) a `pi_polygon(n, sqrt=None)`. Parametr `sqrt` umožní dosadit jinou odmocninu. Výchozí `None` znamená tvoji Heronovu metodu (`default_sqrt` v řešení).

Pak vypiš tabulku pro $n = 0, \dots, 12$: $n$, počet stran $N$, odhad (`.15f`), chyba $|\pi - S|$ (`.3e`) a **poměr chyb** $\text{chyba}_{n-1} / \text{chyba}_n$.

**Otázka Q2 (klíčová).** Chyba při každém zdvojení klesne zhruba **čtyřikrát**. Vysvětli proč. Odvoď přibližný vzorec pro chybu $\pi - S_N$ v závislosti na $N$. Návod: obsah vepsaného $N$-úhelníku je $S_N = \frac{N}{2}\sin\frac{2\pi}{N}$ (proč?), pak použij Taylorův rozvoj $\sin t = t - t^3/6 + \dots$. Porovnej konstantu ze vzorce s čísly z tabulky.

**Otázka Q3.** Pro které nejmenší $n$ je chyba menší než $10^{-6}$ (použij `first_n_below`)? Kolik stran má tento mnohoúhelník? Odpovídá to vzorci z Q2?

**Tvoje odpověď (Q2, Q3):**

*(doplň)*

## 3. Newtonova řada

Další odhad π získáš postupným odečítáním členů řady. Stačí ti následující předpis; obecnou teorii nekonečných řad nepotřebuješ:

$$a_1 = \frac1{16}, \qquad a_i = a_{i-1}\frac{2i-3}{8i}, \qquad
P_n = 12\left(\frac12 - \frac{\sqrt3}{8} - \sum_{i=1}^n\frac{a_i}{2i+1}\right).$$

Koeficienty i součet počítej v jednom cyklu. Pro `n = 0` je součet prázdný.

Předpis pochází z plochy pod kruhovým obloukem $y=\sqrt{1-x^2}$ mezi 0 a $1/2$. Když tuto funkci rozvineš Taylorovým polynomem, můžeš jednotlivé mocniny integrovat. Pro úkol používáš dodanou rekurenci, rozvoj nemusíš odvozovat.

Tutéž plochu umíme spočítat geometricky (obrázek): skládá se z **kruhové výseče** s úhlem 30° (tj. $\frac1{12}$ kruhu, obsah $\frac{\pi}{12}$) a **pravoúhlého trojúhelníku** s vrcholy $[0,0]$, $[\frac12, 0]$, $[\frac12, \frac{\sqrt3}{2}]$. Jeho odvěsny mají délky $\frac12$ a $\frac{\sqrt3}{2}$, přepona je poloměr 1 a obsah je $\frac12\cdot\frac12\cdot\frac{\sqrt3}{2} = \frac{\sqrt3}{8}$.

![Plocha pod obloukem na intervalu [0, 1/2] = výseč 30° + pravoúhlý trojúhelník](data/newton_plocha.png)

$$\frac{\pi}{12} + \frac{\sqrt3}{8} = \frac12 - \sum_{i=1}^{\infty}\frac{a_i}{2i+1}, \qquad a_1 = \frac{1}{2}\cdot\frac{1}{2^3} = \frac1{16},\quad a_i = a_{i-1}\cdot\frac{2i-3}{2i}\cdot\frac14 .$$

Odtud po $n$ členech

$$\pi \approx 12\left(\frac12 - \frac{\sqrt3}{8} - \sum_{i=1}^{n}\frac{a_i}{2i+1}\right).$$

Odečítáme jen kladná čísla a useknutý zbytek řady je kladný, takže každý částečný součet π **nadhodnocuje** (horní odhad). Odmocninu potřebujeme jedinou, $\sqrt3$.

### Úkol 3 – implementace a tabulka

Ve skriptu doplň `pi_newton(n_terms, sqrt=None)` a `pi_newton_history(n_max, sqrt=None)` (√3 tvou Heronovou metodou). Vypiš tabulku pro $n = 1, \dots, 10$: $n$, odhad, chyba $\text{odhad} - \pi$ (se znaménkem) a poměr chyb $\text{chyba}_{n-1}/\text{chyba}_n$.

**Recenze návrhu.** „Ukládejme odhad až po přičtení prvního členu. Poslední číslo stačí porovnat s druhou funkcí.“ Urči, zda by taková změna dodržela rozhraní historie. Před spuštěním vyber nejmenší rozlišující počet členů. Po běhu uveď očekávaný a skutečný počet položek, hodnotu z odvození a verdikt. Použij to jako začátek odpovědi na Q4, místo další tabulky.

**Otázka Q4.** Kolik členů stačí na chybu menší než $10^{-6}$? Porovnej s počtem zdvojení v Q3.

**Otázka Q5.** Prohlédni si poměry sousedních chyb v tabulce. Kolikrát se chyba přibližně zmenší přidáním členu? Zkus předpovědět, zda bude na chybu kolem $10^{-15}$ stačit 10, 20 nebo 30 členů. Ověř odhad pomocí `pi_newton_history(30)` a popiš, proč další členy nakonec nepomáhají. Limitní poměr členů nemusíš odvozovat.

**Tvoje odpověď (Q4, Q5):**

*(doplň)*

## 4. Kolik to stojí?

Rychlost konvergence je jen polovina příběhu. Druhou polovinou je **cena jednoho kroku**. Připravený experiment spočítá, kolikrát která metoda zavolá odmocninu. Využívá parametr `sqrt`: místo výchozí odmocniny předáme funkci, která volání počítá a pak zavolá tvou `heron_sqrt`.

**Otázka (bez bodů, ale zeptáme se u obhajoby).** Kolik odmocnin a zhruba kolik aritmetických operací potřebuje každá metoda na chybu $10^{-6}$ a na $10^{-12}$? Která metoda je „levnější na jednu správnou číslici“ a proč? Jak by to vypadalo, kdybys počítal/a ručně jako Archimédés? (Měřit čas pomocí `%timeit` můžeš, ale stačí počítat operace.)

**Tvoje odpověď (cena výpočtu):**

*(doplň)*

## 5. Kde se ztrácejí číslice

> **Numerika.** Matematicky ekvivalentní vzorce nemusí být ekvivalentní ve floatech. Tato část je jádrem úkolu.

Protože $\left(\frac{b_n}{2}\right)^2 + v_n^2 = 1$ (Pythagorova věta v trojúhelníku $AMC$), dá se rekurence pro novou stranu „zjednodušit“:

$$b_{2n}^2 = \left(\tfrac{b_n}{2}\right)^2 + (1 - v_n)^2 = 2\,(1 - v_n).$$

**Úkol 5a.** Dokaž rovnost v `zapis.md` (stačí dva řádky).

**Úkol 5b.** Ve skriptu doplň `pi_polygon_short_history(n_max, sqrt=None)`, která místo původního vzorce používá $b_{2n} = \sqrt{2(1 - v_n)}$.

**Úkol 5c.** Vypiš vedle sebe chyby obou variant (`pi_polygon_history(30)` a `pi_polygon_short_history(30)`) pro $n = 0, \dots, 30$.

**Tvoje odpověď (5a):**

*(doplň)*

**Otázka Q6 (klíčová).**
1. Od kterého $n$ přestane zkrácená varianta zlepšovat odhad? Jaké nejlepší chyby dosáhne a co se děje pro velká $n$ (podívej se i na samotné odhady)?
2. Najdi přesně operaci, ve které se ztrácejí číslice, a vysvětli mechanismus (katastrofické krácení, → 02 §2). Jak velké je $1 - v_n$ v porovnání s $b_n$? Proč nakonec vyjde odhad π přesně 0?
3. Původní vzorec obsahuje **tentýž** rozdíl $1 - v_n$, a přesto funguje až do $n = 30$. Proč? (Porovnej velikost členů $\left(\frac{b_n}{2}\right)^2$ a $(1 - v_n)^2$.)

**Tvoje odpověď (Q6):**

*(doplň)*

## Bonus (+2 b)

### Bonus A (+1 b) – vzorec bez krácení

Přepiš $2(1 - v_n)$ tak, aby v něm nebyl rozdíl dvou blízkých čísel. Návod: rozšiř výraz $1 - v_n$ zlomkem $\frac{1 + v_n}{1 + v_n}$ a použij $1 - v_n^2 = (b_n/2)^2$. Implementuj `pi_polygon_stable_history(n_max, sqrt=None)`, vypiš chyby pro $n = 20, \dots, 30$ a vysvětli, proč nový vzorec krácením netrpí. (Stejný trik, tj. rozšíření výrazem s opačným znaménkem, pomáhá i u kvadratické rovnice nebo u $\sqrt{x+1} - \sqrt{x}$.)

**Tvoje odpověď (bonus A):**

*(doplň)*

### Bonus B (+1 b) – 50 platných číslic s `Decimal`

Floaty mají asi 16 platných číslic. Modul `decimal` počítá s libovolnou zvolenou přesností: `getcontext().prec = 60` nebo lépe lokálně `with decimal.localcontext() as ctx: ctx.prec = 60`. Pozor, `prec` je počet **platných číslic** výsledku, ne počet desetinných míst. Pro π je to jedna číslice před desetinnou čárkou a 59 za ní.

Implementuj `pi_newton_decimal(n_terms, prec=60)` (Newtonova řada a Heronova √3 v `Decimal`). Najdi nejmenší počet členů, se kterým dostaneš alespoň **50 správných desetinných míst**. Porovnej s referenční hodnotou π na 1000 desetinných míst ze souboru `data/pi_1000.txt` (načti ho přes `Path(...).read_text(encoding="utf-8")`). Proč je dobré počítat s `prec` o něco větší, než kolik číslic chceš získat? Souhlasí počet členů s odhadem z Q5?

**Tvoje odpověď (bonus B):**

*(doplň)*

## Příprava na obhajobu

U ústní obhajoby (bez AI) se tě můžeme zeptat například:
- Proč zdvojení počtu stran zmenší chybu čtyřikrát? Co by se stalo s opsanými mnohoúhelníky?
- Ve kterém přesně výrazu se v části 5 ztrácejí číslice a proč původní vzorec funguje?
- Co se stane v Heronově metodě, když zvolíš $x_0 = 0$? A $x_0 < 0$?
- Uprav výpis tabulky tak, aby ukazoval i poměr sousedních chyb. Kdy už tento poměr nemá smysl?

- Na novém počtu členů ukaž vztah mezi indexem historie a počtem provedených kroků. Co by skryla shoda dvou funkcí se stejnou rekurencí?

## Použití AI

*Napiš 1–3 věty: použil/a jsi AI? Na co ses ptal/a agenta `tutor` (nebo jiného chatu v režimu tutora) a co sis ověřil/a sám/sama? „AI jsem nepoužil/a“ je také platná odpověď.*
