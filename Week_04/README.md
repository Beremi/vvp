# 04 · Úlohy: funkce, uzávěry, třídy

**Úlohy 1–5, ≈ 50 min.** Výklad najdeš v `kurz/Week_04/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_04 || cp -r kurz/Week_04 cviceni/
cd cviceni/Week_04
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [vectors.py](vectors.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🚫 Odhadni výstup

[u01.py](u01.py) · `python u01.py`

U každého úryvku **bez spouštění** urči, co vypíše. Do slovníku `predictions` zapiš vypsané hodnoty oddělené mezerou (např. `"10 20"`). Když úryvek skončí výjimkou, připiš na konec její jméno (`"5 NameError"`, nebo jen `"NameError"`, když se nic nevypíše). Každý úryvek běží v **čerstvém** prostoru jmen. Úryvky si nespouštěj dřív, než odhad zapíšeš – kontrola je spustí za tebe.

**Úryvek 1**
```python
def foo():
    global x
    x = 20

x = 10
print(x)
foo()
print(x)
```

**Úryvek 2**
```python
def foo():
    y = 30
    print(y)

y = 20
foo()
print(y)
```

**Úryvek 3**
```python
def foo1():
    def foo2():
        nonlocal z
        z = 100
    z = 50
    print(z)
    foo2()
    print(z)

foo1()
```

**Úryvek 4**
```python
x = 1
def foo1():
    x = 2
    def foo2():
        global x
        x = 3
    print(x)
    foo2()
    print(x)

foo1()
print(x)
```

**Úryvek 5**
```python
def foo1(a):
    a = 40
    print(a)

a = 30
foo1(a)
print(a)
```

**Úryvek 6**
```python
def funkce():
    x = 10

x = 5
print(x)
funkce()
print(x)
```

**Úryvek 7**
```python
x = 5

def vnejsi_funkce():
    x = 10

    def vnitrni_funkce():
        print(x)

    vnitrni_funkce()

vnejsi_funkce()
```

**Úryvek 8**
```python
x = 10

def funkce():
    x += 1

funkce()
print(x)
```

**Úryvek 9** (pozor: chybu, kterou Python najde už při překladu, hlásí dřív, než cokoli spustí)
```python
x = 1
def foo4():
    global x
    x = 2
    def vnitrni():
        nonlocal x
        x = 3
    print(x)
    vnitrni()
    print(x)

print(x)
foo4()
print(x)
```

<details><summary>Vysvětlení</summary>

1. `global x` – přiřazení ve funkci přepíše **globální** `x` → `10 20`.
2. `y = 30` ve funkci vytvoří **lokální** jméno, globální `y` zůstane → `30 20`.
3. `nonlocal z` přepíše `z` v obalující funkci `foo1` → `50 100`.
4. `foo2` přepíše **globální** `x` na 3, ale `foo1` vidí své lokální `x = 2` → `2 2 3`.
5. Přiřazení do parametru jen přesměruje lokální jméno `a` → `40 30`.
6. Lokální `x = 10` zanikne s koncem volání → `5 5`.
7. `vnitrni_funkce` najde `x` v obalující funkci (E v LEGB) → `10`.
8. `x += 1` je přiřazení, takže `x` je lokální v celé funkci; čtení před přiřazením skončí `UnboundLocalError` dřív než `print`.
9. `nonlocal x` hledá `x` v obalující **funkci**, kde je ale deklarované jako `global`. Python to zjistí už při překladu celého bloku kódu (`SyntaxError: no binding for nonlocal 'x' found`), takže se **nevypíše nic**.

</details>

## 2. 🚫 Továrna na Taylorův polynom

[u02.py](u02.py) · `python u02.py`

Napiš `make_taylor_exp(n)`, která vrátí funkci `p(x)`: Taylorův polynom funkce $e^x$ stupně $n$ v bodě 0, vyhodnocený Hornerovým schématem (→ 04 §1). Koeficienty $1/k!$ spočítej **jednou** při vytvoření funkce (další z předchozího dělením) a ulož je jako n-tici – uzávěr si je pamatuje, při volání `p(x)` se už nepočítají.

Kontrola ověří, že uzávěr obsahuje n-tici koeficientů, porovná `p` s přímým součtem $\sum x^k/k!$ a ověří, že stupeň 20 dá $e$ na plnou přesnost.

## 3. 🤝 Líná posloupnost `Squares`

[u03.py](u03.py) · `python u03.py`

Napiš třídu `Squares(n)`, která se chová jako posloupnost $0^2, 1^2, \dots, (n-1)^2$, ale **nic si neukládá** (prvky počítá až při přístupu):
- `__len__`,
- `__getitem__` pro `int` (i záporný index; mimo rozsah vyhoď `IndexError`) i pro řez (`slice`): vrať seznam a pomoz si metodou `index.indices(len(self))`, která vrátí `(start, stop, step)` už upravené na délku,
- `__iter__` jako generátor.

Kontrola ověří indexy, řezy, iteraci a že `Squares(10**12)` nespotřebuje paměť.

**Před návrhem kódu** vyber hraniční index a vysvětli, jak bez alokace poznáš, jestli je posloupnost opravdu líná. Při práci s chatem nejdřív napiš vstupy, výstupy a omezení. Návrh posuď a vlož ručně. Výsledek vysvětli bez chatu.

**Moje kontrola** · vstup … · očekávání a jeho zdroj … · výsledek …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a nebo odmítl/a a proč …

## 4. 🤖 Vektor otočený na správnou stranu

**Úprava** [vectors.py](vectors.py) · **ověření** `python check.py`

Po doplnění spusť například `python vectors.py 1 0 90`. Změň vstup a předem odhadni, co se změní na výstupu. Popis argumentů vypíše `python vectors.py --help`.

V `vectors.py` je třída `Vector2D` z hlavního notebooku (→ 04 §3). Doplň do ní:
- `cross(other)` – „vektorový součin“ v rovině $x_1 y_2 - y_1 x_2$ (z-složka 3D součinu),
- `rotate(phi)` – vrátí **nový** vektor otočený o úhel `phi` (radiány) proti směru hodinových ručiček, původní se nemění,
- `__iter__`, aby fungovalo rozbalení `x, y = v`.

Kontrola ověří kolmost po otočení o $\pi/2$, zachování délky a že otočení obou vektorů nemění `cross`.

**Rozsah a vlastní zkouška.** Agent smí doplnit jen tři chybějící metody ve třídě `Vector2D`. Načrtni si obraz vektoru (1, 0) pro kladnou čtvrtotáčku. Vlastní zkoušku orientace přidej pod dodanou kontrolu, původní objekt po volání znovu přečti.

<details><summary>Varianta bez agenta · návrh k recenzi</summary>

Návrh používá obvyklý vzorec pro rotaci, ale před dosazením změní znaménko úhlu. Otestuj ho na své šipce. Metody můžeš doplnit ručně podle vlastního náčrtu.

</details>

**Před změnou** · vstup a očekávání včetně důvodu … · povolený zásah … · co bude důvodem k odmítnutí …

**Po změně.** Které dodané kontroly by prošly i při obráceném směru? Co rozhodlo o převzetí?

Moje pozorování … · rozhodnutí a důvod …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a a jak jsem to ověřil/a …

## 5. 🧑‍🏫 Kritika návrhu

[u05.py](u05.py) · `python u05.py`

Dostal/a jsi dva návrhy uzavřeného intervalu. První při násobení vždy násobí dolní mez dolní a horní mez horní. Druhý přidává společného předka pro mnoho typů množin a chybné pořadí mezí bez upozornění prohodí. Najdi aspoň tři rizika a vyber malý příklad, na kterém chování poznáš. Tutor může vysvětlit pojmy, kód piš samostatně.

napiš vlastní třídu `Interval` (metody dohromady nejvýš 30 řádků) s `__repr__`, `__add__`, `__sub__` ($[a, b] - [c, d] = [a - d,\ b - c]$), `__mul__`, `__contains__` a vlastností `width`. Pro `lo > hi` vyhoď `ValueError`.

Tutora se můžeš zeptat třeba: „Proč musí součin intervalů brát minimum a maximum ze čtyř součinů krajních bodů? Ukaž mi protipříklad.“ Kontrola ověří součin se zápornými mezemi, součet, rozdíl, šířku a obsahování bodu.

**Moje kritika:** *(doplň)*

Použití AI: …

> **Pozor.** Rigorózní intervalová aritmetika zaokrouhluje meze směrem ven (dolní dolů, horní nahoru), jinak může zaokrouhlovací chyba „vystrčit“ přesný výsledek z intervalu. Dodaná kontrola to nevidí, protože počítá ve floatech se stejným zaokrouhlením. Asistent to sám nezmíní; když na tom záleží, zeptej se výslovně.

## Navíc (doma)

### 6. 🚫 Cache prvočísel třikrát

[u06.py](u06.py) · `python u06.py`

Výpočet prvních $n$ prvočísel je drahý, tak si nalezená prvočísla zapamatujeme. Napiš tři varianty:

a) `primes_cached(n, _cache=[2])` – cache je **záměrně** měnitelný výchozí argument (→ 04 §1); dopočítají se jen chybějící prvočísla a funkce vrací **kopii** prvních `n` prvků, aby volající cache nepoškodil.

b) `make_prime_finder()` – továrna, která vrátí funkci `first_primes(n)` s cache v uzávěru (každá „vyhledávačka“ má svou).

c) `nth_prime(k)` (`nth_prime(1) == 2`) s dekorátorem `@functools.cache`.

Která varianta je nejčitelnější a nejbezpečnější? Odpověz jednou větou pod kódem.

**Tvoje odpověď:** *(doplň)*

### 7. 🚫 Zlomek `Ratio`

[u07.py](u07.py) · `python u07.py`

Napiš neměnnou třídu `Ratio(num, den)` pro racionální čísla (potřebuješ `functools.total_ordering`, → 04x §1):

- v `__init__` zlomek **normalizuj**: zkrať pomocí `math.gcd`, znaménko přesuň do čitatele; pro `den == 0` vyhoď `ValueError`,
- `+`, `-`, `*`, `/` mezi dvěma `Ratio` i s `int` na **obou** stranách (`Ratio(1, 2) + 1`, `1 + Ratio(1, 2)`); s jinými typy vrať `NotImplemented`; dělení nulovým zlomkem vyhodí `ZeroDivisionError`,
- `__neg__`, `__float__`, `__repr__` (`Ratio(3, 4)`), `__eq__` (jen mezi `Ratio`) a `__lt__`, ostatní porovnání doplní `@functools.total_ordering`,
- `__hash__` – zlomek je neměnný, hashuj n-tici `(num, den)`.

Kontrola porovná několik dvojic s `fractions.Fraction`, včetně záporných hodnot a nuly.

> **Pozor.** Kdyby `__eq__` porovnával i s `int` (`Ratio(2, 1) == 2`), musel by platit i `hash(Ratio(2, 1)) == hash(2)`. Proto porovnáváme jen zlomky se zlomky.

### 8. 🚫 Vlastní výjimka s atributy

[u08.py](u08.py) · `python u08.py`

Napiš výjimku `ConvergenceError(RuntimeError)`, která si v atributech `iterations` a `residual` pamatuje počet kroků a poslední reziduum $|f(x)|$ a předá rodiči srozumitelnou zprávu (`super().__init__(...)`, → 04 §4). Pak napiš `newton(f, df, x0, tol=1e-12, max_iter=50)`, která vrátí kořen, nebo tuto výjimku vyhodí. Vyzkoušej ji na $x^2 - 2$ a na $x^2 + 1$ (reálný kořen nemá).

### 9. 🚫 SymPy jako příprava na DU2

[u09.py](u09.py) · `python u09.py`

V DU2 postavíš strom výrazu a jeho derivaci. Připrav si nezávislé hodnoty: pro $f(x) = \sin(x + \cos(x^2)) + 1$ (výraz `f1` z DU2) spočítej `sym.diff` a vyčísli derivaci v bodech `POINTS` jako seznam floatů `sympy_values` (→ 04 §5). V DU2 je pak můžeš porovnat s `f1.diff().evaluate(t)`. Kontrola porovná hodnoty s referenčními.

## Výzva

### 10. 🚫 Měření jako `@dataclass(frozen=True)`

[u10.py](u10.py) · `python u10.py`

1. Definuj `Measurement` jako `@dataclass(frozen=True, order=True)` s poli `t: float`, `value: float`, `unit: str = "m"` (→ 04 §4).
2. Ze seznamu `raw` vytvoř seznam měření `data` seřazený podle času (stačí `sorted` – proč?).
3. Seskup měření podle jednotky do slovníku `by_unit` (jednotka → seznam měření).
4. Napiš `describe(m)` s `match` a vzory tříd (→ 04x §1): pro `unit == "°C"` a `value < 0` vrať `"mráz"`, pro ostatní `"°C"` vrať `"teplota"`, pro `"m"` vrať `"délka"`, jinak `"neznámé"`.

## Co dál

- **DU2 „Symbolická derivace stromem výrazů“** je zveřejněný (termín: neděle 6. týdne): strom výrazu, `evaluate`, `diff` a ověření centrální diferencí, SymPy jako kontrola navíc. **DU1** odevzdáváš v neděli 5. týdne.
- Blok 5: NumPy a pole v paměti.
