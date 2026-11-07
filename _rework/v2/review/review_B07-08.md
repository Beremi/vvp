# Review v2 – bloky 07 a 08 (+ DU4, 07x, 08x, kontrolní test 2)

Rozsah: `Week_07/`, `Week_08/`, `_solutions/Week_07/`, `_solutions/Week_08/` (vč. DU4), `_solutions/kontrolni_testy/test2_*`, `Week_07/kontrolni_test_2_ukazka.md`. Všechny snippety kontrolního testu (ukázka + A, B, C) i všechna čísla v próze jsem spustil/ověřil v tomto prostředí (NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2).

## Opraveno

### Kontrolní test 2
- **Ekvivalence variant / body:** varianta C měla 2 b za úlohy 6 a 7, ostatní varianty i ukázka za 5 a 7. C §5 rozšířena na dvoudílnou otázku (`x - 1` v `uint8` + `(x - 1.0).dtype`, 2 b, paralelní k A §5 a B §5), C §6 (`arange` s float krokem) teď za 1 b. Všechny čtyři sady: 8 úloh, 10 b, úlohy 5 a 7 po 2 b.
- **Věcná chyba C §6:** „`0.3/0.1` je ve floatu o kousek víc než 3“ je špatně (0.3/0.1 = 2.9999999999999996); správně `(1.3 − 1.0)/0.1 = 3.0000000000000004`.
- B §6: nejasné „se k jedničce neveze“ → vysvětlení přes NEP 50 a polovinu mezery mezi floaty. C §7: „správně `eig` (nebo `eigvals`)“ – B06 učí `eig`.
- Ověřena zodpověditelnost z B05–B06 (NEP 50, přetečení `int8`/`uint8`, `ravel`/`T.reshape` pohled vs. kopie, maska vs. přiřazení, `isclose`/`allclose` a `atol`, `arange` s float krokem, `nbytes`, `finfo`, `det`/`inv`/`solve`, `eigh` na nesymetrické, `svd` → `Vh`, normální rovnice κ², κ·ε). A §8 (počet půlení kroku) je čistá aritmetika + B03.

### B07 hlavní notebook (`07_grafy`)
- Čas (kontrolní blok, 80 min): `subplot_mosaic`, §2.4 směrové pole (`quiver`/`streamplot`) a 🔮 „log osa a záporná data“ přesunuty do `07x` (§1, §2, §3); v hlavním notebooku zůstala jedna věta s odkazem.
- Hlavička: kontrolní test tučně jako v B05. Čeština: `zkoumal/a`, `viděl/a`, interpunkce „– tabulátor –,“.
- Výpis `extent` bez `np.float64(...)`.
- Solution-note u obou 💬 ukázek: záloha není skutečný záznam → nahradit po testovacím kole (leden 2027), odhad kreditů; tip pro časovou tíseň (§3.2 jen graf 1).

### B07 úlohy (`07_ukoly`)
- Rozpočet AI konkrétně v hlavičce: ≈ 6 kol / 15 kreditů (úloha 4 dvě kola, 2 a 3 po jednom, doma 6 jedno; ostatní 🤝 bez AI možné).
- Úlohy 2 a 3: konkrétní návod, co patří do *Omezení*/*Ověření* při jednom kole s asistentem (dřív jen „napiš podle šablony“ bez místa a rozsahu).
- Úloha 4: rozbitá věta („[0, 10] s s obálkou“) přepsána; kredity „dvě kola, ≈ 3–6“. Úloha 5: „Běží (až na poslední řádek)“ neodpovídalo kódu s `try`. Vzorová odpověď úlohy 3: „zkreslení“, „ve sloupci“.

### 07x
- Nové části: mozaika (§1), směrové pole (§2), log osa se zápornými daty (🔮 v §3); úvod a Shrnutí aktualizovány; proměnné přejmenovány, aby nekolidovaly s `X, Y` v §3.

### B08 hlavní notebook (`08_scipy_integrace_ode_fit`)
- Čas: buňka s měřením řádu interpolace (byla doslova řešením úlohy 2 🚫) a Rungeův jev (je v `08x` §7.4 a v úloze 9) nahrazeny jednou větou s odkazy; buňka s κ Vandermondovy matice zrušena, čísla (5·10¹¹ vs. 3·10³, ověřeno) přesunuta do textu.
- Věcné: RK4 „narazí na zaokrouhlení kolem 1e-14“ → skutečně ≈ 1e-16 pod h ≈ 1e-3 (změřeno); „explicitní difuze v bloku 9“ → je v DU5, ne v hlavním notebooku B09.
- `✏️` v próze (2×) nahrazeno slovy; `nezkontroloval/a`; solution-note obou 💬 ukázek s poznámkou o náhradě zálohy a odhadem kreditů.

### B08 úlohy (`08_ukoly`)
- Rozpočet AI v hlavičce (≈ 6 kol; úloha 5 dvě, 3 a 4 po jednom; kredity šetřit na DU4).
- **Úloha 4 přepracována:** původní zadání (RK45 vs. BDF pro k = 1000 + analytické řešení) bylo kopií buňky z hlavního notebooku §3. Nově „Tuhost roste s k“ (k = 10…10⁴): `nfev` RK45 roste ≈ úměrně k (medián h·k → 3,25), BDF stálé; kontrola chyb, růstu a `y_exact(t, k)`; vzorová odpověď v solution-note.
- **Úloha 10:** polynom byl přesně P₅ = příklad z hlavního notebooku §5 → nyní T₇ s analytickými kořeny cos((2k−1)π/14) a otázkou na Čebyševovy uzly (vazba na úlohu 9); kontrola bez rodově zabarvené hlášky.
- Úloha 5 kredity „dvě kola, ≈ 2–6“; úloha 11 odkazuje na `07x` §2 (streamplot se přesunul).

### DU4
- Instrukce sjednoceny se standardním textem `docs/odevzdavani.md` („Řešení piš do …“, „5 minut v bloku“). Odkaz „viz 08 §4.1“ → „→ 08 §4.1“. Popisky `[–]` → `[-]` jako v celém kurzu.
- Solution-notes podle skutečných výstupů: řád RK4 ≈ 3,9 (lokálně 3,8 → 4,0); chyby period „≲ 1e-10“; chaos: odchylka dosáhne O(1) mezi t ≈ 100 a 125 (ne 150); „PP“ rozepsáno.
- Skrytý test: zastaralý komentář „08b dovoluje … ValueError“ (v2 `integrate_fixed` zaokrouhluje počet kroků) opraven. Testy: master 34/34, veřejné sbírání 12.

## Časový plán (heuristika 0,5·slova/130 + 0,8·kód + 2·box + ✏️; 💬 +≈ 2 min živé režie)

| B07 (kontrolní blok, 80 min) | po opravě | plán |
|---|---|---|
| Úvod + Cíle | 1,5 | – |
| §1 Anatomie a konvergenční graf (+ ✏️ 8) | 30,5 | 25 |
| §2 Rozložení a typy grafů (+ ✏️ 7) | 27,0 | 30 |
| §3 Graf s asistentem (2 × 💬, ✏️ 8) | 16,9 + 4 | 25 |
| Shrnutí | 0,5 | – |
| **Celkem** | **≈ 80** (před opravou ≈ 85) | 80 |

| B08 (90 min dle outline, ≤ 95) | po opravě | plán |
|---|---|---|
| Úvod + Cíle | 1,4 | – |
| §1 Ověřování, kvadratura (+ ✏️ 8) | 23,3 | 25 |
| §2 `solve_ivp`, vlastní RK4 (+ ✏️ 8) | 22,3 | 25 |
| §3 Invarianty, události, tuhost (💬) | 14,2 + 2 | 20 |
| §4 Interpolace/fit, `curve_fit` (✏️ 8, 💬) + §5 Kořeny + Shrnutí | 29,0 + 2 | 20 |
| **Celkem** | **≈ 94** (před opravou ≈ 97) | 90 |

Jádro úloh: B07 8 + 10 + 6 + 15 + 7 = **46 min**; B08 6 + 7 + 7 + 8 (nová úloha 4) + 12 + 10 = **50 min**. Běh: hlavní notebooky 6 s / 3 s, 07x 8 s, 08x 2 s.

## Ponecháno záměrně
- Odchylky implementátora od outline, které jsou lepší: ✏️ 1 v B07 počítá sklon `observed_order` místo zakázaného `np.polyfit`; data `γ = 0.199 ± 0.004` (ne 0,21 ± 0,02 z outline) odpovídají výstupu; vlastní buňka „Kód od asistenta“ před nezávislou kontrolou 💬 (učitel do ní vloží živou odpověď).
- Z ukázky KT2 vypadla v1 úloha 1 (čistý tvar broadcastingu) – broadcasting dál testují úlohy 1 všech sad (chyba + oprava); 10 b drží dvoudílná úloha 5.
- Boxy 🧮/⚠️ v DU4 (stejně jako DU5).
- Regex tabulka ve 💬 2 (B07) neumí jednotky v kulatých závorkách – solution-note říká doplnit ručně.

## Pro jiné rozsahy
- Žádné nutné změny mimo rozsah. Info pro B09: B08 §3 odkazuje na explicitní difuzi v DU5 (§6) – kdyby se DU5 měnilo, držet odkaz.
- `_rework/v2/outlines/block_07.md`/`block_08.md`: zaznamenat přesuny (mozaika, směrové pole, log osa → 07x; Runge a tabulka řádů interpolace → 08x/úloha 2) a nové zadání úloh 4 a 10 v B08.

## Rozhodnutí pro vyučujícího
1. **Kredity:** 6 kol Ask/blok je při pesimistické ceně (≈ 3 kr/kolo, Haiku‑třída v Auto) ≈ 18 kreditů, tj. nad 15. Po lednové kalibraci případně snížit na 5 kol (úlohy 2/3 bez AI).
2. **B08 ≈ 94 min** je na horní hranici; při skluzu zkrátit Závěr (DU4 walkthrough) z 15 na 10 min, nebo vynechat §5 Kořeny (je i v 08x §6).
3. **KT2 varianta B** nemá úlohu na `isclose`/`atol` (A ji má, C jen přes `rtol`); typově jde o „floaty v NumPy“ – ponecháno, případně vyměnit B §6.
4. Zálohy všech čtyř 💬 ukázek jsou typické, ne zachycené odpovědi (solution-note to říká) – nahradit v testovacím kole (`testing_plan.md`).
