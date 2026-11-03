# Kontrolní test 2 – ukázka s řešením

> 🚫 **Režim AI: bez AI.** Test píšeš na papír (nebo na zamčeném počítači) bez asistenta, bez internetu a bez spouštění kódu.

**Kdy:** začátek cvičení v týdnu 7 · **čas:** 20 minut · **body:** 10 (brána: aspoň 5 bodů; jeden opravný pokus v týdnu 8).
**Látka:** paměťový model NumPy (tvar, datový typ, pohled/kopie), broadcasting (rozšiřování tvarů), floaty v NumPy, lineární algebra a podmíněnost (→ 05a–05d, 06a–06c).

Ve všech úlohách platí `import numpy as np` a NumPy ≥ 2.0. U úloh „co vypíše“ napiš přesný výstup, nebo název výjimky, pokud nastane.
Tahle ukázka má stejnou strukturu i obtížnost jako ostrý test (ostré varianty mají stejné typy úloh, ale jiný kód, čísla a tvary). Nejdřív ji zkus vyřešit sám/sama a teprve pak si rozbal řešení.

---

### Úloha 1 (1 b) – tvar výsledku

```python
a = np.zeros((3, 1))
b = np.ones(4)
print((a + b).shape)
```

<details><summary>💡 Řešení</summary>

`(3, 4)`. Tvary se porovnávají zprava: `(3, 1)` a `(4,)` → `b` se chápe jako `(1, 4)`; osy délky 1 se roztáhnou → `(3, 4)`.

</details>

### Úloha 2 (1 b) – tvar výsledku, nebo chyba?

```python
x = np.zeros((2, 3))
w = np.array([10.0, 20.0])
print((x * w).shape)
```

<details><summary>💡 Řešení</summary>

`ValueError` (operands could not be broadcast together with shapes (2,3) (2,)). Zprava se porovná 3 s 2 – nejsou stejné a žádná není 1. Oprava, pokud má `w` škálovat řádky: `x * w[:, None]` (tvar `(2, 1)`).

</details>

### Úloha 3 (1 b) – pohled, nebo kopie? (řez)

```python
a = np.arange(6)
b = a[::2]
b[0] = 99
print(a)
```

<details><summary>💡 Řešení</summary>

`[99  1  2  3  4  5]`. Základní řez (slice) vrací **pohled** (view) – sdílí paměť s `a`, jen má jiný krok (stride). Zápis do `b` mění `a`.

</details>

### Úloha 4 (1 b) – pohled, nebo kopie? (pokročilé indexování)

```python
a = np.arange(6)
c = a[[0, 2]]
c[0] = 99
print(a)
```

<details><summary>💡 Řešení</summary>

`[0 1 2 3 4 5]`. Pokročilé indexování (fancy indexing) seznamem indexů vždy vytváří **kopii**; `a` se nezmění.

</details>

### Úloha 5 (1 b) – sdílí paměť?

```python
M = np.arange(6).reshape(2, 3)
r = M.T.reshape(-1)
print(r, np.shares_memory(M, r))
```

<details><summary>💡 Řešení</summary>

`[0 3 1 4 2 5] False`. `M.T` je pohled, ale není souvislý v paměti v pořadí C; zploštění v pořadí řádků transponované matice nejde vyjádřit jedním krokem v paměti, proto `reshape` musí udělat kopii. (Naproti tomu `M.reshape(-1)` je pohled.)

</details>

### Úloha 6 (1 b) – datový typ

```python
x = np.ones(3, dtype=np.float32)
print((x + 3.0).dtype, (x + np.float64(3.0)).dtype)
```

<details><summary>💡 Řešení</summary>

`float32 float64`. Podle pravidel NEP 50 (NumPy ≥ 2) je obyčejné Pythonovské číslo `3.0` „slabé“ a typ pole nezmění. `np.float64` je ale skutečný datový typ NumPy, takže výsledek se povýší na `float64`.

</details>

### Úloha 7 (1 b) – porovnání s tolerancí

```python
print(np.isclose(1e-10, 2e-10))
```
Co se vypíše a proč? Jak to opravit, pokud porovnáváš veličiny řádu 1e-10?

<details><summary>💡 Řešení</summary>

`True`. `np.isclose` má výchozí `atol=1e-8`; rozdíl `1e-10` je pod absolutní tolerancí, přestože je jedno číslo dvojnásobkem druhého. Pro malé veličiny nastav `atol` vědomě (např. `atol=0` a `rtol=1e-6`) nebo veličiny škáluj.

</details>

### Úloha 8 (2 b) – který řádek je špatně a proč?

```python
A = build_matrix(n)                 # čtvercová matice n × n
b = build_rhs(n)
if np.linalg.det(A) == 0:           # (1)
    raise ValueError("A je singulární")
x = np.linalg.inv(A) @ b            # (2)
```

<details><summary>💡 Řešení</summary>

Oba označené řádky (1 b za každý):

1. Determinant **neměří** blízkost k singularitě a test `== 0` u floatu nedává smysl: `det(0.1 * np.eye(100)) = 1e-100`, přitom matice je dokonale podmíněná (`cond = 1`). Správně: `np.linalg.cond(A)` (porovnat s `1/eps`), případně zachytit `LinAlgError` ze `solve`.
2. `inv(A) @ b` je pomalejší (≈ 3× víc operací) a méně přesné než `np.linalg.solve(A, b)` (LU rozklad a dosazení). Správně: `x = np.linalg.solve(A, b)` a zkontrolovat reziduum `np.linalg.norm(A @ x - b)`.

</details>

### Úloha 9 (1 b) – krátký výpočet

Řešíš soustavu s maticí, jejíž číslo podmíněnosti je $\kappa(A) \approx 10^{12}$, ve `float64`. Kolik platných číslic řešení můžeš zhruba očekávat?

<details><summary>💡 Řešení</summary>

Relativní chyba řešení je až $\approx \kappa(A)\cdot\varepsilon \approx 10^{12} \cdot 2{,}2\cdot 10^{-16} \approx 2\cdot 10^{-4}$, tj. ztratíš asi 12 ze ~16 číslic a zbudou **asi 3–4 platné číslice**.

</details>

---

**Bodování:** 9 úloh, celkem 10 bodů (úloha 8 za 2 b). U „co vypíše“ je bod jen za přesný výstup (formát čísel tolerujeme), u „proč“ stačí jedna správná věta.
