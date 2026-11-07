# Projekt: Numerický mini-balík

> 🤖 **Režim AI: agentní práce.** Na projektu smíš pracovat s agentem (Copilot Chat → *Agent*, Session Target *Local*, nebo Copilot CLI) podle protokolu z bloku 10. Testy (orákula) jsou tvoje, AI log je povinný a **ústní obhajoba je bez AI**.

| | |
|---|---|
| **Zadání** | blok 10 (`kurz/Week_10/10_testy_balicky_agent.ipynb` §3–4, úlohy `10_ukoly.ipynb`) |
| **Milníky** | téma do konce bloku 10 · **M1** v neděli 11. týdne · **M2** v bloku 12 (§5) |
| **Odevzdání** | ve zkouškovém období; termín najdeš v LMS (rozhoduje poslední commit před termínem) |
| **Body** | 40 (hodnocení: [rubrika.md](rubrika.md)) |
| **Rozsah** | ≈ 25–30 hodin samostatné práce |
| **Témata** | [temata.md](temata.md) (A–E, nebo vlastní téma F: návrh do konce bloku 10, schválení nejpozději s M1) |
| **Forma** | individuální; nápady můžeš probírat se spolužáky, kód ne |

## 1. O co jde

Napíšeš malý, **instalovatelný** balík v Pythonu, který řeší jednu numerickou úlohu z [temata.md](temata.md) – a hlavně **dokážeš, že ji řeší správně a jak rychle**. Kód smí z velké části napsat agent. Body ale nedostaneš za kód, nýbrž za to, co z kurzu umíš jen ty:

1. **specifikace** – přesně popsané API (vstupy, tvary, dtype, tolerance, výjimky),
2. **testy s nezávislými orákuly** – analytické nebo vyrobené řešení, řád konvergence, invarianty, referenční knihovna,
3. **důkazy správnosti** – grafy konvergence s pozorovaným řádem, kontrola invariantů, srovnání se SciPy, poctivě popsané meze,
4. **důkazy výkonu** – profil, jedna změřená optimalizace, škálování, ověření, že rychlá verze počítá totéž,
5. **reprodukovatelnost** – `pyproject.toml` + `uv.lock`, src layout, ruff, mypy, zelená CI, notebook, který proběhne odshora dolů,
6. **řízení agenta** – `AGENTS.md`, plán → malý krok → test → diff → commit, AI log,
7. **porozumění** – u obhajoby vysvětlíš a bez AI upravíš kterýkoli kus kódu.

Vzorem je balík `kurz/Week_10/numkit` (struktura, `pyproject.toml`, testy, `AGENTS.md`, CI).

## 2. Co odevzdáváš

Projekt je složka `projekt/` ve tvém soukromém repozitáři `vvp-DU` (stejný repozitář jako DU). Je to **samostatný projekt `uv`** s vlastním `pyproject.toml` a `uv.lock`:

```
vvp-DU/
├── AGENTS.md                       # doplněná sekce "## My project" (M1; 10_ukoly.ipynb, úloha 4)
├── .github/workflows/tests.yml     # job "projekt" rozšířený o ruff a mypy (viz §4.5)
└── projekt/
    ├── pyproject.toml              # [project], [build-system] hatchling, [dependency-groups] dev,
    │                               # [tool.ruff], [tool.pytest.ini_options], [tool.mypy]
    ├── uv.lock
    ├── .python-version             # 3.14
    ├── README.md                   # specifikace (§4.2) a návod ke spuštění
    ├── AI_LOG.md                   # podle kurz/docs/AI_LOG_sablona.md (§4.7)
    ├── src/<tvuj_balik>/           # kód balíku (src layout)
    ├── tests/                      # tvoje testy
    └── report.ipynb                # důkazy správnosti a výkonu (§4.4)
```

Pokud chceš projekt v samostatném soukromém repozitáři, je to v pořádku: stejná struktura v kořeni, `AGENTS.md` v kořeni, vyučující (`Beremi`) jako collaborator a odkaz uveď ve formuláři v LMS (konec bloku 10).

### Jak začít

```bash
cd vvp-DU
cp -r kurz/Week_10/numkit projekt         # kostra: pyproject, src layout, testy, AGENTS.md
cd projekt
rm -rf .github AGENTS.md                  # CI i AGENTS.md patří do kořene vvp-DU
# přejmenuj balík: src/numkit → src/<tvuj_balik>, name v pyproject.toml, importy v testech;
# kód a testy numkit smaž nebo nahraď svými
# u témat B a C smíš převzít funkce z numkit, ale hodnotí se jen to, co v numkit není (temata.md)
uv add --dev matplotlib ipykernel         # pro report.ipynb
uv lock && uv sync
uv run pytest -q
git add -A && git commit -m "Projekt: kostra balíku"
```

## 3. Jak pracovat s agentem (pravidla režimu 🤖)

Postupuj podle protokolu z bloku 10 (hlavní notebook §3) a [kurz/docs/ai_tahak.md](../docs/ai_tahak.md):

1. **Kontext** – `AGENTS.md` (sekce *My project*) a specifikace v `README.md` existují dřív než kód.
2. **Plán** – pro každý větší krok si nech nejdřív navrhnout plán a zkontroluj metodu a rozsah.
3. **Malé kroky** – jedna funkce nebo jedna oprava; před krokem commit, po kroku `git diff`.
4. **Testy jsou smlouva** – testy píšeš **ty**. Agent testy nepíše ani neupravuje; když ti AI navrhne kostru testu, orákulum (očekávanou hodnotu, vlastnost, toleranci) přepíšeš a zdůvodníš a uvedeš to v AI logu. `git diff -- projekt/tests/` po kroku agenta musí být prázdný.
5. **Ověření** – po každém kroku `uv run pytest -q`, `uv run ruff check .`, `uv run mypy`; numerické výsledky ověřuj nezávisle na AI.
6. **Stop** – dvě neúspěšné iterace agenta = přestaň, přečti kód, napiš minimální příklad (MRE).
7. **Rozpočet (Copilot Free)** – zhruba **jedna krátká agentní relace týdně** (≤ 15 kroků, ≈ 15–30 kreditů podle délky): nejdřív plán (*Plan* nebo „zatím nic neměň“), v promptu podmínka zastavení („hotovo je, když projde `uv run pytest tests/test_x.py -q`; testy neměň“), pro každý úkol nový chat, do kontextu jen potřebné soubory. Agent pracuje na souborech `.py`, ne v `report.ipynb` (úpravy notebooků agentem jsou nespolehlivé a drahé). Na ostatní otázky stačí *Ask*. Do `AI_LOG.md` zapiš u každé relace **model a cenu** (najetí myší na odpověď ukáže obojí).

Povoleno: agent píše implementaci, docstringy, grafy v reportu, refaktoruje; chat ti vysvětluje. Nepovoleno: agentem psaná nebo upravovaná orákula a tolerance, nepřiznané použití AI, kód, kterému nerozumíš. Úplná pravidla: [kurz/docs/pravidla_AI.md](../docs/pravidla_AI.md).

## 4. Požadavky

### 4.1 Balík

- src layout, `pyproject.toml` s build backendem `hatchling`, `uv.lock` commitnutý, Python 3.14.
- Závislosti jen ty potřebné (`numpy`, `scipy`, případně `numba`); vývojové v `[dependency-groups] dev` (`pytest`, `hypothesis`, `ruff`, `mypy`, `matplotlib`, `ipykernel`). Nové závislosti přidáváš ty, ne agent.
- Veřejné funkce mají **typové anotace** a **docstring ve stylu NumPy** (text česky, sekce `Parameters`/`Returns`/`Raises`/`Examples` anglicky). Identifikátory anglicky.
- Logika je v modulech; notebook jen volá, kreslí a komentuje.
- `uv run ruff check .`, `uv run ruff format --check .` a `uv run mypy` (doporučeně `strict = true`, minimálně `src/`) jsou čisté.
- Žádné zastaralé API (`np.trapz`, `np.random.seed`, `scipy.fftpack`, `csr_matrix`, `odeint`, …).

### 4.2 Specifikace (`README.md`)

1. **Úloha** – matematická formulace (rovnice, okrajové a počáteční podmínky, předpoklady).
2. **API** – tabulka veřejných funkcí: vstupy a výstupy s **tvary, dtype a jednotkami**, přesnost (řád, tolerance), výjimky pro neplatné vstupy.
3. **Jak spustit** – testy, lint, typy, report.
4. **Meze** – kdy metoda nefunguje nebo je nepřesná (stabilita, hladkost, velikost úlohy).

### 4.3 Testy (`tests/`)

- Aspoň **tři různé typy nezávislých orákul** (→ 10 §1.2): analytické nebo vyrobené řešení, řád konvergence, invariant / vlastnost (klidně `hypothesis`), referenční knihovna. Témata v [temata.md](temata.md) uvádějí konkrétní návrhy.
- Chybové cesty (`pytest.raises(..., match=...)`) a okrajové případy (tvary, dtype, `n = 1`).
- **Tolerance odvozené a zdůvodněné** v komentáři (odhad chyby, zaokrouhlení, přesnost reference).
- Testy píšeš ty (viz §3); celá sada běží pod 60 s (pomalé testy označ `@pytest.mark.slow`).
- Doporučeno: ruční mutační zkouška (→ 10 §1.3) – v AI logu nebo reportu uveď aspoň jednoho mutanta, kterého tvé testy zabily.

### 4.4 Report (`report.ipynb`)

Notebook proběhne **Restart & Run All** bez chyby (do ≈ 5 minut v Codespaces) a obsahuje:

**Správnost**
- graf konvergence (log-log, chyba vs. krok nebo počet uzlů) s referenční směrnicí a **pozorovaným řádem**, který odpovídá teorii – nebo vysvětlením, proč ne,
- kontrolu invariantů (zachování energie / hmoty, symetrie, …),
- srovnání se SciPy (nebo jinou nezávislou referencí) včetně přesnosti reference,
- **poctivou diskusi mezí**: kde metoda selhává a jak to víš.

**Výkon** (po bloku 11)
- profil **před** optimalizací (`cProfile` nebo `line_profiler`) – kde se tráví čas,
- **jednu změřenou optimalizaci** (vektorizace, řídké matice, lepší algoritmus, Numba, …) s časy před a po (`timeit` nebo vlastní měření s opakováním),
- **graf škálování** (čas vs. velikost úlohy v log-log) s odhadnutým exponentem a komentářem, jestli odpovídá modelu nákladů,
- **ověření, že rychlá verze počítá totéž** (`np.testing.assert_allclose` proti pomalé verzi nebo referenci).

Paralelizace není povinná. Codespace má 2 vCPU, často dvě vlákna jednoho fyzického jádra, takže paralelní zrychlení tam bývá kolem 1×; když paralelizaci zkoušíš, uveď počet fyzických jader a vysvětli výsledek (→ 11 §4).

### 4.5 CI

Šablona `vvp-DU` má v `.github/workflows/tests.yml` job `projekt`, který v `projekt/` spustí `uv sync --locked` a `uv run --no-sync pytest -q`. Přidej do něj kroky:

```yaml
      - name: Lint (ruff)
        if: hashFiles('projekt/pyproject.toml') != ''
        working-directory: projekt
        run: uv run --no-sync ruff check . && uv run --no-sync ruff format --check .

      - name: Typy (mypy)
        if: hashFiles('projekt/pyproject.toml') != ''
        working-directory: projekt
        run: uv run --no-sync mypy
```

Volitelně i spuštění reportu (`uv add --dev nbmake` a `uv run --no-sync pytest --nbmake report.ipynb`). Poslední běh před termínem musí být zelený.

### 4.6 `AGENTS.md`

Sekce `## My project` v kořenovém `AGENTS.md` (vzor: `kurz/Week_10/numkit/AGENTS.md`): téma a cíl, API (nebo odkaz na `README.md`), příkazy (`cd projekt && uv run pytest -q`, ruff, mypy), orákula, která testy používají, **zakázané akce** (úpravy `projekt/tests/`, tolerancí, nové závislosti, `git push`), konvence tématu (očekávané řády, invarianty).

### 4.7 `AI_LOG.md`

Podle šablony [kurz/docs/AI_LOG_sablona.md](../docs/AI_LOG_sablona.md), vedený průběžně. Log musí ukázat:

- **žádosti o plán** (a co jsi na plánu změnil/a),
- **aspoň jeden odmítnutý nebo opravený výstup agenta** a proč,
- u každého podstatného kroku **jak ověřeno** (konkrétní test, graf, srovnání – ne „fungovalo to“),
- u každé agentní relace **model a cenu** v kreditech (Auto volí model sám, proto ho zapisuj),
- tři řádky „co jsem se naučil/a o práci s AI“.

Pokud jsi AI nepoužil/a, napiš to – je to platný log.

### 4.8 Git

Pracuj v malých commitech během semestru (ne jeden commit na konci). Historie je součást důkazu, že projekt vznikal postupně a že jsi agenta řídil/a po krocích.

## 5. Harmonogram a konzultace

| Kdy | Milník | Co máš mít | Jak se kontroluje |
|---|---|---|---|
| **blok 10** | zadání projektu | do konce bloku vybrané téma A–F a adresa repozitáře ve formuláři v LMS | formulář v LMS |
| **neděle 11. týdne** | **M1** | kořenový `AGENTS.md` (sekce *My project*), v `projekt/` návrh specifikace API v `README.md` (funkce, tvary, dtype, tolerance), kostra balíku (src layout, `pyproject.toml`, `uv.lock`), CI zelená na testech kostry; téma F schválené | vyučující projde repozitář (po–út) a zapíše ti 1–3 řádky do `projekt/STATUS.md` |
| **blok 12** | **M2** (na cvičení) | aspoň 3 testy s orákuly různých typů (analytické řešení, řád konvergence, invariant nebo reference), které jsi napsal/a ty; první graf konvergence v `report.ipynb`; `AI_LOG.md` s aspoň jednou žádostí o plán a jedním odmítnutým výstupem | 3minutový stand-up |
| **neděle 12. týdne** | odevzdání pro dřívější obhajobu (nepovinné) | hotový projekt pushnutý do neděle a přihláška v LMS; hodnotí se poslední commit před tímto termínem, pozdější commity už ne | automatické kontroly (§7) |
| **blok 13** | obhajoby (dřívější termín) a konzultace | – | obhajoba 8 min |
| **termín v LMS** (ve zkouškovém, neděle před obhajobou) | **odevzdání** (ostatní) | poslední commit před termínem | automatické kontroly (§7) |
| **zkouškové období** | obhajoby | ostatní, kdo neobhajovali v bloku 13 | obhajoba 8 min |

M1 a M2 se samy nebodují. Chybějící M1 ale stojí 2 body z kritéria *Kvalita kódu a reprodukovatelnost*
a chybějící M2 2 body z kritéria *Specifikace a testy* ([rubrika.md](rubrika.md)).

**Konzultace.** Na skupinu zhruba 20 studentů nejsou desetiminutové konzultace s každým možné. Proto:

- **Stand-up, 3 min, na cvičení** (blok 12, případně 13): ukážeš výstup `uv run pytest -q`, odznak CI
  a jeden test s orákulem (a řekneš, proč je nezávislé), a řekneš další krok. Vyučující neladí tvůj
  kód, dá ti jeden směr. Pořadí (podle abecedy) je vyvěšené; kdo čeká, pracuje dál.
- **Písemný stav** v `projekt/STATUS.md`, který aktualizuješ před blokem 12 a před blokem 13
  (vyučující odpoví 1–3 řádky):
  `Téma · API (3 řádky) · Testy (orákula, kolik) · CI (odkaz) · Výkon (co změřeno) · Blokuje mě · AI (relace, kredity)`.
- **Copilot jako první konzultant:** dotaz v *Ask* s přiloženým `AGENTS.md` (≈ 1 kredit). Čas
  vyučujícího je na směr, ne na ladění.

**Pravidla na cvičení v projektových týdnech:** agent pracuje jen na souborech `.py`, ke kterým už
existují testy; před každým krokem agenta `git commit`; vyučující neladí výstup agenta – ukážeš diff a test.

**Rozpočet Copilotu:** jedna krátká relace agenta týdně (≤ 15 kroků, nejdřív plán, testy napřed,
podmínka, kdy je hotovo; ≈ 15–30 kreditů podle délky) a nejvýš dva dotazy v *Ask*. Když kredity dojdou: práce ve dvojici
(jeden řídí, druhý ověřuje; oba zapíšou do logu), Copilot Student, nebo dokončit bez AI – rubrika
hodnotí ověření a porozumění, ne množství použité AI.

## 6. Ústní obhajoba (8 minut, 🚫 bez AI)

Obhajoba probíhá v bloku 13 (dřívější termín) nebo ve zkouškovém období, u tvého počítače (nebo
v Codespaces) s tvým repozitářem. Projekt máš otevřený ve VS Code; editor, terminál a dokumentace
NumPy/SciPy jsou povolené. **Chat je zavřený a doplňování kódu vypnuté** (vidět ve stavovém řádku);
vyučující tě může požádat, abys otevřel/a přehled stavu Copilotu.

1. **Orákula** (≈ 1 min): ukážeš graf konvergence nebo kontrolu invariantu a řekneš, jaká orákula tvé testy používají.
2. **Vysvětli náhodnou funkci** (≈ 3 min): vyučující náhodně vybere veřejnou funkci tvého balíku.
   Vysvětlíš ji řádek po řádku a odpovíš na jedno „proč“ k numerice (proč tahle tolerance, proč tahle
   metoda, kdy je stabilní).
3. **Živá úprava s předpovědí** (≈ 3 min): malá změna zadaná vyučujícím (změnit okrajovou podmínku,
   přidat metodu Heun, změnit krok …). **Než** ji spustíš, předpovíš, co se stane (který test selže
   nebo projde, jak se změní řád nebo graf). Pak spustíš test nebo graf a výsledek porovnáš s předpovědí.
4. **Otázka k AI logu** (≈ 1 min): např. „Co jsi odmítl/a a proč?“

Obhajoba je za 10 bodů a **může snížit celkové hodnocení projektu**: když nedokážeš vysvětlit nebo
upravit vlastní kód, body za ostatní kritéria se úměrně sníží (až na 0). Neobhájený projekt znamená
nesplnění předmětu.

## 7. Odevzdání a kontrola

Vyučující po termínu naklonuje poslední commit před termínem a spustí:

```bash
cd projekt
uv sync --locked
uv run pytest -q
uv run ruff check . && uv run ruff format --check .
uv run mypy
uv run --with nbconvert jupyter nbconvert --to notebook --execute report.ipynb --output /tmp/report_out.ipynb
```

Kontrolní seznam před odevzdáním:

- [ ] `uv sync --locked` projde (commitnutý a aktuální `uv.lock`),
- [ ] testy, ruff a mypy projdou lokálně i v CI (zelený běh),
- [ ] `report.ipynb` proběhne Restart & Run All (výstupy z posledního běhu v něm klidně nech – vyučující ho stejně spustí znovu),
- [ ] `README.md` obsahuje specifikaci podle §4.2,
- [ ] testy mají aspoň tři typy orákul a zdůvodněné tolerance,
- [ ] `AI_LOG.md` splňuje §4.7, `AGENTS.md` má sekci *My project*,
- [ ] umíš bez AI vysvětlit každou funkci v `src/`.

Použití AI, které není v logu, je porušení pravidel (čl. 4 odst. 2 pravidel VŠB-TUO, [kurz/docs/pravidla_AI.md](../docs/pravidla_AI.md)). Přiznané a ověřené použití v povoleném režimu je v pořádku.
