# Vědecké výpočty v Pythonu (LS 2026/27)

<!-- Odznak Codespaces vede na šablonu studentského repozitáře Beremi/vvp-DU-template
     (vyučující ji vytvoří ze složky student_template/ a označí jako Template repository).
     Studenti si z ní založí soukromý repozitář vvp-DU a Codespace otevírají v něm. -->
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://github.com/new?template_name=vvp-DU-template&template_owner=Beremi)
[![ci](https://github.com/Beremi/vvp/actions/workflows/ci.yml/badge.svg)](https://github.com/Beremi/vvp/actions/workflows/ci.yml)

Materiály k předmětu **Vědecké výpočty v Pythonu** (VŠB-TUO, bakalářské studium aplikované
matematiky): přednáškové notebooky, cvičení, domácí úkoly a závěrečný projekt.
Harmonogram, termíny a organizační informace jsou v [LMS](https://lms.vsb.cz).

Kurz tě naučí **ručit za vědecký kód v Pythonu**, ať ho napsal kdokoli: zadat úlohu, číst kód,
ověřit výsledek nezávisle na kódu i na AI, změřit a zrychlit výpočet a udělat ho reprodukovatelným. AI asistenty používáš
postupně: od tutora (týdny 1–6) přes práci s ověřením (7–9) až po agentní práci (10–13 a projekt).

## Jak kurz funguje

- **Jeden Codespace na tvém soukromém repozitáři `vvp-DU`** (ze šablony). Materiály kurzu se do něj
  automaticky naklonují do složky `kurz/` a při každém startu se aktualizují.
- **Cvičení** jsou notebooky s kontrolními buňkami (✅ / nápověda), které ti hned řeknou, jestli úloha sedí.
  Nehodnotí se, ale vyučující se namátkově ptá.
- **Domácí úkoly (DU)** jsou složky s modulem `duN.py`, notebookem a testy. Testy běží po každém push
  na GitHubu; po termínu se přidají skryté testy.
- **Každý týden:** přednáškové notebooky si po přednášce spusť (Restart & Run All) a odpověz na *Ověř se*; na cvičení udělej ⭐ úlohy (v kopii složky týdne v `cviceni/`) a pushni; doma ➕ úlohy a rozpracovaný DU. Oddíly označené *samostudium* si přečti doma.

## Rychlý start

1. Založ si GitHub účet se **zapnutým 2FA** a požádej o **GitHub Education** (Copilot Student zdarma).
   Návod: [docs/nastaveni_AI.md](docs/nastaveni_AI.md).
2. Ze šablony `Beremi/vvp-DU-template` vytvoř **soukromý** repozitář `vvp-DU`
   (*Use this template → Create a new repository*) a přidej vyučujícího `Beremi` jako collaborator.
3. Ve svém `vvp-DU` otevři *Code → Codespaces → Create codespace* a počkej, až doběhne příprava.
4. Otevři `kurz/Week_01/01a_uvod_nastroje_a_AI.ipynb` a vyber jádro **Python (vvp .venv)**.
5. Přečti si [pravidla AI](docs/pravidla_AI.md) a [odevzdávání DU](docs/odevzdavani.md).

Bez Codespaces: VS Code + Docker + rozšíření *Dev Containers* → *Reopen in Container* (stejné prostředí).

## Pravidla AI

Každý notebook a každá úloha má odznak režimu AI. Úloha bez odznaku má režim svého týdne (viz tabulka týdnů).

| Režim | Co smíš |
|---|---|
| 🚫 **bez AI** | Nic. Kontrolní testy, obhajoby, úlohy „Odhadni, pak spusť“. |
| 🧑‍🏫 **AI jako tutor** | Vysvětlení pojmů, chyb a zadaného kódu, nápovědy. **Žádné generování řešení**, doplňování kódu vypnuté. |
| 🤝 **AI s ověřením** | AI píše kód; ty ho zadáš, nezávisle ověříš, zapíšeš do AI logu a umíš vysvětlit každý řádek. |
| 🤖 **agentní práce** | Agent edituje a spouští; plán napřed, malé kroky, commit před každým krokem, testy needituje. |

Kontrolní testy a obhajoby jsou bez AI. Použití AI přiznáváš (AI log); přiznané použití v povoleném
režimu je v pořádku, nepřiznané je porušení akademické integrity. Vše jde splnit s bezplatnými nástroji.
Celý text: **[docs/pravidla_AI.md](docs/pravidla_AI.md)**.

## Hodnocení

| Složka | Body | Kdy | Režim AI | Poznámka |
|---|---|---|---|---|
| Kontrolní test 1 (objektový model Pythonu, floaty) | 10 | začátek cvičení T5, 20 min, papír | 🚫 | nutné ≥ 5 b (jedna oprava v T6) |
| Kontrolní test 2 (paměťový model NumPy, broadcasting, podmíněnost) | 10 | začátek cvičení T7, 20 min, papír | 🚫 | nutné ≥ 5 b (jedna oprava v T8) |
| DU1–DU5 | 5 × 8 = 40 | viz tabulka týdnů | DU1–3 🧑‍🏫, DU4–5 🤝 | každý DU +2 bonus (jen doplňuje ztráty, strop 40); termín neděle 23:59 |
| Projekt + ústní obhajoba | 40 | zadání T10, odevzdání ve zkouškovém | 🤖 (obhajoba 🚫) | [projekt/rubrika.md](projekt/rubrika.md) |
| Cvičení | 0 | každý týden | podle týdne | kontrolní buňky, namátkové ústní kontroly |

**Podmínky absolvování:** aspoň 51 bodů, splněné minimum obou kontrolních testů a obhájený projekt.

## Týdny

| T | Téma | Přednášky | Cvičení | DU | AI |
|---|---|---|---|---|---|
| 01 | **Start: nástroje, Git, AI a první Python** | `01a_uvod_nastroje_a_AI`, `01b_git`, `01c_python_prvni_kroky` | `01_cviceni` | – (nastavení) | 🧑‍🏫 |
| 02 | **Jádro Pythonu: objekty, čísla, funkce, ladění** | `02a_objekty_a_kontejnery`, `02b_cisla_a_plovouci_carka`, `02c_funkce_a_rizeni_toku`, `02d_ladeni_a_chyby` | `02_cviceni` | – | 🚫/🧑‍🏫 |
| 03 | **Iterace, výjimky, ověřování, moduly** | `03a_iterace_a_comprehension`, `03b_vyjimky_a_overovani`, `03c_retezce_soubory_moduly` | `03_cviceni` | **DU1 zadání** (odevzdání T5) | 🧑‍🏫 |
| 04 | **Prostory jmen, closures a OOP pro vědce** | `04a_prostory_jmen_a_closures`, `04b_tridy` | `04_cviceni` | **DU2 zadání** (odevzdání T6) | 🧑‍🏫 |
| 05 | **NumPy I: pole v paměti, dtype, indexování, view/copy** | `05a_ndarray_a_dtype`, `05b_vytvareni_poli`, `05c_indexovani_a_masky`, `05d_view_a_copy` | `05_cviceni` (+ **Kontrolní test 1**) | DU1 odevzdání | 🚫/🧑‍🏫 |
| 06 | **NumPy II: broadcasting, ufunc, lineární algebra** | `06a_broadcasting`, `06b_ufunc_a_redukce`, `06c_linearni_algebra` | `06_cviceni` | **DU3 zadání** (odevzdání T8); DU2 odevzdání | 🚫/🧑‍🏫 |
| 07 | **Matplotlib: vědecká grafika a první práce s AI** | `07a_anatomie_grafu`, `07b_rozlozeni_a_typy_grafu`, `07c_grafy_s_AI` | `07_cviceni` (+ **Kontrolní test 2**) | – | 🤝 |
| 08 | **SciPy I: integrace, ODR, interpolace/fitování, optimalizace** | `08a_scipy_mapa_a_overovani`, `08b_ode_solve_ivp`, `08c_interpolace_a_fitovani`, `08d_optimalizace` | `08_cviceni` | **DU4 zadání** (odevzdání T10); DU3 odevzdání | 🤝 |
| 09 | **SciPy II: řídké matice, FFT** | `09a_ridke_matice`, `09b_fft` | `09_cviceni` | **DU5 zadání** (odevzdání T11) | 🤝 |
| 10 | **Inženýrství kódu: testy, typy, prostředí, práce s agentem** | `10a_testovani_pytest`, `10b_typy_a_kvalita`, `10c_prostredi_a_balicky`, `10d_prace_s_agentem` | `10_cviceni` | **Projekt zadání** (odevzdání ve zkouškovém); DU4 odevzdání | 🤝→🤖 |
| 11 | **SymPy a pandas: symbolika jako orákulum, data** | `11a_sympy_zaklady`, `11b_sympy_analyza_a_rovnice`, `11c_sympy_do_numpy`, `11d_pandas_a_data` | `11_cviceni` | DU5 odevzdání | 🤝 |
| 12 | **Výkon: měření, model nákladů, Numba, Cython** | `12a_benchmarking_a_profilovani`, `12b_model_nakladu`, `12c_numba`, `12d_cython_strucne`, `12e_pripadova_studie_vzdalenosti`, `12f_pripadova_studie_graf` | `12_cviceni` | práce na projektu | 🤝 |
| 13 | **Paralelismus, MPI a nativní kód; uzavření** | `13a_paralelismus_koncepty`, `13b_numba_parallel`, `13c_mpi`, `13d_nativni_kod` (+ volitelné `13x_*`) | `13_cviceni` (konzultace projektu) | projekt | 🤖 |
| zk. | Odevzdání projektu + ústní obhajoba | | | | 🚫 u obhajoby |

Každý týden je ve složce `Week_XX/` (přednášky `XXa_…`, cvičení `XX_cviceni.ipynb`, data v `data/`,
DU ve `DUn/`). Soubory, které notebooky vytvářejí, jdou do `Week_XX/tmp/` (ignoruje je git).

## Dokumentace (`docs/`)

| Soubor | Obsah |
|---|---|
| [pravidla_AI.md](docs/pravidla_AI.md) | pravidla používání AI v předmětu |
| [nastaveni_AI.md](docs/nastaveni_AI.md) | GitHub Education, 2FA, Copilot, chatovací tutor, soukromí, Codespaces |
| [tutor_prompt.md](docs/tutor_prompt.md) | prompt pro režim 🧑‍🏫 |
| [ai_tahak.md](docs/ai_tahak.md) | jak zadávat úlohy AI, pracovní smyčka, review, katalog selhání |
| [overovaci_checklist.md](docs/overovaci_checklist.md) | jak ověřit numerický výsledek |
| [review_checklist.md](docs/review_checklist.md) | jak číst kód, který jsi nenapsal/a |
| [checklist_grafu.md](docs/checklist_grafu.md) | náležitosti vědeckého grafu |
| [AI_LOG_sablona.md](docs/AI_LOG_sablona.md) | šablona AI logu |
| [odevzdavani.md](docs/odevzdavani.md) | odevzdávání a hodnocení DU |

Projekt: [projekt/zadani.md](projekt/zadani.md), [projekt/temata.md](projekt/temata.md), [projekt/rubrika.md](projekt/rubrika.md).

## Nástroje

| Nástroj | K čemu | Příklad |
|---|---|---|
| **uv** | Python 3.14 a knihovny přesně podle `uv.lock` | `uv sync`, `uv run python skript.py` |
| **pytest** | testy (DU, projekt, balík `vvp`) | `uv run pytest DU1 -q` |
| **ruff** | kontrola a formátování kódu | `uv run ruff check .`, `uv run ruff format soubor.py` |
| **GitHub Copilot** | doplňování, chat, agent, Copilot CLI | podle režimu AI, viz [nastavení](docs/nastaveni_AI.md) |
| **`vvp`** (tento repozitář, `src/vvp`) | pomůcky kurzu | `from vvp.verify import observed_order` |

Verze: Python 3.14, NumPy 2.5, SciPy 1.18, Matplotlib 3.11, pandas 3.1, SymPy 1.14, Numba 0.68, Cython 3.3
(přesně v `uv.lock`). Pravidla pro AI asistenty v repozitáři: [AGENTS.md](AGENTS.md).

### Pro vyučující a autory materiálů

- Prostředí kurzu: `uv sync --frozen` (v Codespace automaticky přes `.devcontainer/setup.sh`).
- Kontroly: `uv run ruff check .`, `uv run pytest tests -q`,
  `uv run python tools/run_notebooks.py Week_03 --check-clean`. Totéž dělá CI (`.github/workflows/ci.yml`).
- Řešení cvičení a DU vznikají z master verzí v `_solutions/` (soukromý repozitář `vvp-solutions`)
  nástrojem `tools/strip_solutions.py`, viz [tools/README.md](tools/README.md).
- Šablona studentského repozitáře je ve složce [`student_template/`](student_template/README.md).

## Poděkování a inspirace

Část materiálů vychází z projektů:
- [Lectures on scientific computing with Python](http://github.com/jrjohansson/scientific-python-lectures)
- [numerical_python_course](https://gitlab.com/coobas/numerical_python_course)
