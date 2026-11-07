# Review v2 – bloky 09 a 11 (+ DU5, 09x, 11x, 11y, workload/c/tests_11/test_moments)

Rozsah: `Week_09/`, `Week_11/`, `_solutions/Week_09/` (vč. DU5), `_solutions/Week_11/`. Všechny notebooky jsem spustil na 2 fyzických jádrech (`taskset -c 0,1`, `OPENBLAS_NUM_THREADS=2`) a masters B11 + úlohy B09 navíc na **2 vCPU jednoho fyzického jádra** (`taskset -c 0,32`, sourozenci SMT – model 2jádrového Codespace). Čísla v próze porovnána s výstupy v tomto prostředí.

## Opraveno

### Časový plán (zadání a)
- **B09 část B** (§3 + §4): vypuštěna kódová ukázka `fftpack.rfft` (box ⚠️ Verze zůstal, zkrácený, s odkazem na úlohu 5a, která past procvičuje; test dtype/délky ukazuje už buňka s `rfft`); ✏️ aliasing 4 → 3 min. Odhad 46,4 → 44,7 min (plán 45).
- **B11 část B** (§3 + §4): vypuštěn graf škálování „čas na dvojici“ (broadcasting/cdist/njit do n = 2048; tabulka a závěr zůstaly, čísla pro n = 300); ✏️ `@njit` 8 → 7 min a oddělen do vlastní buňky; výpis `sys._is_gil_enabled()` sloučen do buňky o jádrech (GIL text teď před „Co dalšího omezuje“); příklad s procesy zhuštěn; box 🧮 „závod vs. pořadí sčítání“ převeden na dvě věty prózy (obsah zachován, 🧮 jsou v §2 dva). Odhad 43,3 → 38,7 min (plán 40).

### Poctivost výkonových tvrzení pro 2 vCPU (zadání b)
- Zjištění: na 2 vCPU jednoho jádra je `dist_parallel` S(2) = 1,00, BLAS `A @ A` 1 vs. 2 vlákna 90 vs. 88 ms, procesy pomalejší než sériově (0,64 vs. 0,56 s); na 2 fyzických jádrech 2,0× / 2× / 0,43 s. Text předtím tvrdil „zrychlení se blíží 2“ bez výhrady.
- B11 §4: „Co dalšího omezuje“ vysvětluje vCPU/hyperthreading; buňka nově vypisuje **počet fyzických jader** (`physical_cores()` přes `/sys/.../thread_siblings_list`, ověřeno: 2 resp. 1); text za `dist_parallel` uvádí obě situace; zachycený příklad s procesy přeměřen (staré 0,53/0,53/0,30 s neodpovídalo prostředí) a doplněn o případ 2 vCPU; Shrnutí (Amdahl) doplněno. ⚠️ Pozor v úvodu i solution-note: „2 fyzická jádra“.
- Úloha 3 (Amdahl): kontrola `0.5 < f` by na Codespace se SMT **selhala** (f ≈ 0) → kontrola teď ověřuje výpočet z naměřených t1, t2 a vzorec, výsledek interpretuje (fyzická jádra / sdílené jádro / vytížený stroj); zadání, otázka i solution-note doplněny.
- Úloha 8 (MC procesy): „na 2 jádrech čekej 1,5–1,9×“ neplatilo (naměřeno 1,31–1,80× na fyzických jádrech, 1,39× na SMT) → „asi 1,3–1,8×, zčásti omezené pamětí; na 2 vCPU jednoho jádra obvykle méně“.
- Úloha 4: solution-note s efektivitou pro oba případy (0,95 / 0,6). Shrnutí B11: „volání NumPy stovky ns“ → „0,1–1 µs“ (naměřeno 86 ns – 1 µs).
- Všechny časové kontroly ověřeny na obou konfiguracích (masters prošly i na SMT): ✏️ exponenty (široké meze), predikce (rozdíl < 1,5× = šum), logistic ≥ 5× (naměřeno 170–200×), úloha 1 B09 `splu` 16×, test_moments ≥ 10× (76–79×), primes ≥ 3× (21×), kargo-kult ≥ 0,5×.

### Agentní úloha B11/1 (zadání c)
- **Kritická chyba:** agent měl psát do `tmp/moments.py`, ale `tmp/` je v `.gitignore` šablony studenta → nešlo udělat `git diff` ani commit, protokol byl nesplnitelný. Teď `moments.py` ve složce týdne; master dál zapisuje referenci do `tmp/` (žádný artefakt v repozitáři kurzu). `test_moments.py` (docstring, pořadí hledání: složka týdne před `tmp/`, robustně i při `pytest --import-mode=prepend`) upraven; totéž pořadí v `tests_11/conftest.py`.
- Zadání přepsáno do kroků jako B10/1: měření bez AI → checkpoint commit → relace (*Agent*, *Local*, *Auto*, *Manual*, kontext jen `#file:workload.py`, `#file:test_moments.py` + profil, notebook ne) → Prompt 1 = plán (šablona Kontext · Úkol · Omezení · Ověření, každý krok s řádkem profilu) → „proveď jen krok N a zastav se“ → po každém kroku pytest, `bench`, `git diff -- test_moments.py workload.py` prázdný, commit → `AI_LOG.md` (`kurz/docs/AI_LOG_sablona.md`). Rozpočet: ≤ 15 kroků, stop při ≈ 15 kreditech nebo dvojím zacyklení; v hlavičce úloh rozpočet bloku (1 relace + ≤ 2 Ask). Uvedeno, že test kontroluje n = 2000 (notebook n = 3000).
- Úloha 10 (Výzva, agent): zdrojové soubory ve složce týdne (diff, commit), sestavení do `tmp/`; kontrolní buňka najde skript v obou místech.
- Solution-note: oprava tvrzení „TypingError“ (Numba hlásí `UnsupportedError` – generátor), nový typický nález „všechny kroky najednou“. Výstup `670` z `write_text` v masteru potlačen.

### 💬 ukázky
- B09 i B11: solution-note „záloha není skutečný záznam → nahradit po testovacím kole (leden 2027)“. B11 záloha: „skončil by `TypingError`“ → „vůbec by se nepřeložil (`UnsupportedError`)“ (ověřeno). B09 záloha ověřena (vrací `bsr_matrix`, kontrola selže na typu).

### DU5 (zadání d)
- „5 minut na cvičení“ → „5 minut v bloku“ (`docs/odevzdavani.md`); solution-note „úloha 6“ → „úkol 6“. Hlavička, termín (neděle 12. týdne), odkazy (→ 05_ukoly úloha 11, → 09 §1/§2/§3/§3.1) zkontrolovány. Testy: master 31 passed (viditelné + skryté), veřejné 16 collected.

### Doplňky (zadání e)
- 11y: spouštění MPI hlídá i přítomnost `mpi4py` (`importlib.util.find_spec`), nejen `mpirun`. 11x: všechny buňky s překladem hlídá `HAVE_CC`, výstupy jen do `tmp/` (ověřeno `git status --ignored`: nic mimo `tmp/`).

### Drobnosti
- B09 úloha 5: „chyba modelů trénovaných na starším kódu“ → „zastaralé API, špatná výchozí volba“ ((b) není zastaralé API). B09 kontrola ✏️ 4: „kolem 7e-3“ → „6.5e-3“ (naměřeno 6,51e-3). B11 výpis „1 vlákna“ → „vláken 1“.

## Časový plán (odhad heuristikou curriculum §2 po opravách)

| Blok | Úsek | Plán | Po opravě |
|---|---|---|---|
| B09 | část A (Cíle + §1 + §2) | 50 | 1,3 + 25,3 + 17,1 = 43,7 |
| B09 | část B (§3 + §4 + Shrnutí) | 45 | 16,5 + 27,5 + 0,7 = 44,7 |
| B11 | část A (Cíle + §1 + §2) | 50 | 3,4 + 17,7 + 26,7 = 47,8 |
| B11 | část B (§3 + §4 + Shrnutí) | 40 | 17,8 + 20,2 + 0,7 = 38,7 |

Jádro úloh: B09 7 + 12 + 10 + 12 + 8 = 49 min; B11 25 + 6 + 7 + 12 = 50 min. Doba běhu (2 jádra): B09 hlavní 7 s, B11 hlavní 21 s, 11x 32 s, 11y 18 s.

## Ověření
`run_notebooks.py Week_09 _solutions/Week_09 --check-clean` a totéž pro Week_11: 13/13 OK (taskset 0,1); masters B11 a úlohy B09 OK i na taskset 0,32. `strip_solutions.py --check` OK (13 a 11 souborů). DU5 31 passed, veřejné collect OK; `test_moments.py` + `tests_11` v masteru 25 passed, veřejně skip (modul chybí – očekávané). `ruff check` čistý. Emoji audit: jen §4.1 sada na povolených místech. Zakázaná API jen v pastech/boxech. `tmp/` adresáře po bězích smazány.

## Ponecháno záměrně
- B09 část B má rezervu jen 0,3 min; při časové tísni lze 💬 ukázku zkrátit použitím zálohy.
- B11 §2 (26,7 min) je delší než svůj slot 25 min, část A celkem se vejde.
- Úloha 9 B11: buňka `%%cython` nehlídá překladač (Codespace i CI runner gcc mají); hlídání by znamenalo přepis na `cython_build` z 11x.
- Graf škálování vzdáleností vypuštěn (outline ho uvádí); poměr broadcasting/cdist s n neroste (18× → 9× pro n = 300 → 2048), takže „bod zvratu“ by stejně nebyl vidět.
- Úloha 1 v notebooku n = 3000, test n = 2000 (rychlost testu); rozdíl je teď v zadání výslovně.

## Pro jiné rozsahy
- Celý kurz: Codespace „2-core“ = 2 vCPU, velmi pravděpodobně 2 vlákna jednoho fyzického jádra (ověřit `lscpu` v lednu). Paralelní zrychlení tam bude ≈ 1×; týká se výkonové části projektu (`projekt/rubrika.md`, `projekt/zadani.md`), případně README/docs, kde se píše o „2 jádrech“.
- `testing_plan.md`: přidat bod „v Codespace spusť B11 §4 a zapiš počet fyzických jader a S(2)“.

## Rozhodnutí pro vyučujícího
- T2 (DU5 termín W12 vs. W11) beze změny – W12.
- Kalibrace ceny agentní relace (B10/B11 „≈ 10–15 kreditů“; `06_copilot_free.md` uvádí pesimisticky až ≈ 30 pro modely třídy Haiku). Úloha 1 je teď zúžená (malý kontext, plán + 2 kroky), ale strop 15 kreditů může v praxi znamenat dokončení ručně.
- Jestli Codespace se SMT potvrdí: zvážit, zda B11 §4 ukazovat paralelní měření na počítači vyučujícího (fyzická jádra) a v Codespace jen vysvětlit S(2) ≈ 1.
