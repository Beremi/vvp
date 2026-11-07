# Projekt: hodnocení (40 bodů)

Zadání: [zadani.md](zadani.md) · témata: [temata.md](temata.md). Hodnotí se poslední commit před termínem a ústní obhajoba. Hodnocení dělá vyučující (AI se k hodnocení nepoužívá); automatické kontroly (`pytest`, `ruff`, `mypy`, spuštění reportu) jsou deterministické.

## Přehled

| Kritérium | Body | Důkaz |
|---|---|---|
| **Specifikace a testy** | 10 | specifikace v `README.md` (vstupy/výstupy, tvary, tolerance), testovací sada s **≥ 3 typy nezávislých orákul** (analytické řešení, řád konvergence, invariant/vlastnost, referenční knihovna); testy nepsal agent (nebo je student přepsal a zdůvodnil) |
| **Důkazy správnosti** | 10 | `report.ipynb`: grafy konvergence s pozorovaným řádem, invarianty, srovnání se SciPy, poctivá diskuse mezí |
| **Důkazy výkonu** | 5 | profil před a po, jedna změřená optimalizace, graf škálování, ověření, že rychlá verze = správná |
| **Kvalita kódu a reprodukovatelnost** | 5 | `pyproject.toml` + `uv.lock`, src layout, čistý ruff/mypy, zelená CI, `AGENTS.md`, `AI_LOG.md`, „Restart & Run All“ funguje |
| **Ústní obhajoba** (8 min, bez AI) | 10 | orákula, vysvětlení náhodné funkce, živá úprava (např. přidat metodu, změnit okrajovou podmínku) s předpovědí efektu před spuštěním, otázka k AI logu; **obhajoba může celkové hodnocení snížit** |
| **Celkem** | **40** | |

## Podrobně

### Specifikace a testy (10 b)

| Položka | Body | Plný počet | Částečně |
|---|---|---|---|
| Specifikace v `README.md` | 3 | matematická formulace, tabulka API s tvary, dtype, jednotkami a přesností, výjimky, meze metody | API bez tvarů/tolerancí nebo chybí meze (1–2 b) |
| Orákula | 5 | ≥ 3 různé typy nezávislých orákul, každé smysluplně použité; chybové cesty a okrajové případy otestované | 2 typy orákul (2–3 b); jen hodnoty opsané z výstupu nebo testy „jen tvaru“ (0–1 b) |
| Tolerance a autorství | 2 | tolerance odvozené a zdůvodněné v komentářích; testy psal student (nebo přepsal orákula a uvedl to v AI logu) | tolerance bez zdůvodnění nebo „povolené, aby to prošlo“ (0–1 b) |

### Důkazy správnosti (10 b)

| Položka | Body | Plný počet | Částečně |
|---|---|---|---|
| Konvergence | 4 | log-log graf(y) s referenční směrnicí, pozorovaný řád odpovídá teorii (nebo je odchylka vysvětlena) | graf bez pozorovaného řádu nebo bez komentáře (1–2 b) |
| Invarianty | 2 | kontrola zákona zachování / symetrie / principu maxima s kvantitativním výsledkem | jen zmínka bez výpočtu (0–1 b) |
| Srovnání s referencí | 2 | srovnání se SciPy (nebo jinou nezávislou referencí) včetně přesnosti reference | srovnání bez tolerance/přesnosti (1 b) |
| Meze | 2 | poctivě popsané situace, kdy metoda selhává nebo je nepřesná, doložené výpočtem | obecné věty bez dokladu (0–1 b) |

### Důkazy výkonu (5 b)

| Položka | Body | Plný počet |
|---|---|---|
| Profil před a po | 1 | profil ukazuje, kde se tráví čas, a jak se to po optimalizaci změnilo |
| Změřená optimalizace | 2 | jedna optimalizace motivovaná profilem, časy před/po s opakovaným měřením a uvedením velikosti úlohy |
| Škálování | 1 | log-log graf čas vs. velikost úlohy s odhadnutým exponentem a komentářem k modelu nákladů |
| Rychlá = správná | 1 | `assert_allclose` (nebo test) rychlé verze proti pomalé / referenci |

### Kvalita kódu a reprodukovatelnost (5 b)

| Položka | Body | Plný počet |
|---|---|---|
| Balík | 1 | `pyproject.toml` + commitnutý aktuální `uv.lock` (`uv sync --locked` projde), src layout, typy a docstringy u veřejných funkcí |
| Statická kontrola | 1 | `ruff check`, `ruff format --check` a `mypy` bez chyb |
| CI | 1 | poslední běh job(ů) projektu před termínem je zelený |
| `AGENTS.md` a `AI_LOG.md` | 1 | sekce *My project* v `AGENTS.md`; AI log ukazuje **žádosti o plán**, **aspoň jeden odmítnutý nebo opravený výstup agenta** a u podstatných kroků **jak ověřeno**, u agentních relací model a cenu (+ 3 řádky „co jsem se naučil/a“) |
| Report běží | 1 | `report.ipynb` proběhne Restart & Run All bez chyby (≈ do 5 min) |

### Ústní obhajoba (10 b, 8 min, bez AI)

| Položka | Body | Plný počet |
|---|---|---|
| Orákula a vysvětlení náhodné funkce | 4 | ukáže graf konvergence nebo kontrolu invariantu a pojmenuje orákula; náhodně vybranou funkci vysvětlí řádek po řádku a odpoví na „proč“ k numerice (tolerance, volba metody, stabilita) |
| Živá úprava | 3 | zadanou změnu (např. přidat metodu, změnit okrajovou podmínku) napíše sám/sama, správně a v čase |
| Předpověď | 2 | před spuštěním správně odhadne efekt změny (testy, řád, graf) a výsledek vysvětlí |
| Otázka k AI logu | 1 | řekne, co z výstupu AI odmítl/a nebo opravil/a a proč a jak to ověřil/a |

**Pravidlo snížení.** Pokud student u obhajoby nedokáže vysvětlit nebo upravit vlastní kód, vyučující úměrně sníží body i v ostatních kritériích (až na 0) – za kód, kterému autor nerozumí, body nejsou. Projekt, který student neobhájí, znamená nesplnění předmětu.

## Další pravidla

- **Chybějící AI log** = 0 b za položku `AGENTS.md` a `AI_LOG.md`; nepřiznané použití AI je porušení pravidel (čl. 4 odst. 2 pravidel VŠB-TUO) a řeší se zvlášť.
- **Testy upravené agentem** (povolená tolerance, `skip`, `xfail`, smazané aserce), které nejsou v logu přiznané a zdůvodněné: 0 b za položku „Tolerance a autorství“ a vyučující může krácení rozšířit na celé kritérium.
- **Pozdní odevzdání:** hodnotí se poslední commit před termínem; pozdější commity se nehodnotí.
- **Milníky M1 a M2** ([zadani.md](zadani.md) §5) se samy nebodují. Chybějící M1 (neděle 11. týdne) stojí 2 body z kritéria *Kvalita kódu a reprodukovatelnost*, chybějící M2 (blok 12) 2 body z kritéria *Specifikace a testy*.
- **Vlastní téma (F)** se hodnotí stejnou rubrikou; bez schválení nejpozději s milníkem M1 (neděle 11. týdne) se nepřijímá.
