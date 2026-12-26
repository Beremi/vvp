# DU2 · Symbolická derivace stromem výrazů

**🧑‍🏫 Režim: AI jako tutor.** · 10 b + 2 b bonus · odevzdání v neděli 6. týdne · odhad práce 6–8 h

Tutora (Copilot Chat → agent `tutor`) se smíš ptát na dědičnost, dunder metody nebo pravidla derivování; **kód v řešení, ověřovací kód ani odpovědi za tebe psát nesmí**. Doplňování kódu měj vypnuté.

## Práce v terminálu

V kořeni `vvp-DU` zkopíruj zadání jen jednou. Příkazy spusť v kontejneru kurzu.

```bash
test -e DU2 || cp -r kurz/Week_04/DU2 .
cd DU2
python du2.py
python check.py
```

Doplň [du2.py](du2.py) v místech `raise NotImplementedError("TODO")`. Zachovej názvy a parametry funkcí i tříd. První příkaz s Pythonem spustí výpočty a experimenty, druhý načte tvé funkce v novém procesu. Zpočátku se zastaví u nehotové části. Po každé změně soubor ulož a spusť kontroly znovu. Neměň [check.py](check.py), data ani tolerance. Přidej vlastní nezávislý případ. Vyučující ověří i další vstupy.

Odhady, tabulky, odpovědi a **Použití AI** piš do [zapis.md](zapis.md). Uveď i práci bez AI. Výstupy v `tmp/` se neodevzdávají, musí jít znovu vytvořit. Před odevzdáním spusť oba příkazy a projdi `git diff`. Volitelnou část zapneš pomocí `python du2.py --bonus`.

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

Derivování je pozoruhodně „algoritmické“. Stačí tři pravidla a tabulka derivací elementárních funkcí:

| pravidlo | vzorec |
|---|---|
| součet | $(u + v)' = u' + v'$ |
| součin | $(u v)' = u' v + u v'$ |
| složená funkce (řetízkové pravidlo) | $\big(g(u)\big)' = g'(u)\, u'$ |

Podíl vlastní pravidlo nepotřebuje, protože $u / v = u \cdot \frac{1}{v}$, a $\frac{1}{v}$ je jen další složená funkce. Přesně takhle fungují systémy počítačové algebry, třeba SymPy (→ 04 §5); v oddílu Ověření ho můžeš použít jako kontrolu navíc.

Výraz je **strom**. Například $\sin(x + \cos(x\cdot x)) + 1$:

```
            Add
           /   \
        Sin     Const(1)
         |
        Add
       /   \
    Var     Cos
             |
            Mul
           /   \
        Var     Var
```

Každý uzel je objekt své třídy a umí tři věci: vypsat se (`__str__`), spočítat hodnotu v bodě (`evaluate(x)`) a vrátit svou derivaci jako **nový strom** (`diff()`). Derivace uzlu se rekurzivně skládá z derivací jeho potomků. Tady se uplatní všechno z bloku 4: dědičnost, `super().__init__()`, aritmetické dunder metody, `NotImplemented` (→ 04 §2–§4).

## 1. Návrh tříd

Kostra níže předepisuje tuto hierarchii (vše dědí z `Expr`):

| třída | atributy | `__str__` (doporučený tvar) | `diff()` |
|---|---|---|---|
| `Const(value)` | `value` | `3` | `Const(0)` |
| `Var()` | – | `x` | `Const(1)` |
| `BinaryExpr(left, right)` | `left`, `right` | – | – (předek pro `Add`, `Mul`) |
| `Add` | | `(l + r)` | $l' + r'$ |
| `Mul` | | `(l * r)` | $l'r + lr'$ |
| `Pow(base, exponent)` | `base`, `exponent: int` | `base^n`, `base^(-n)` | $n \cdot \text{base}^{n-1}\cdot \text{base}'$ |
| `UnaryExpr(arg)` | `arg` | `name(arg)` | – (předek funkcí) |
| `Sin`, `Cos`, `Exp`, `Log` | | `sin(x)` … | podle tabulky × `arg.diff()` |
| `Inv` | | `1/(arg)` | $-\text{arg}' \cdot \text{arg}^{-2}$ |

**Pravidla:**
- Konstruktory potomků volají `super().__init__()`. `Expr.diff()` a `Expr.evaluate()` vyhazují `NotImplementedError` (už jsou hotové).
- Operátory jsou definované **jednou** v `Expr`: `+`, `-`, `*`, `/`, unární `-` a `**` (jen celočíselný exponent). Fungují i s čísly na obou stranách (`2 * x`, `1 - x`, `1 / x`), protože čísla se obalí do `Const`. Pro jiné typy vrať `NotImplemented`, aby Python vyhodil `TypeError`.
- Odčítání a dělení nové třídy nepotřebují: `a - b` je `Add(a, Mul(Const(-1), b))` a `a / b` je `Mul(a, Inv(b))`.
- `evaluate(x)` vrací `float` a počítá přes modul `math`. `Log.evaluate` vyhodí `ValueError` pro nekladný argument.
- U připravených metod `__str__` ověř čitelnost závorek. Dodané číselné kontroly formát nehlídají.

### Úkol 1 – přečti kostru a doplň výpočet

Konstruktory, textový výpis a obvyklé operátory už jsou připravené. Přečti si, jak vznikne strom při `2 * x`. V `Expr` doplň chybějící operátory pro dělení, potom se soustřeď na výpočet hodnot a derivací. Postupuj od listů po složené výrazy. Změny ověřuj po malých krocích. Metody `simplify()` patří k bonusu.

**Recenze návrhu.** „Operandy lze v obráceném operátoru vždy prohodit, protože násobení je komutativní.“ Je to bezpečné u dělení? Předem vyber dvě různé nenulové hodnoty a popiš dvě možné podoby stromu. Pak je vyzkoušej a u Q1 dolož rozhodnutí konkrétní hodnotou. Pozor na volbu čísel, která by záměnu skryla.

## 2. Tři výrazy a jejich derivace

Spusť skript a prohlédni si výpisy (výsledek nebude „hezký“, zjednodušování je bonus).

**Úkol 2.** Napiš (v souboru `du2.py`) rekurzivní funkci `count_nodes(expr)`, která spočítá uzly stromu. `Const` i `Var` jsou jeden uzel, ostatní uzly počítají sebe a své potomky. Rozliš případy pomocí `isinstance` se třídami `BinaryExpr`, `UnaryExpr`, `Pow`. Vypiš počty uzlů $f$, $f'$ a $f''$ pro všechny tři výrazy.

**Otázka Q1.** Jak rychle roste velikost stromu s každou derivací? Které pravidlo za to může nejvíc a proč? (Nápověda: kolikrát se v pravidle pro součin objeví každý z podstromů $u$, $v$?)

**Tvoje odpověď (Q1):**

*(doplň)*

## 3. Ověření

Textový výpis derivace se špatně kontroluje okem a „vypadá správně“ i tehdy, když správně není. Použij proto **nezávislé orákulum** (→ 03 §3): centrální diferenci

$$f'(t) \approx \frac{f(t+h) - f(t-h)}{2h}, \qquad h = 10^{-5}.$$

**Úkol 3.** Napiš funkci `check_derivative(f, points, h=1e-5, rtol=1e-6)`, která pro každý bod vypíše řádek tabulky: $t$, hodnota `f.diff().evaluate(t)`, centrální diference, relativní rozdíl. Pomocí `assert` a `math.isclose` (s malou `abs_tol` pro body, kde je derivace blízko nuly) ověří shodu. Spusť ji pro $f_1, f_2, f_3$ v bodech $t \in \{-1;\ -0{,}3;\ 0{,}2;\ 0{,}9;\ 1{,}7\}$.

Jako další nezávislou kontrolu můžeš použít `sympy.diff` (→ 04 §5); povinná je centrální diference.

**Otázka Q2.**
1. Proč je `rtol = 1e-6` pro $h = 10^{-5}$ rozumná tolerance? Jaké chyby centrální diference čekáš (→ 03 §3) a proč nemá smysl chtít `rtol = 1e-12`?
2. Proč ověřujeme v **několika** bodech? Představ si chybnou implementaci `Sin.diff`, která zapomene vynásobit derivací argumentu (vrátí jen `Cos(self.arg)`). Ve kterém bodě $t > 0$ by ji kontrola jen pro výraz `Sin(x * x)` neodhalil? Ověř to výpočtem.
3. Tato kontrola ověřuje, že `diff()` je **v souladu** s `evaluate()`. Jakou chybu by proto nikdy neodhalil? Jak bys ji odhalil/a?

**Tvoje odpověď (Q2):**

*(doplň)*

## 4. Podíl pomocí `Inv`

**Úkol 4.** Sestav $g(x) = \dfrac{x + 1}{x^2 + 1}$ pomocí operátoru `/`. Derivaci **spočítej ručně** podle vzorce pro derivaci podílu, zjednoduš ji a zapiš jako obyčejnou funkci `dg_hand(t)`. Porovnej ji s `g.diff().evaluate(t)` v bodech `POINTS` a spusť na $g$ i `check_derivative`.

**Otázka Q3.** Kde přesně se v `Inv.diff` uplatní řetízkové pravidlo? Co by se stalo (pro jaké výrazy by výsledek byl špatně a pro jaké by náhodou vyšel správně), kdybys v `Inv.diff` vynechal/a `arg.diff()`?

**Otázka Q4.** Proč `Pow.diff` potřebuje `base.diff()`, i když „derivace $x^n$ je přece $n x^{n-1}$“? Proč `Pow` záměrně připouští jen celočíselný exponent? Co by se změnilo pro `Pow(x, 0.5)` v bodě $x < 0$ a pro $x = 0$?

**Tvoje odpověď (Q3, Q4):**

*(doplň)*

## Bonus (+2 b): `simplify()`

Doplň metody `simplify()` ve skriptu (v `Add`, `Mul`, `Pow`, `UnaryExpr`; `Const` a `Var` vrací samy sebe). Vrací výraz se stejnou hodnotou a jednodušší strukturou; původní uzly nemění. List může vrátit sám sebe. Pravidla používej v bodech, kde je původní výraz definovaný – například `0 * Log(x)` stále vyžaduje kladné `x`. Implementuj aspoň tato pravidla, rekurzivně odspodu:

- $e + 0 \to e$, $0 + e \to e$, $e \cdot 0 \to 0$, $e \cdot 1 \to e$, $1 \cdot e \to e$, $e^0 \to 1$, $e^1 \to e$,
- sčítání a násobení dvou konstant spočítej (constant folding), u funkcí s konstantním argumentem také (pozor na `Log` a `Inv` mimo definiční obor – tam výraz nech být),
- $c_1 \cdot (c_2 \cdot e) \to (c_1 c_2)\cdot e$.

Ukaž na třech výrazech z části 2, že zjednodušená derivace je **kratší** (`len(str(...))`) a v 20 náhodných bodech (`random.Random(42)`) má **stejnou hodnotu**.

## Příprava na obhajobu

U ústní obhajoby (bez AI) tě typicky požádáme o drobné rozšíření přímo na místě a můžeme se zeptat například:
- Změň argument jedné funkce z proměnné na její násobek. Co to udělá s derivací? Ukaž rozhodující místo ve stromu a ověř v novém bodě.
- Proč `Inv.diff` potřebuje `arg.diff()`?
- Co vrátí `Log(Const(-1)).evaluate(0.0)` a proč je výjimka lepší než `nan`?
- Proč `Expr.__add__` vrací pro řetězec `NotImplemented`, a ne rovnou `TypeError`?

## Použití AI

*Napiš 1–3 věty: použil/a jsi AI? Na co ses ptal/a agenta `tutor` (nebo jiného chatu v režimu tutora) a co sis ověřil/a sám/sama? „AI jsem nepoužil/a“ je také platná odpověď.*
