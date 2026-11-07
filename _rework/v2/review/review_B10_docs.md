# Review v2 – blok 10, projekt a sdílené dokumenty/infrastruktura

Rozsah: `Week_10/` (hlavní notebook, úlohy, doplněk 10x, `numkit/`, `statistiky/`, `messy/`, `numkit_patch/`), `_solutions/Week_10/`, `projekt/`, `docs/`, `README.md`, `AGENTS.md`, `CLAUDE.md`, `.github/` (copilot-instructions, `agents/tutor.agent.md`, workflows), `.vscode/`, `.devcontainer/`, `student_template/`, `Week_12/README.md`, `Week_13/README.md`.

Hlavní notebook jsem prošel jako výuku (master), úlohy jako student (veřejná kopie), doplněk 10x a všechny podpůrné složky. Všechna čísla v textu jsem porovnal se spuštěným výstupem. Odkazy z notebooků do `docs/` a z dokumentů do notebooků jsem prošel grepem. Formát vlastního agenta `tutor` jsem ověřil proti aktuální dokumentaci VS Code.

Celkový dojem: B10 byl už v dobrém stavu, technicky správný a s funkčními kontrolami (mutant `h / 2`, wheel v čistém prostředí, přehrání pokusů agenta, záplata s `np.trapz`). Opravy se týkají hlavně praktické proveditelnosti agentní relace v Codespace (cesty, kontext, rozpočet), sjednocení pravidel o AI logu a několika chyb v infrastruktuře.

## Opraveno

### B10 – agentní práce (proveditelnost na Copilot Free)
- **Úloha 1 (🤖), krok 3.** Prompty neříkaly, ve které složce se pracuje. Agent v Codespace spouští příkazy z kořene `vvp-DU`, takže `uv run pytest tests/test_cumulative.py` by tam nenašel nic. Přidal jsem „Pracuješ jen ve složce `cviceni/Week_10/numkit_agent/`“ a „Hotovo je, když ve složce `numkit_agent` projde …“. Kontext je teď jen přiložený `AGENTS.md`, bez celé složky (méně tokenů). Přidal jsem i poznámku, že první `uv run` vytvoří `.venv` a git ho ignoruje.
- **Úloha 1, rozpočet.** Rozpočet „nejvýš 15 kroků agenta“ student nemá jak počítat. Nově je konkrétní: dva prompty a nejvýš jeden doplňující (odmítnutí změny testu, text je předepsaný), cenu každé odpovědi student zjistí najetím myší a součet zapíše do logu. Krok 4 má přesný příkaz pro commit; `git diff -- numkit_agent/tests/` má cestu relativní ke složce bloku.
- **💬 Ukázka 1.** `#file:tmp/numkit_demo/AGENTS.md` nemusí v nabídce `#` vůbec být, protože `tmp/` je v `.gitignore`. Agent by navíc spouštěl `uv run` z kořene kurzu. Nastavení je nově „složka `tmp/numkit_demo/` otevřená v novém okně VS Code“: `AGENTS.md` se pak načte sám a Source Control ukazuje diff demo repozitáře. `solution-note` popisuje `code -n tmp/numkit_demo` a zálohu pro Codespace v prohlížeči (cesta v promptu, `AGENTS.md` přetažením). Poznámka „v lednu zálohu přepiš“ zůstala.
- **Permissions *Manual*.** Text „každý příkaz schvaluješ zvlášť“ jsem přepsal na „(výchozí) – než agent spustí příkaz v terminálu, zeptá se“. Totéž v `docs/ai_tahak.md` §2 a `docs/nastaveni_AI.md` krok 6. Podle aktuální dokumentace VS Code jsou *Manual permissions* výchozí úroveň.
- **Limit kroků v nastavení.** Do `.vscode/settings.json` (kurz i šablona) a do obou `devcontainer.json` jsem přidal `"chat.agent.maxRequests": 15`, takže agent se po 15 krocích zastaví a zeptá. V `docs/nastaveni_AI.md` §4 je to popsané a označené *(ověří se v lednu)*.

### B10 – správnost a tok
- §2, zachycený výstup `uv init`/`uv add`: `uv run pytest -q` → „1 passed“ bylo nemožné, protože čerstvý projekt `uv init --lib` žádné testy nemá. Nově „no tests ran“ a věta „první napíšeš do `tests/`“.
- Úloha 5 (master, `findings`): „np.trapz, které NumPy 2 nemá“ → „od verze 2.4 nemá“. NumPy 2.0–2.3 ho má jako deprecated.
- Úloha 9 (CI červená): v B10 je DU5 rozpracovaný a CI je tedy červené tak jako tak, takže „počkej na zelený běh“ nešlo splnit. Nově se schválně selhávající test dává do **nového** souboru v hotovém DU1 (`DU1/tests/test_du1_ci.py`, zadané testy se nemění) a student sleduje řádek DU1 v souhrnu běhu (prošlo/selhalo).
- Cíle: „najít rozlezlý rozsah“ → „najít změny mimo zadání“. §3.2: „kurzový má do 3 KB“ → „ten v repozitáři kurzu“ (stejně v taháku, kde stálo „kurzovní“).
- Úvodní `solution-note`: tip na časování (§2.2 CI lze nechat na začátek části B).

### Sdílené dokumenty
- **AI log u úloh 🤖 na cvičení.** `docs/AI_LOG_sablona.md` tvrdil „úlohy 🤝/🤖 na cvičení: soubor nevedeš“, ale B10 úloha 1, B11 a §3.2 kurikula vyžadují u 🤖 `AI_LOG.md`. Sjednotil jsem to v `AI_LOG_sablona.md`, `ai_tahak.md` §7, `pravidla_AI.md` §6 a `student_template/README.md` §6: u 🤝 jeden řádek v buňce, u 🤖 navíc `AI_LOG.md` ve složce úlohy.
- `docs/review_checklist.md`: „pravidla AI, bod 4“ → „§7“ (odpovědnost je v §7).
- `README.md`, Rychlý start, krok 4: student otevíral notebook přímo v `kurz/`, kde se nemá nic upravovat. Nově `cp -r kurz/Week_01 cviceni/` a otevřít kopii.
- `AGENTS.md`: 3 014 B → 2 977 B (≤ 3 KB i při čtení jako 3 000 B), beze ztráty pravidla. `student_template/AGENTS.md`: řádek 🤖 zahrnuje i úlohy 🤖 v `cviceni/` (1 978 B, ≤ 2 KB).

### Šablona a infrastruktura
- **`cp -r kurz/Week_XX cviceni/` bez existující složky `cviceni/`** vytvoří `cviceni` jako kopii obsahu bloku, ne `cviceni/Week_01/` (ověřeno). Šablona `cviceni/` neměla. Přidal jsem `student_template/cviceni/README.md` (3 řádky návodu) a `mkdir -p cviceni` do `student_template/.devcontainer/setup.sh`.
- Rozšíření `GitHub.copilot` je zastaralé, doplňování kódu je dnes v `GitHub.copilot-chat`. Odebral jsem ho z obou `devcontainer.json` a z `.vscode/extensions.json`, aby instalace Codespace nehlásila chybu, až zmizí z Marketplace. Do `devcontainer.json` jsem doplnil `chat.agent.enabled: true`, aby odpovídal `.vscode/settings.json` (§5.4).
- `student_template/.devcontainer/setup.sh`: emoji ⚠️/ℹ️ ve výpisu skriptu → „VAROVÁNÍ:“/„Pozn.:“ (§4.1: žádné emoji v kódu ani výpisech). Syntaxi jsem ověřil přes `bash -n`.

### Projekt a projektové týdny
- **Dřívější obhajoba = odevzdání.** Nebylo řečeno, který commit se u dřívější obhajoby hodnotí. `projekt/zadani.md` §5, `Week_12/README.md` a `Week_13/README.md` nově říkají, že odevzdání pro dřívější obhajobu je poslední commit před nedělí 12. týdne a pozdější commity se nepočítají (outline: „students who submit by Sunday W12“).
- **W13, časování obhajob.** „8 min, každý pátý termín 5 min rezerva, ≈ 16–18 studentů“ nepočítalo se zápisem hodnocení a výměnou studenta. Nově 10minutové termíny (8 min obhajoba + 2 min zápis/výměna), nejvýš 15 studentů, poslední termín je rezerva. Při víc než 15 přihláškách obhajují ostatní ve zkouškovém. Konzultace během obhajob jen v rezervě nebo u asistenta (dřív „v mezerách“, které ale neexistovaly).
- `zadani.md` §5, M1: „`projekt/` s `AGENTS.md`“ → „kořenový `AGENTS.md` (sekce *My project*), v `projekt/` návrh specifikace …“. `AGENTS.md` leží v kořeni `vvp-DU`, jak říká §2.

### Ověřeno bez nutnosti změny
- B10 čísla: 47 testů numkit, `approx` 1e-6/1e-12, `assert_allclose` 1e-7/0, sin(π) = 1,22·10⁻¹⁶, chyba lichoběžníku 0,0165 ≤ 0,0258, řád 2,00, Gauss x⁶ 3,6·10⁻⁴, quad ± 1,6·10⁻¹⁴, mutant `h / 2` projde všemi 47 testy a 5 testů ✏️ ho zabije, wheel obsahuje jen balík. Pokus 1 a 2 v přehrání vypisují přesně to, co uvádí záloha (`(10,) == (11,)`, `0.2221…`). Záplata: 47 passed a `AttributeError: np.trapz`. `bisect(…, tol="1e-12")` opravdu padá na `if tol <= 0`.
- Názvy testů v tabulce §1.2 existují v `numkit/tests/`. Odkazy (→ 01 §1, 03 §3–4, 07 §3, 08 §1, 08 §4, 02 §2, 04 §4) míří na správné sekce. `projekt/temata.md` (→ 09 §2, 08 §1–3, 06 §1, 11 §3, 09 §4) i `docs/checklist_grafu.md`, `overovaci_checklist.md` (→ 07 §1, 07 §3, 08 §1) také.
- Odkazy z `Week_*/*.ipynb` do `docs/` (grep přes všechny notebooky): každý soubor existuje a obsahuje, co se o něm tvrdí. B01 → `nastaveni_AI.md` „Kontrola za 5 minut“ (§3), B07 → šablona grafu v `ai_tahak.md` a `checklist_grafu.md`, B08 → pět orákul v `overovaci_checklist.md` §1–5, B10 → `ai_tahak.md` §2 a `review_checklist.md` §1/§6/§8, B11 → `AI_LOG_sablona.md` a `review_checklist.md` §11. Kotvy `zadani.md#5-…`, `#6-ústní-obhajoba-8-minut--bez-ai`, `#7-…` a `README.md#hodnocení` odpovídají slugům GitHubu.
- Tabulka hodnocení v `README.md` = §6 kurikula (10/10/40/40, brány ≥ 5, DU5 → T12, rubrika 10/10/5/5/10). Tabulka bloků v README odpovídá souborům ve `Week_01`–`Week_13`. README má 142 řádků (≤ 150).
- `tutor.agent.md`: frontmatter `name`, `description`, `tools: ['read', 'search']` přesně odpovídá vzoru read-only agenta v aktuální dokumentaci VS Code (custom agents, `.github/agents/*.agent.md`). Tělo agenta = rámeček v `docs/tutor_prompt.md`. Kopie v šabloně je bajtově shodná.
- Čísla W12 (lichoběžník na ∫ sin: 2,58·10⁻², 6,43·10⁻³, 1,61·10⁻³, 4,02·10⁻⁴; řád 2,00) jsem přepočítal. W12 je pro 20 studentů realistický: stand-upy 20 × 3 min ≈ 60–80 min v 135minutovém okně.
- Úlohy: jádro 25 + 15 + 8 = 48 min. Kontroly úloh 1–3, 5–8 a 10 ověřují přesně, co zadání říká. Master projde, veřejná kopie běží.

## Časový plán

Heuristika §2 (`0,5·slova/130 + 0,8·kódové buňky + 2·boxy + minuty ✏️`) a reálná režie 💬.

| sekce | heuristika | + režie | odhad | plán outline |
|---|---|---|---|---|
| Úvod, Cíle | 2,3 | – | 3 | 5 |
| §1 Testy jsou specifikace (+ ✏️ 10) | 36,7 | – | ≈ 35 | 30 |
| §2 Balík s `uv` (+ ✏️ 8) | 19,1 | – | ≈ 19 | 20 |
| **část A (5–55)** | | | **≈ 55** | 50 |
| §3 Práce s agentem (💬 živá relace, 🪤 záplata) | 12,9 | +12 (💬), +5 (záplata) | ≈ 30 | 35 |
| §4 Projekt + Shrnutí | 1,9 | +6 (tabulka milníků) | ≈ 8 | 10 |
| **část B (65–110)** | | | **≈ 38** | 45 |
| celkem | | | ≈ 93–96 | 95 |

Část A je o ≈ 5 min delší, část B má rezervu. `solution-note` v úvodu radí v případě potřeby přesunout §2.2 (CI, ≈ 3 min) za přestávku. Úlohy, jádro: 1 (🤖, 25) + 2 (🚫, 15) + 3 (🚫, 8) = **48 min**. Běh: hlavní notebook 12 s (veřejný) / 16 s (master), úlohy 22 s (master), 10x 5–7 s.

Kredity v B10: vyučující ≈ 10–20 (💬 1). Student: úloha 1 ≈ 10–15 a úloha 4 ≈ 2, celkem ≈ 15 (agentní týden, §3.4).

## Ověření
- `tools/run_notebooks.py Week_10 _solutions/Week_10 --check-clean`: 5/5 OK. `strip_solutions.py _solutions/Week_10 --out Week_10 --check`: OK (30 souborů).
- `ruff check Week_10 _solutions/Week_10`: čisté. `ruff format --check` na podpůrných balících: čisté.
- Audit emoji (markdown mimo sadu §4.1, kód, `<summary>`) přes B10 notebooky, `docs/`, `projekt/`, README, AGENTS, šablonu, W12/W13: nic.
- JSON(C) všech upravených `settings.json`/`devcontainer.json`/`extensions.json` se dá rozparsovat. `bash -n` na upravený `setup.sh` prošel.
- Složky `tmp/` vytvořené běhy ve `Week_10` a `_solutions/Week_10` jsem smazal. DU v rozsahu nejsou (B10 DU nemá).

## Ponecháno záměrně
- 💬 Ukázka 2 (recenze záplaty) je provedená jako 🪤 diff bez AI. Outline ji nazývá ukázkou, ale §4.3 chce v B10 past ve tvaru diffu a AI tu není potřeba. Žádné kredity.
- Kurz ukazuje CI na workflow `numkit/.github/workflows/tests.yml`, ne na šabloně (outline: šablona). Workflow numkit má navíc ruff a mypy, které projekt potřebuje (`zadani.md` §4.5), a notebook na job `projekt` v šabloně odkazuje.
- §1 je podle heuristiky o ≈ 5 min delší než plán. Krácení by vzalo buď regresní test s původem hodnoty (přímo v outline), nebo ✏️. Místo toho tip na časování v `solution-note`.
- Prompt 1 používá agenta *Agent* se „zatím nic neměň“ místo samostatného *Plan*. Jedna konverzace znamená méně kroků a cache zůstane platná. Protokol v §3.1 a v taháku *Plan* zmiňuje.
- Komentáře `§7.5`/`§7.6` v `ci.yml` (číslování v1) jsou interní a neškodí.

## Pro jiné rozsahy
- **B01** (`01_ukoly.ipynb` úloha 1 je 🚫, ale obsahuje dotaz v *Ask* z kontroly za 5 minut): zvážit režim 🧑‍🏫 nebo poznámku, že dotaz na nastavení není „AI pro úlohu“. Kopírování `cp -r kurz/Week_01 cviceni/` v B01 teď funguje díky složce `cviceni/` v šabloně. U studentů, kteří repozitář založili dřív, by se kopie vytvořila špatně.
- **B09, B11** (kontrola na konci, needitováno): tabulka bloků v README odpovídá souborům (`09x_doplnek_pandas_a_soubory`, `11x_doplnek_cython_nativni`, `11y_doplnek_mpi`). Odkazy do `docs/` v B11 (`AI_LOG_sablona.md`, `review_checklist.md` §11) existují. B11 cituje (→ 10 §1, §3) správně. V době kontroly (11:23) měl B09 novější mastery než veřejné kopie a `strip_solutions.py --check` hlásil rozdíl u `09_*`. U B11 to platilo pro `11_vykon_a_paralelismus`. Druhý agent je ještě nevygeneroval.
- `tools/README.md` (mimo můj rozsah editace): obsahuje ⚠️ v poznámce a odkazy na §7.6/§7.7 (číslování v1). Kosmetické.

## Rozhodnutí pro vyučujícího
1. **Rozpočet agentní relace.** Podle `06_copilot_free.md` §4.1 stojí relace na modelu třídy Haiku ≈ 25–30 kreditů, takže úloha 1 (≈ 10–15) platí jen pro levnější modely v Auto. V lednu kalibruj (§4.4). Při malém přídělu Free udělej z úlohy 1 práci ve dvojici (jeden řídí, druhý ověřuje), jak už text nabízí.
2. **`chat.agent.maxRequests: 15`** (nově v nastavení repozitářů): ověř v testovacím kole, že ho VS Code 1.120+ respektuje a že se po 15 krocích opravdu zeptá. Starší dokumentace uváděla pro Free výchozí hodnotu 5. Když nastavení nefunguje, je neškodné.
3. **Odebrané rozšíření `GitHub.copilot`**: v lednu ověř, že doplňování kódu v Codespace funguje jen s `GitHub.copilot-chat` (podle VS Code je to sjednocené od konce roku 2025).
4. **Dřívější obhajoba = odevzdání k neděli 12. týdne** (nově výslovně): potvrď, nebo dovol commity až do termínu ve zkouškovém (pak by obhajoba v bloku 13 hodnotila jiný stav než finální odevzdání).
5. **W13, kapacita 15 obhajob** (10min termíny) místo 16–18: s asistentem by šly dvě paralelní linky. Pravidlo „méně než 10 přihlášek → blok 13 je konzultační“ ponechávám podle outline, i když tím brzké odevzdávající posune do zkouškového.
6. Demo agenta v novém okně (`code -n`) předpokládá desktopový VS Code vyučujícího. V prohlížečovém Codespace platí záloha ze `solution-note`.
