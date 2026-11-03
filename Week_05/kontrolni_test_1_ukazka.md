# Kontrolní test 1 · ukázka s řešením

> 🚫 **Režim AI: bez AI.** Test se píše na papíře (nebo na zamčeném počítači) bez poznámek, bez počítače a bez AI.

**Kdy:** prvních 20 minut cvičení v týdnu 5 · **Rozsah:** 8 úloh, 10 bodů · **Podmínka zápočtu:** aspoň 5 bodů (jeden opravný termín v týdnu 6).
**Látka:** jména a odkazy, měnitelné a neměnné objekty, `+=`, obory platnosti, výchozí argumenty, floaty, jejich porovnávání a katastrofické krácení, výjimky, generátory (týdny 2–4).

**Jak odpovídat:** u „Co vypíše?“ napiš přesný výstup každého `print` (řádek po řádku); pokud kód skončí výjimkou, napiš, co se vypsalo předtím, a **typ výjimky**. Kde se ptáme „proč“, stačí jedna věta. Tahle ukázka má stejnou strukturu jako ostrý test; úlohy v testu jsou jiné.

---

## Úloha 1 (1 b) · Co vypíše?

```python
a = [1, 2, 3]
b = a
b.append(4)
a = a + [5]
print(a, b)
```

<details><summary>💡 Řešení</summary>

```
[1, 2, 3, 4, 5] [1, 2, 3, 4]
```
`b = a` nevytvoří kopii – obě jména ukazují na tentýž seznam, takže `append` je vidět přes `a` i `b`. `a + [5]` ale vytvoří **nový** seznam a `=` na něj přesměruje jen jméno `a`; `b` dál ukazuje na původní.

</details>

## Úloha 2 (1 b) · Který výraz je přesnější?

Který z výrazů je pro $x = 10^{-9}$ přesnější a proč: `(1 - math.cos(x)) / x**2`, nebo `2 * math.sin(x / 2)**2 / x**2`? (Přesná hodnota je téměř přesně $1/2$.)

<details><summary>💡 Řešení</summary>

Druhý (vrátí `0.5`). `math.cos(1e-9)` = $1 - 5\cdot 10^{-19}$ se ve dvojité přesnosti zaokrouhlí přesně na `1.0` (strojové epsilon je ≈ $2{,}2\cdot 10^{-16}$), takže čitatel prvního výrazu je `0.0` a výsledek `0.0` – katastrofické krácení (→ 02b §6). Identita $1 - \cos x = 2\sin^2(x/2)$ odečítání odstraní.

</details>

## Úloha 3 (2 b) · Co vypíše a jak vypadá `t` na konci?

```python
t = ([1, 2], 3)
t[0].append(9)
print(t)
t[0] += [7]
print(t)
```

<details><summary>💡 Řešení</summary>

```
([1, 2, 9], 3)
TypeError
```
a po výjimce je `t == ([1, 2, 9, 7], 3)`.

N-tice je neměnná, ale obsahuje odkaz na **měnitelný** seznam – `append` mění seznam, ne n-tici (1 b). `t[0] += [7]` proběhne ve dvou krocích: nejdřív `list.__iadd__` seznam na místě rozšíří o 7, pak se Python pokusí výsledek **přiřadit** do `t[0]` – a to n-tice nedovolí → `TypeError`. Druhý `print` se už neprovede, ale seznam uvnitř je změněný (1 b).

</details>

## Úloha 4 (1 b) · Co vypíše?

```python
count = 0


def increment():
    count += 1
    return count


print(increment())
```

<details><summary>💡 Řešení</summary>

Nic, skončí výjimkou **`UnboundLocalError`**. Protože se ve funkci do `count` přiřazuje (`+=` je přiřazení), je `count` pro celou funkci **lokální** jméno. Při `count += 1` se čte lokální `count`, které ještě nemá hodnotu. (Oprava: předat hodnotu parametrem a vrátit výsledek; `global` jen výjimečně.)

</details>

## Úloha 5 (1 b) · Co vypíše? Jak funkci opravíš?

```python
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket


print(add_item(1), add_item(2))
```

<details><summary>💡 Řešení</summary>

```
[1, 2] [1, 2]
```
Výchozí hodnota se vyhodnotí **jednou** při definici funkce, takže obě volání sdílejí tentýž seznam. Navíc `print` dostane dvakrát **odkaz na tentýž objekt** a vypíše ho až po obou voláních – proto dvakrát `[1, 2]`, ne `[1] [1, 2]`. Oprava: `def add_item(item, bucket=None):` a uvnitř `if bucket is None: bucket = []`.

</details>

## Úloha 6 (2 b) · Floaty

```python
import math

x = 0.1 + 0.2
```

Které z výrazů mají hodnotu `True`? U výrazu (d) vysvětli, proč dopadne tak, jak dopadne, a oprav ho.

(a) `x == 0.3`  (b) `math.isclose(x, 0.3)`  (c) `abs(x - 0.3) < 1e-20`  (d) `math.isclose(x - 0.3, 0.0)`

<details><summary>💡 Řešení</summary>

Jen **(b)** (1 b). `0.1`, `0.2` ani `0.3` nejsou v binární soustavě přesně zobrazitelné a `x = 0.30000000000000004`, rozdíl `x − 0.3 ≈ 5.6e-17` – tedy (a) a (c) jsou `False` (tolerance `1e-20` je menší než vzdálenost sousedních floatů u 0.3).

(d) je `False`, protože `math.isclose` má výchozí `abs_tol=0.0` a relativní tolerance vůči nule je nula – „blízko nuly“ tak splní jen přesná nula. Oprava: `math.isclose(x - 0.3, 0.0, abs_tol=1e-12)` (absolutní tolerance zvolená podle velikosti dat) (1 b).

</details>

## Úloha 7 (1 b) · Co vypíše?

```python
def f(x):
    try:
        print("A")
        r = 10 / x
    except ZeroDivisionError:
        print("B")
        return -1
    else:
        print("C")
        return r
    finally:
        print("D")


print(f(0))
```

<details><summary>💡 Řešení</summary>

```
A
B
D
-1
```
Dělení nulou skočí do `except` (vypíše B, připraví návratovou hodnotu −1); `else` se při výjimce neprovede; `finally` se provede **vždy**, i když `except` už provedl `return`. Až pak funkce vrátí −1 a vnější `print` ho vypíše.

</details>

## Úloha 8 (1 b) · Co vypíše?

```python
squares = (n * n for n in range(4))
print(sum(squares))
print(list(squares))
```

<details><summary>💡 Řešení</summary>

```
14
[]
```
`(…)` je generátorový výraz – iterátor, který se dá projít **jen jednou**. `sum` ho vyčerpá (0 + 1 + 4 + 9 = 14), `list` pak dostane prázdný iterátor. Kdo chce data použít dvakrát, uloží si seznam (`[n * n for n in range(4)]`).

</details>

---

**Bodování:** úlohy 1, 2, 4, 5, 7, 8 po 1 b (za přesně správný výstup), úlohy 3 a 6 po 2 b (dílčí body podle řešení). Za správný typ výjimky bez správného předchozího výstupu se dává polovina bodu.
