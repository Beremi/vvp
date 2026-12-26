# Ověřovací checklist: je numerický výsledek opravdu správně?

Kód, který běží a vrací věrohodné číslo, ještě není správný. Ověření musí být **nezávislé na kódu
i na AI**: pokud očekávaná hodnota vznikla z výstupu ověřovaného kódu, potvrdí i jeho chybu. Použij aspoň dvě
různé kontroly z bodů 1–6. Od DU4 je vypiš v sekci **„Ověření“** a ke každé napiš, proč je nezávislá.

Nástroje z kurzu: `from vvp.verify import observed_order, convergence_table, assert_order, assert_close`
(→ 08 §1). Krátké kontroly můžeš psát přímo přes `numpy.testing`.

## Zkus nejdřív odhalit konkrétní chybu

1. Před kódem napiš očekávání a jeho zdroj. U numeriky navíc uveď, jak velký rozdíl je ještě přijatelný a proč.
2. Vyber věrohodnou chybnou variantu. Doba jízdy 1 s skryje vynechaný čas, matice 3 × 3 může skrýt prohozené osy.
3. Zvol případ, kde se návrhy rozcházejí. Spusť stejnou zkoušku na obou, případně ve vlastním pokusném skriptu. Zachovej dodané kontroly a tolerance.
4. Rozhodni, co se skutečně ověřilo. Shoda s knihovnou na stejné mřížce může potvrdit správný zápis metody a zároveň ponechat velkou chybu aproximace.

V [bloku 03](../Week_03/03_iterace_vyjimky_overovani.ipynb) zkusíš záměrně vadnou variantu, v [bloku 10](../Week_10/10_testy_balicky_agent.ipynb) oddělíš chybu metody od chyby kódu.

## 1. Analytické řešení

- [ ] Existuje úloha se známým přesným výsledkem? (∫₀^π sin x dx = 2, y' = −y → y = e^(−t),
  vlastní čísla diskrétního Laplaceova operátoru, kořeny Legendreových polynomů, …)
- [ ] Je kontrolní úloha dost obecná? Konstantní nebo lineární funkce zvládne i chybná metoda.
- [ ] Porovnáváš s tolerancí odpovídající očekávané chybě metody (bod 7), ne se strojovým epsilon.

## 2. Řád konvergence

- [ ] Spočítej chybu pro řadu kroků h (n = 8, 16, 32, …) a pozorovaný řád
  `p = observed_order(h, err)`; porovnej s teorií (lichoběžník 2, Simpson 4, RK4 4, Euler 1).
- [ ] Vykresli chybu v log-log grafu s referenčními přímkami `C·h^p` (→ 07 §1).
- [ ] Nižší řád než očekávaný = chyba v kódu, nehladká úloha, nebo už vládne zaokrouhlovací chyba
  (příliš malé h). Zjisti, která možnost to je.
- [ ] Ve skriptu použij `assert_order(h, err, expected=4, tol=0.25)`. Případně spočítej lokální řád přímo: `np.log(err[:-1] / err[1:]) / np.log(h[:-1] / h[1:])`.

## 3. Invarianty a zákony zachování

- [ ] Co se nesmí měnit? Energie (kyvadlo, Verlet), hmotnost (difuze s Neumannovou podmínkou),
  hybnost, součty řádků, symetrie matice, pozitivita, monotonie, normalizace (∑ p = 1).
- [ ] Symetrie úlohy: zrcadlový vstup → zrcadlový výstup; permutace bodů nemění výsledek.
- [ ] Linearita: `L(a·u + b·v) = a·L(u) + b·L(v)`.
- [ ] Sleduj invariant v čase: drift energie u explicitního Eulera je očekávaný, u symplektické metody ne.

## 4. Referenční knihovna

- [ ] Porovnej s SciPy/NumPy (`integrate.quad`, `solve_ivp`, `linalg.solve`, `scipy.fft`).
- [ ] Referenční výsledek má **vlastní toleranci**: `quad` vrací i odhad chyby, `solve_ivp` má
  `rtol=1e-3` jako výchozí. Nastav přísnější (`rtol=1e-10, atol=1e-12`), jinak srovnáváš dvě nepřesnosti.
- [ ] Shoda s knihovnou nedokazuje správnost, pokud jsi zadal/a špatnou úlohu (jiné okrajové
  podmínky, jinou normalizaci FFT). Zkontroluj zadání obou výpočtů.

## 5. Vyrobené řešení (manufactured solution)

- [ ] Zvol hladké `u(x)` (např. `sin(πx)`), spočítej `f = L u` (ručně nebo SymPy), vyřeš `L u_h = f`
  a porovnej `u_h` s `u`. Pak zjisti řád konvergence (bod 2).
- [ ] Zvolené `u` musí splňovat okrajové podmínky úlohy.

## 6. Rezidua

- [ ] U soustavy `A x = b`: relativní reziduum `‖A x − b‖ / ‖b‖`. Malé reziduum při velkém čísle
  podmíněnosti `np.linalg.cond(A)` ještě neznamená přesné `x`.
- [ ] U nelineární rovnice: `|f(x*)|` i velikost posledního kroku; zkontroluj `OptimizeResult.success`
  a `message`.
- [ ] U ODR: dosaď řešení zpět (konečné diference `dy/dt − f(t, y)` na jemné síti).

## 7. Tolerance

- [ ] Floaty **nikdy** neporovnávej pomocí `==`. Používej `np.testing.assert_allclose(actual, desired, rtol=…, atol=…)`
  nebo `math.isclose`; celá čísla a booleovská pole `np.testing.assert_array_equal`.
- [ ] `rtol` ≈ 10× očekávaná chyba metody (z řádu konvergence nebo odhadu solveru). Zdůvodni ho
  v komentáři.
- [ ] `atol` jen tam, kde může být správná hodnota 0. Výchozí `np.allclose(atol=1e-8)` je
  nevhodné pro veličiny řádu 1e-10 i 1e+10.
- [ ] Tolerance **nikdy nepovoluj**, aby kontrola prošla. Nejdřív zjisti, proč neprošel.

## 8. Okrajové případy

- [ ] Prázdný vstup, jeden prvek, n = 1, nulový interval, záporné hodnoty, `nan`, `inf`.
- [ ] Velmi malé a velmi velké hodnoty (podtečení, přetečení), téměř singulární matice.
- [ ] Neplatné vstupy vyhazují srozumitelnou výjimku (`ValueError` s českou hláškou), nevracejí nesmysl.

## 9. Datové typy, přetečení, paměť

- [ ] `dtype` vstupů i výsledku: neztrácí se přesnost v `float32`? Pozor na NEP 50:
  `np.float32(3) + 3.0` zůstane `float32`.
- [ ] Celočíselná pole s pevnou šířkou přetékají potichu (`np.int64`, `np.uint8`); `np.arange(10)**20` je špatně.
- [ ] Celočíselné dělení `//` a výsledek `np.array([1, 2]) / 2` (float).
- [ ] Pohled vs. kopie: nemění funkce vstupní pole? (`np.shares_memory`, kontrola vstupu po volání)
- [ ] Katastrofické krácení: odečítání blízkých čísel, `1 − cos x` pro malé x, `log1p`, `expm1`,
  stabilní vzorec pro rozptyl.

## 10. Reprodukovatelnost

- [ ] Náhodná čísla: `rng = np.random.default_rng(42)`; výsledek se při opakování nemění.
- [ ] Výpočet a kontroly projdou po spuštění příkazů z pracovní složky v nových procesech.
- [ ] Výsledky, které zmiňuješ v textu, vznikly v posledním běhu, ne v nějakém dřívějším.
