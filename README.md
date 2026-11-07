# Vědecké výpočty v Pythonu (LS 2026/27)

<!-- Odznak Codespaces vede na šablonu studentského repozitáře Beremi/vvp-DU-template
     (vyučující ji vytvoří ze složky student_template/ a označí jako Template repository).
     Studenti si z ní založí soukromý repozitář vvp-DU a Codespace otevírají v něm. -->
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://github.com/new?template_name=vvp-DU-template&template_owner=Beremi)
[![ci](https://github.com/Beremi/vvp/actions/workflows/ci.yml/badge.svg)](https://github.com/Beremi/vvp/actions/workflows/ci.yml)

Materiály k předmětu **Vědecké výpočty v Pythonu** (VŠB-TUO, bakalářské studium aplikované
matematiky): 11 výukových bloků, domácí úkoly a závěrečný projekt. Termíny a organizační informace jsou v [LMS](https://lms.vsb.cz).

Kurz tě naučí **ručit za vědecký kód v Pythonu**, ať ho napsal kdokoli: zadat úlohu, číst kód,
ověřit výsledek nezávisle na kódu i na AI, změřit a zrychlit výpočet a udělat ho reprodukovatelným.
S AI pracuješ postupně: tutor (bloky 01–06), práce s ověřením (07–09), práce s agentem (10–11 a projekt).

## Jak blok probíhá

Každý týden je jeden blok 180 minut (výklad a cvičení dohromady):

1. **Hlavní notebook, část A** (≈ 50 min): výklad, společná cvičení ✏️, občas živá ukázka s Copilotem 💬.
2. **Přestávka** 10 min, pak **hlavní notebook, část B** (≈ 45 min) se shrnutím.
3. **Samostatné úlohy** v `XX_ukoly.ipynb` (≈ 60 min; jádro ≈ 50 min, zbytek doma); vyučující obchází, namátkové ústní kontroly a obhajoby DU.
4. **Závěr** (10 min): kontrola úloh na projektoru, co příště. Bloky 05 a 07 začínají kontrolním testem (15 min).

## Jak kurz funguje

- **Jeden Codespace na tvém soukromém repozitáři `vvp-DU`** (ze šablony). Materiály kurzu se do něj
  automaticky naklonují do složky `kurz/` (jen ke čtení) a při každém startu se aktualizují.
- **Úlohy na cvičení** děláš v kopii složky bloku: `cp -r kurz/Week_XX cviceni/`. Kontrolní buňky ti
  hned řeknou, jestli úloha sedí. Nehodnotí se, ale vyučující se namátkově ptá.
- **Domácí úkoly (DU)** jsou složky s modulem `duN.py`, notebookem a testy. Testy běží po každém push
  na GitHubu; po termínu se přidají skryté testy.

## Rychlý start

1. Založ si účet GitHub se **zapnutým 2FA**, přihlas se do **Copilot Free** a vypni trénink na svých datech.
   Návod: [docs/nastaveni_AI.md](docs/nastaveni_AI.md). O GitHub Education (Copilot Student) můžeš požádat, není nutný.
2. Ze šablony `Beremi/vvp-DU-template` vytvoř **soukromý** repozitář `vvp-DU`
   (*Use this template → Create a new repository*) a přidej vyučujícího `Beremi` jako collaborator.
3. Ve svém `vvp-DU` otevři *Code → Codespaces → Create codespace* a počkej, až doběhne příprava.
4. Zkopíruj si složku bloku (`cp -r kurz/Week_01 cviceni/`), otevři `cviceni/Week_01/01_git_ai_python.ipynb`
   a vyber jádro **Python (vvp .venv)**.
5. Přečti si [pravidla AI](docs/pravidla_AI.md) a [odevzdávání DU](docs/odevzdavani.md).

Bez Codespaces: VS Code + Docker + rozšíření *Dev Containers* → *Reopen in Container* (stejné prostředí).

## Pravidla AI

**Ve výkladu a ve společných cvičeních se AI smíš kdykoli ptát na vysvětlení.** Každá úloha, DU,
kontrolní test a obhajoba má režim AI, vyznačený jedním emoji v nadpisu:

| Režim | Co smíš |
|---|---|
| 🚫 **bez AI** | Nic. Úlohy „Odhadni, pak spusť“, kontrolní testy, obhajoby. |
| 🧑‍🏫 **AI jako tutor** | Vysvětlení pojmů, chyb a zadaného kódu, nápovědy (agent `tutor`). **Žádné generování řešení.** |
| 🤝 **AI s ověřením** | AI píše kód; ty ho zadáš, nezávisle ověříš, zapíšeš „Použití AI“ a umíš vysvětlit každý řádek. |
| 🤖 **agentní práce** | Agent edituje a spouští; plán napřed, malé kroky, commit po každém kroku, testy needituje, `AI_LOG.md`. |

**Každá úloha s AI se vejde do GitHub Copilot Free; Copilot Student dává víc rezervy.** Doplňování kódu
je ve výchozím stavu vypnuté a zapínáš ho jen u úloh 🤝/🤖. Použití AI přiznáváš; přiznané použití
v povoleném režimu je v pořádku, nepřiznané je porušení akademické integrity.
Celý text: **[docs/pravidla_AI.md](docs/pravidla_AI.md)**.

## Hodnocení

| Složka | Body | Kdy | Režim AI | Poznámka |
|---|---|---|---|---|
| Kontrolní test 1 (objektový model Pythonu, floaty, výjimky) | 10 | začátek bloku 05, 15 min, papír | 🚫 | nutné ≥ 5 b (oprava v bloku 06) |
| Kontrolní test 2 (paměťový model NumPy, broadcasting, podmíněnost) | 10 | začátek bloku 07, 15 min, papír | 🚫 | nutné ≥ 5 b (oprava v bloku 08) |
| DU1–DU5 | 5 × 8 = 40 (+2 bonus u každého, strop 40) | DU1 B03→T5, DU2 B04→T6, DU3 B06→T8, DU4 B08→T10, DU5 B09→**T12** | DU1–3 🧑‍🏫, DU4–5 🤝 | viditelné testy v CI, skryté po termínu (deterministické, bez hodnocení pomocí AI); písemné části čte vyučující; každý obhajuje ≥ 1 DU |
| Projekt + obhajoba | 40 | zadání B10; M1 neděle T11 (téma, `AGENTS.md`, specifikace API, kostra + zelená CI); M2 v bloku T12 (první testy s orákuly, první graf konvergence); odevzdání ve zkouškovém; obhajoba T13 nebo ve zkouškovém | 🤖 (obhajoba 🚫) | [projekt/rubrika.md](projekt/rubrika.md): 10 specifikace a testy, 10 správnost, 5 výkon, 5 kvalita, 10 obhajoba |

**Podmínky absolvování:** aspoň 51 bodů, splněné minimum obou kontrolních testů a obhájený projekt.
B = blok, T = týden semestru (blok N je v N. týdnu); DU se odevzdává v neděli 23:59.

## Bloky

Hlavní notebook `Week_XX/XX_<tema>.ipynb` projdeme společně; úlohy `XX_ukoly.ipynb` děláš samostatně;
doplněk `XXx_doplnek_<tema>.ipynb` je nepovinný (neprobírá se, nezkouší se).

| T | Blok | Hlavní notebook | Úlohy | Doplněk | DU / projekt | Režimy úloh | Kredity Copilotu |
|---|---|---|---|---|---|---|---|
| 01 | **Start: Git, AI a první Python** | `01_git_ai_python` | `01_ukoly` | – | nastavení (účty, repozitář) | 🚫, 🧑‍🏫 | ≈ 3 |
| 02 | **Jádro Pythonu: objekty, čísla, funkce, chyby** | `02_jadro_pythonu` | `02_ukoly` | `02x_doplnek_cisla` (Fraction/Decimal/complex, pdb) | – | 🚫, 🧑‍🏫 | ≈ 3 |
| 03 | **Iterace, výjimky, ověřování, moduly** | `03_iterace_vyjimky_overovani` | `03_ukoly` | `03x_doplnek_soubory` (pathlib, csv, json, formátování) | **DU1 zadání** (odevzdání T5) | 🚫, 🧑‍🏫 | ≈ 3 |
| 04 | **Funkce, uzávěry, třídy; SymPy jako orákulum** | `04_funkce_a_tridy` | `04_ukoly` | `04x_doplnek_tridy_sympy` (dataclass, dědičnost, SymPy) | **DU2 zadání** (odevzdání T6) | 🚫, 🧑‍🏫 | ≈ 5 |
| 05 | **NumPy I: pole v paměti, indexování, view/copy** (+ kontrolní test 1) | `05_numpy_pole` | `05_ukoly` | `05x_doplnek_dtype` (strukturované dtype, datum, řetězce) | DU1 odevzdání | 🚫, 🧑‍🏫 | ≈ 3 |
| 06 | **NumPy II: broadcasting, ufunc, lineární algebra** | `06_numpy_broadcasting_linalg` | `06_ukoly` | `06x_doplnek_linalg` (einsum, dávkové operace, scipy.linalg) | **DU3 zadání** (odevzdání T8); DU2 odevzdání | 🚫, 🧑‍🏫 | ≈ 3 |
| 07 | **Grafy a první párová práce s AI** (+ kontrolní test 2) | `07_grafy` | `07_ukoly` | `07x_doplnek_grafy` (3D, animace, polární grafy, výřezy) | – | 🚫, 🤝 | ≈ 8 |
| 08 | **SciPy I: ověřování, integrace, ODR, fitování** | `08_scipy_integrace_ode_fit` | `08_ukoly` | `08x_doplnek_optimalizace` (minimize, root, interpolace, speciální funkce) | **DU4 zadání** (odevzdání T10); DU3 odevzdání | 🚫, 🤝 | ≈ 8 |
| 09 | **SciPy II: řídké matice a FFT** | `09_ridke_matice_fft` | `09_ukoly` | `09x_doplnek_pandas_a_soubory` (pandas 3, soubory s poli, csgraph, filtry) | **DU5 zadání** (odevzdání T12) | 🚫, 🤝 | ≈ 8 |
| 10 | **Inženýrství kódu: testy, balíčky, práce s agentem** | `10_testy_balicky_agent` | `10_ukoly` | `10x_doplnek_typy_kvalita` (typy, ruff, hypothesis) | **projekt zadání** (odevzdání ve zkouškovém); DU4 odevzdání | 🚫, 🤝, 🤖 | ≈ 20–35 (1 relace agenta) |
| 11 | **Výkon a paralelismus: měření, model nákladů, Numba** | `11_vykon_a_paralelismus` | `11_ukoly` | `11x_doplnek_cython_nativni`, `11y_doplnek_mpi` | projekt M1 (neděle T11) | 🚫, 🤝, 🤖 | ≈ 20–35 (1 relace agenta) |
| 12 | **Projektový týden 1: práce + konzultace** ([Week_12](Week_12/README.md)) | – | – | – | DU5 odevzdání; projekt M2 | 🤖 (projekt) | ≈ 20–35 |
| 13 | **Projektový týden 2: obhajoby + konzultace** ([Week_13](Week_13/README.md)) | – | – | – | projekt odevzdání ve zkouškovém | 🚫 u obhajoby | ≈ 20–35 |

Za semestr ≈ 125–185 kreditů na studenta (relace agenta ≈ 15–30 kreditů podle délky; kalibrace v lednu). Složka bloku `Week_XX/` obsahuje notebooky, data v `data/`
a DU ve `DUn/` (bloky 03, 04, 06, 08, 09). Soubory, které notebooky vytvářejí, jdou do `Week_XX/tmp/` (git je ignoruje).

## Dokumentace (`docs/`)

| Soubor | Obsah |
|---|---|
| [pravidla_AI.md](docs/pravidla_AI.md) | pravidla používání AI v předmětu |
| [nastaveni_AI.md](docs/nastaveni_AI.md) | účet GitHub, Copilot Free, soukromí, kontrola za 5 minut, rozpočet, Codespaces |
| [tutor_prompt.md](docs/tutor_prompt.md) | agent `tutor` a prompt pro režim 🧑‍🏫 |
| [ai_tahak.md](docs/ai_tahak.md) | rozpočet a návyky, jak zadávat úlohy AI, pracovní smyčka, katalog selhání |
| [overovaci_checklist.md](docs/overovaci_checklist.md) | jak ověřit numerický výsledek |
| [review_checklist.md](docs/review_checklist.md) | jak číst kód, který jsi nenapsal/a |
| [checklist_grafu.md](docs/checklist_grafu.md) | náležitosti vědeckého grafu |
| [AI_LOG_sablona.md](docs/AI_LOG_sablona.md) | šablona AI logu (DU4, DU5, projekt) |
| [odevzdavani.md](docs/odevzdavani.md) | odevzdávání a hodnocení DU |

Projekt: [projekt/zadani.md](projekt/zadani.md), [projekt/temata.md](projekt/temata.md), [projekt/rubrika.md](projekt/rubrika.md).

## Nástroje

| Nástroj | K čemu | Příklad |
|---|---|---|
| **uv** | Python 3.14 a knihovny přesně podle `uv.lock` | `uv sync`, `uv run python skript.py` |
| **pytest** | testy (DU, projekt, balík `vvp`) | `uv run pytest DU1 -q` |
| **ruff** | kontrola a formátování kódu | `uv run ruff check .`, `uv run ruff format soubor.py` |
| **GitHub Copilot Free** | chat (*Ask*, *Plan*, *Agent*, `tutor`), inline chat, doplňování, Copilot CLI | podle režimu AI, viz [nastavení](docs/nastaveni_AI.md) |
| **`vvp`** (tento repozitář, `src/vvp`) | pomůcky kurzu | `from vvp.verify import observed_order` |

Verze: Python 3.14, NumPy 2.5, SciPy 1.18, Matplotlib 3.11, pandas 3.1, SymPy 1.14, Numba 0.68, Cython 3.3
(přesně v `uv.lock`). Pravidla pro AI asistenty v repozitáři: [AGENTS.md](AGENTS.md).

### Pro vyučující a autory materiálů

- Prostředí kurzu: `uv sync --frozen` (v Codespace automaticky přes `.devcontainer/setup.sh`).
- Kontroly: `uv run ruff check .`, `uv run pytest tests -q`,
  `uv run python tools/run_notebooks.py Week_03 --check-clean`. Totéž dělá CI (`.github/workflows/ci.yml`).
- Hlavní notebooky, úlohy a DU vznikají z master verzí v `_solutions/` (soukromý repozitář `vvp-solutions`)
  nástrojem `tools/strip_solutions.py`, viz [tools/README.md](tools/README.md). Doplňky master nemají.
- Šablona studentského repozitáře je ve složce [`student_template/`](student_template/README.md).

## Poděkování a inspirace

Část materiálů vychází z projektů:
- [Lectures on scientific computing with Python](http://github.com/jrjohansson/scientific-python-lectures)
- [numerical_python_course](https://gitlab.com/coobas/numerical_python_course)
