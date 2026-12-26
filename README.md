# Vědecké výpočty v Pythonu (LS 2026/27)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://github.com/new?template_name=vvp-DU-template&template_owner=Beremi)
[![ci](https://github.com/Beremi/vvp/actions/workflows/ci.yml/badge.svg)](https://github.com/Beremi/vvp/actions/workflows/ci.yml)

Materiály pro první ročník aplikované matematiky na VŠB-TUO: **12 výukových bloků a týden obhajob**.
Termíny a organizační informace najdeš v [LMS](https://lms.vsb.cz).
**Dokážeš převzít výpočet, i když celý kód napsal agent?** V první hodině dostaneš program, který zamění rychlost za dráhu a přesto projde svou kontrolou. Na konci semestru obhájíš vlastní numerickou studii. V projektu může agent napsat všechny řádky.

## Co zvládneš samostatně

- Přeložíš otázku zadavatele do vstupů, jednotek, výstupu, požadované přesnosti a mezí platnosti.
- Projdeš krátkou funkci na konkrétním vstupu. Vysvětlíš podmínku, cyklus, tvar pole, typ a případnou změnu původních dat.
- Předem odvodíš očekávání a najdeš druhý případ, který odhalí věrohodnou chybu. Poznáš, kdy shoda s knihovnou nestačí.
- Přečteš změnu v Gitu, upravíš několik řádků, zopakuješ běh v novém procesu Pythonu a obhájíš závěr i jeho omezení. Dokumentaci smíš použít.

## Rychlý start

1. Podle [průvodce prostředím](docs/nastaveni_AI.md) vytvoř ze [šablony](https://github.com/Beremi/vvp-DU-template) soukromý repozitář `vvp-DU` a přidej vyučujícího `Beremi`.
2. Spusť Codespace nebo ve VS Code otevři repozitář přes *Reopen in Container*. Příprava stáhne materiály do `kurz/`. V originálu nic neupravuj.
3. Pro výklad otevři [první notebook](Week_01/01_git_ai_python.ipynb) s jádrem **Python (vvp)**. Všechny ukázky jsou připravené. Do notebooků nic nedoplňuješ.
4. Pro práci otevři v kontejneru terminál. Z kořene `vvp-DU` připrav kopii, ověř prostředí a přečti si [zadání prvního týdne](Week_01/README.md).

```bash
test -e cviceni/Week_01 || cp -r kurz/Week_01 cviceni/
cd cviceni/Week_01
python u01.py
python distance.py --help
```

V první dílně odhadneš dráhu, prověříš `python draft.py` a zadáš jednu změnu v [distance.py](Week_01/distance.py). Po uložení spusť `python distance.py 36 5` a `python check.py`. Projdi `git diff` a výsledek přijetí zapiš do `zapis.md`. K dispozici je i návrh pro práci bez připojení.

| Co právě děláš | Kde pracuješ | Jak ověříš výsledek |
|---|---|---|
| Výklad a ukázky | `.ipynb` v Jupyteru | Porovnej průběh s odhadem |
| Cvičení | `cviceni/Week_XX/README.md` a uvedený skript | Např. `python u02.py`, pro 🤖 vždy `python check.py` |
| Domácí úkol | `DUn/duN.py` a `zapis.md` | Např. z `DU1/` spusť `python du1.py` a `python check.py` |
| Projekt | `projekt/main.py`, `check.py` a `zapis.md` | Z `projekt/` spusť `python check.py` a `python main.py` |

Příkazy spouštěj ze složky s daným skriptem. [Průvodce terminálem](docs/terminal.md) vysvětluje argumenty, chyby i kontrolu změn. Každý běh začíná v novém procesu. U úlohy s agentem si předem ulož výchozí stav a vlastní očekávání. Potom ověř i vstup, který jsi agentovi neukázal/a.

Python 3.12 v obrazu `dolfinx/lab:v0.10.0` s gmsh a FEniCSx používáme celý semestr. Verze knihoven určuje [requirements.txt](requirements.txt).

## Jak blok probíhá

Na 180 minut připadá úvod (5), první část (50), přestávka (10), druhá část (45), úlohy (60) a závěr (10). V prvním bloku je rozpis přímo v notebooku. 💬 označuje ukázku vyučujícího. U 🔮 nejdřív odhadni výsledek bez AI. Doplňky jsou nepovinné.

V každém bloku zkusíš jednu změnu s agentem nebo recenzi připraveného návrhu. Nejdřív si vyber vlastní kontrolní vstup. Ve dvojici se vystřídejte v zadávání a ověřování. Nakonec bez chatu ukažte jeden důvod, proč výpočet přijímáte nebo vracíte.

## Pravidla AI

| Značka | Co je dovoleno |
|---|---|
| 🚫 bez AI | Odhad, samostatná kontrola nebo obhajoba se zavřeným chatem a vypnutým doplňováním. |
| 🧑‍🏫 tutor | Vysvětlení pojmu, chyby nebo zadaného kódu. Řešení píšeš sám/sama. |
| 🤝 s ověřením | Po zadání smíš převzít návrh kódu. Ty ho vložíš, ověříš a popíšeš použití. |
| 🤖 agentní práce | Povolíš jednu změnu po schválení plánu. Spustíš kontroly, přečteš diff, rozhodneš o přijetí a uložíš změnu i záznam v `zapis.md`. |

Rozhoduje značka konkrétní úlohy. Bez značky platí 🧑‍🏫. Ve výkladu může AI vysvětlovat. Doplňování zapínej jen během 🤝 a 🤖. Nikdo nesmí měnit zadané kontroly ani tolerance. Na školním serveru začínáš s Haiku, pokud ho vyučující pro cvičení otevřel. [Jak začít s agentem](docs/nastaveni_AI.md) · [Pravidla](docs/pravidla_AI.md) · [Odevzdání](docs/odevzdavani.md)

## Hodnocení

| Složka | Body | Termíny | Režim |
|---|---|---|---|
| DU1–DU5 | 5 × 10 = **50**, bonusy jen doplňují ztráty do 50 | neděle týdnů 5, 6, 8, 10, 12 | DU1–3 🧑‍🏫, DU4–5 🤝 |
| Projekt s obhajobou | **50** | zadání B10, M1 neděle T11, M2 neděle T12, obhajoba T13 nebo zkouškové | 🤖, obhajoba 🚫 |

**K absolvování potřebuješ aspoň 51 bodů a obhájený projekt.** Každý obhajuje i aspoň jeden DU (5 min, bez AI).
Každý DU má vlastní složku. Za správnost získáš 5 bodů, za ověření a komentáře 4 a za přehlednost a Použití AI 1 bod. Bonus může přidat 2 body do společného stropu.

[Projekt](projekt/zadani.md) zabere přibližně 10 hodin. Zadání a model mají 10 bodů, ověření 15, odpověď zadavateli a vizualizace 10, přehlednost a reprodukovatelnost 5 a obhajoba 10. Před odevzdáním znovu spusť výpočet a kontroly, zkontroluj změny v Gitu, commitni je a odešli.

## Bloky

| Týden | Výklad | Úlohy a otázka pro převzetí | Termíny |
|---|---|---|---|
| 01 | [VS Code, Git, agent a první Python](Week_01/01_git_ai_python.ipynb) | [Úlohy](Week_01/README.md) · [Dráha za pět sekund](Week_01/distance.py) · změna, návrat, push | Připrav si repozitář |
| 02 | [Objekty, čísla, funkce, ladění](Week_02/02_jadro_pythonu.ipynb) | [Úlohy](Week_02/README.md) · Kdy se rekurze zastaví? Ukaž stav v debuggeru. | — |
| 03 | [Iterace, výjimky, kontroly a moduly](Week_03/03_iterace_vyjimky_overovani.ipynb) | [Úlohy](Week_03/README.md) · Odhalí zkouška chybný návrh? Zachytíš varování? | [DU1](Week_03/DU1/README.md) zadán |
| 04 | [Funkce, uzávěry, třídy a SymPy](Week_04/04_funkce_a_tridy.ipynb) | [Úlohy](Week_04/README.md) · Rotace zachovává délku. Sedí i směr? | [DU2](Week_04/DU2/README.md) zadán |
| 05 | [NumPy I · paměť, indexování, pohledy a kopie](Week_05/05_numpy_pole.ipynb) | [Úlohy](Week_05/README.md) · Změnila normalizace původní měření? | Odevzdej DU1 |
| 06 | [NumPy II · broadcasting, redukce a lineární algebra](Week_06/06_numpy_broadcasting_linalg.ipynb) | [Úlohy](Week_06/README.md) · Rozliš osy na obdélníkové tabulce. Prověř reziduum. | [DU3](Week_06/DU3/README.md) zadán, odevzdej DU2 |
| 07 | [Matplotlib a vizuální argument](Week_07/07_grafy.ipynb) | [Úlohy](Week_07/README.md) · Ověř polohu nul nezávisle na hustotě čáry. | — |
| 08 | [SciPy I · integrace, ODR, interpolace a fit](Week_08/08_scipy_integrace_ode_fit.ipynb) | [Úlohy](Week_08/README.md) · Odliš událost od vzorku, otestuj jinou délku kyvadla. | [DU4](Week_08/DU4/README.md) zadán, odevzdej DU3 |
| 09 | [SciPy II · řídké matice a FFT](Week_09/09_ridke_matice_fft.ipynb) | [Úlohy](Week_09/README.md) · Rozliš řetězec od prstence a ověř jednotky frekvence. | [DU5](Week_09/DU5/README.md) zadán |
| 10 | [Spolehlivý kód, Git a převzetí projektu](Week_10/10_testy_balicky_agent.ipynb) | [Úlohy](Week_10/README.md) · [Průběžný integrál](Week_10/integral.py) · zkontroluj cizí změny. | [Projekt](projekt/zadani.md) zadán, odevzdej DU4 |
| 11 | [Měření výkonu, Numba a JAX](Week_11/11_vykon_numba_jax.ipynb) | [Úlohy](Week_11/README.md) · Rozhodni o optimalizaci podle času, paměti i chyby. | Projekt M1 |
| 12 | [Metoda konečných prvků · gmsh a FEniCSx](Week_12/12_mkp_gmsh_fenicsx.ipynb) | [Úlohy](Week_12/README.md) · Prověř geometrii, oteplení a meze závěru ze sítě. | Odevzdej DU5 a M2 |
| 13 | [Obhajoby a konzultace](Week_13/README.md) | Vysvětli předpověď, proveď změnu a posuď výsledek bez AI. | Také ve zkouškovém |

<details><summary>Nepovinné doplňky podle témat</summary>

- [02x · Doplněk: přesná aritmetika, komplexní čísla, pdb](Week_02/02x_doplnek_cisla.ipynb)
- [03x · Doplněk: řetězce, soubory, formátování](Week_03/03x_doplnek_soubory.ipynb)
- [04x · Doplněk: další třídy a SymPy](Week_04/04x_doplnek_tridy_sympy.ipynb)
- [05x · Doplněk: strukturované dtype, řetězce, datum a čas, hledání hodnot](Week_05/05x_doplnek_dtype.ipynb)
- [06x · Doplněk: einsum, dávkové operace, komplexní pole, `scipy.linalg`](Week_06/06x_doplnek_linalg.ipynb)
- [07x · Doplněk: další grafy, 3-D a animace](Week_07/07x_doplnek_grafy.ipynb)
- [08x · Doplněk: optimalizace, interpolace podrobně, speciální funkce](Week_08/08x_doplnek_optimalizace.ipynb)
- [09x · Doplněk: pandas, soubory s poli a signál](Week_09/09x_doplnek_pandas_a_soubory.ipynb)
- [10x · Doplněk: anotace, docstringy a výjimky](Week_10/10x_doplnek_typy_kvalita.ipynb)
- [11x · Doplněk: Cython a hranice s nativním kódem](Week_11/11x_doplnek_cython_nativni.ipynb)
- [11y · Doplněk: MPI s mpi4py](Week_11/11y_doplnek_mpi.ipynb)
- [11z · Doplněk: paralelismus na jednom stroji](Week_11/11z_doplnek_paralelismus.ipynb)
- [12x · Doplněk: stejná úloha ve Firedrake](Week_12/12x_doplnek_firedrake.ipynb)

</details>

## Dokumentace a projekt

- [Pravidla AI](docs/pravidla_AI.md), [nastavení](docs/nastaveni_AI.md), [tutor](docs/tutor_prompt.md), [tahák](docs/ai_tahak.md).
- [Ověření výsledku](docs/overovaci_checklist.md), [čtení diffu](docs/review_checklist.md), [grafy](docs/checklist_grafu.md).
- [Odevzdávání DU](docs/odevzdavani.md), [Použití AI – šablona](docs/AI_LOG_sablona.md).
- Projekt: [zadání](projekt/zadani.md), [rubrika](projekt/rubrika.md), [20 témat](projekt/temata_navrh_1rocnik.md),
  [vlastní téma](projekt/temata.md), [skript](projekt/main.py), [kontroly](projekt/check.py), [zápis](projekt/zapis.md).
- Pravidla pro asistenty: [AGENTS.md](AGENTS.md). Pomůcky: `from vvp.verify import observed_order`.

## Pro vyučující a autory materiálů

[Metodika a závěry rady Astra a Fable](docs/metodika.md) shrnují rozsah samostatného programování, režii prvních cvičení a otázky k obhajobě. [Pokyny k agentovi](.devcontainer/README.md) popisují přípravu pracoviště.

Příprava ve společném kontejneru: `bash .devcontainer/setup.sh`. [Podklady k obrazu](.devcontainer/README.md).
CI používá tentýž obraz pro všechny bloky 01–12, lint a testy pomocných nástrojů.
Studentská šablona vlastní CI nemá; DU a projekt se ověřují příkazy z jejich složek.

```bash
python -m pytest tests -q
python -m ruff check .
python tools/run_notebooks.py Week_03 --check-clean
```

Hlavní notebooky, úlohy a DU vznikají z masterů v `_solutions/` pomocí `tools/strip_solutions.py`;
doplňkové kontroly vyučujícího v souborech `reseni_*.py` se do veřejné kopie nepřenášejí.
Doplňky master nemají. Postup: [tools/README.md](tools/README.md), [studentská šablona](student_template/README.md).

## Poděkování a inspirace

- [Lectures on scientific computing with Python](https://github.com/jrjohansson/scientific-python-lectures)
- [numerical_python_course](https://gitlab.com/coobas/numerical_python_course)
