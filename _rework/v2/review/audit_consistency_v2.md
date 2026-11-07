# Audit konzistence v2 – celý kurz

Rozsah: všech 11 bloků (mastery v `_solutions/Week_XX/`, veřejné kopie znovu vygenerované `strip_solutions.py`), doplňky `02x`–`11y` (upravené přímo), DU1–DU5, ukázky a varianty kontrolních testů, `docs/`, `projekt/`, `README.md`, `student_template/README.md`, `Week_12/13/README.md` a plánovací dokumenty v `_rework/v2/`. Nástroje: skripty nbformat a grep ve `scratchpad/audit/` (audit emoji, struktura, AI řádky, resolver odkazů, jazyk, závislosti, zakázaná API).

## Opraveno

### 1. Emoji (4)
- `02_ukoly` úloha 6: `> ⚠️ **Záměrná chyba.**` → `> **Záměrná chyba.**`. Všechny notebooky s úlohami teď mají boxy bez emoji.
- DU4: boxy `> 🧮 **Numerika.**` a `> ⚠️ **Pozor.**` jsou bez emoji (v DU smí emoji jen v hlavičce, stejně jako v DU1–DU3 a DU5).
- `docs/odevzdavani.md`, standardní text DU: „(režim 🧑‍🏫, …)“ → „(režim AI jako tutor, …)“. Odrážka v DU3 je teď doslovně stejná jako v DU1/DU2.
- Audit emoji nad všemi 65 notebooky: 0 nálezů mimo sadu §4.1 (výjimky viz Ponecháno záměrně).

### 2. Struktura (≈ 45 úprav)
- Hlavička hlavních notebooků: věta o DU odpovídá vzoru §4.2. B05 a B07 bez dovětku o DU, B08 bez „(zadaný dnes)“.
- `## Cíle`: odrážky ve všech 11 blocích končí čárkou a poslední tečkou (B05, B06 měly středníky). V B07 a B08 zmizel prázdný řádek za „Po tomto bloku umíš:“.
- `**Navazuje na:**` má formát „téma (→ NN §m)“ a odkazy jdou vzestupně podle bloku (B02, B07, B11).
- Hlavička notebooků s úlohami má ve všech 11 stejné rozložení: titulek · legenda · odstavec „Jádro …“ · samostatný odstavec „Doplňování kódu zapni jen u 🤝/🤖 …“ · poznámky bloku. V 9 notebookách se předtím věta o doplňování slévala do jednoho odstavce s „Jádro“.
- Nadpisy Výzvy mají formát `### N. 🚫 Název`, tedy číslo a emoji vpředu jako u ostatních úloh: B02 (nově úloha 12, dřív bez čísla), B03, B04, B10. Kontrolní buňka ve Výzvě B02 má hlavičku `# --- Kontrola ---`.
- `## Co dál` v B03 a B04 je v odrážkách jako ve zbytku kurzu.
- Hlavičky doplňků `02x`–`06x` mají vzor `07x`–`11y`: „**Nepovinné, nezkouší se.** Rozšiřuje blok N (→ NN §m) o …; úlohy … ho používají.“ `02x` dostal `## Shrnutí` (jako jediný ho neměl).
- DU5 dostal pod hlavičkou odstavec o režimu jako DU1–DU4. DU3 má stejnou větu o tutorovi a obhajobě („5 minut v bloku, bez AI“) jako DU1, DU2, DU4 a DU5. Pořadí sekcí v DU1–DU5 odpovídá standardu.
- Kontrolní testy: ukázka KT2 má stejnou hlavičku režimu jako KT1 („na papíře bez poznámek, bez počítače a bez AI“; „zamčený počítač“ zmizel jako dřív v KT1). Nadpisy položek jsou ve stejném formátu `## Úloha N (k b) · Název`. Varianty KT1 A–C mají titulek „(s řešením, jen pro vyučujícího)“ jako varianty KT2.

### 3. Pravidla AI (≈ 30)
- AI log: 🤝 → řádek „Použití AI: …“; 🤖 → „Použití AI: … (podrobně v `AI_LOG.md`)“ a k tomu `AI_LOG.md` ve složce úlohy. Doplněno u B10 úlohy 1. B11 úloha 10 (Výzva) pracuje s agentem a vede `AI_LOG.md`, proto 🤝 → 🤖. Řádky u úloh 🧑‍🏫 jsou všude stejně `Použití AI: …` (B03 a B04 měly vlastní nápovědy v závorce). Kontrola po úpravě: každá úloha 🤝/🤖 má řádek, každá 🤖 zmiňuje `AI_LOG.md`.
- Rozpočet Copilotu má jedno poctivé znění: **„jedna agentní relace ≈ 15–30 kreditů podle délky; drž ji krátkou“**, v běžném týdnu ≈ 15 kreditů (≤ 6 dotazů).
  - Upravená místa: B01 (§4 a Shrnutí), B10 (hlavní notebook §3 a poznámka k ukázce), B10/B11 úloha 1 krok 3, práh ukončení relace v B11 (15 → 30), `docs/nastaveni_AI.md` (§1, §4), `ai_tahak.md` §0, `pravidla_AI.md` §4, `student_template/README.md`, `projekt/zadani.md` (2×), `Week_12/13/README.md` a sloupec kreditů v `README.md` (agentní týdny ≈ 20–35, semestr ≈ 125–185).
  - Hlavičky úloh B07–B11 mají řádek „**Rozpočet Copilotu na tento blok:** …“, B09 ho dostal nově.
- Názvy v rozhraní Copilotu: B07 ukázka 1 už neuvádí *Session Target* u inline chatu (týká se jen agentních relací). Jinak je všude Ask/Agent/Plan, Session Target *Local*, *Auto*, Permissions *Manual* a agent `tutor`.
- `01_ukoly` úloha 1 (🚫): přibyla věta, že dotaz v *Ask* z kontroly za 5 minut jen ověřuje nastavení (podnět z recenze B10).

### 4. Odkazy (14)
- Resolver prošel 200 odkazů `(→ NN §m)` z notebooků, DU, doplňků, `docs/`, `projekt/` a kontrolních testů, všechny míří na existující sekce. Ručně jsem zkontroloval i obsah cílů.
- Sjednocený formát: odkazy na doplněk jsou `(→ 04x §1)`, `(→ 05x §1)`, `(→ 07x §2)`, `(→ 09x §7/§8.1/§8.2)`, `(→ 10x §6)`. Dřív tu stály celé názvy souborů nebo jen „viz doplněk“. Odkazy na úlohy mají tvar „úloha N v `NN_ukoly`“ (DU5, B01). V `projekt/` je místo „(→ blok 10, §1.2)“ nově „(→ 10 §1.2)“, totéž pro §1.3 a „blok 9 §2“.
- Odkazy „úloha N“ mezi hlavními notebooky, úlohami a DU jsem ověřil ručně (B02 → úloha 11, B07 → úloha 7, B08/B09 Co dál, B11 → úloha 9, DU5 → `09_ukoly` úloha 6).

### 5. Jazyk (11)
- Desetinná čísla v próze, která jsou pythonovské hodnoty, jsou v backtickách: `03x` (5×), `03_ukoly`, DU1, DU2.
- DU4 „úlohu specifikuješ“ → „zadání specifikuješ“ (pravidlo úloha/úkol). `11y` a `docs/nastaveni_AI.md`: „2 jádra“ → „2 vCPU“.
- Kontroly bez nálezu: spojovník místo pomlčky, rovné uvozovky, `...` v próze, rozsahy se spojovníkem. Varianty glosáře (reziduum, strojové epsilon, orákulum, vyrobené řešení, servilnost, kontrolní test, zastaralé API) jsou jednotné.

### 6. Závislosti (0 oprav)
- NumPy před B05 je jen na povolených místech: ochutnávka v B01 §5.4 a ověření verze v `01_ukoly` úloze 7 (Navíc).
- Matplotlib před B07 je jen v DU3, které se odevzdává po B07.
- `@dataclass` před B04 se nevyskytuje. `match` je jen v `04x` §1 a v úloze 10 (Výzva) `04_ukoly`, která na `04x` §1 odkazuje. Žádný hlavní notebook ani jádro úloh `match` nepoužívá.
- Psaní testů před B10 se nevyskytuje (B01 a B03 testy jen spouštějí).

### 7. Dokumentace a plánovací dokumenty
- `curriculum_v2.md`:
  - §1 kredity agentních týdnů a semestru,
  - §2 heuristika (boxy = jen 🔮/🪤, 💬 ≈ +2–3 min),
  - §3.4 kanonické znění rozpočtu,
  - §3.5 AI log u 🤖 a 🧑‍🏫,
  - §4.6 nadpis Výzvy a rozložení hlavičky; boxy v úlohách a DU bez emoji; formát odkazů,
  - §4.7 odstavec o režimu a slova místo emoji v instrukcích DU,
  - §5.2 hlavička doplňků,
  - §7 `enumerate`/`zip` v B03, `match` jen v `04x`, povolené výjimky.
- `outlines/block_01–11.md`: oddíl „Stav po implementaci“ s věcnými změnami recenzí. Patří sem časový plán B04 (přestávka po §2 ≈ 50. min), B05 (💬 v §1; 20–53–60, přestávka 60–70), B06 (přestávka po §2 ≈ 60. min), dále přesuny v B03, B07, B08, B09, B11 a nová zadání úloh.
- `testing_plan.md`: nové položky T-smt (`lscpu` + B11 §4), T-agent-cost, T-maxrequests, T-copilot-ext, T-git-lab.
- `projekt/zadani.md` (Výkon): paralelizace je nepovinná a v Codespace (2 vCPU) bývá zrychlení ≈ 1×, proto uvést fyzická jádra (→ 11 §4). Totéž stojí u Numby s `prange` v `temata.md` D.

### Vyřízení `cross_scope_inbox.md`
1. 🧑‍🏫 ve standardním textu `odevzdavani.md` a v DU3 – opraveno (viz 1).
2. Obhajoby DU4/DU5 – „5 minut v bloku“ už opravili recenzenti, DU3 sjednoceno.
3. Box ⚠️ v B02 úlohách – opraveno, navíc i DU4.
4. `# TODO: doplň` v `%%bash` – ověřeno ve veřejném `01_ukoly`.
5. Časové plány B05/B06 a heuristika v §2 – zapsáno (viz 7).
6. Pravidlo AI logu v B11 a všech úlohách – sjednoceno (viz 3).
7. Otevřená rozhodnutí – sloučena níže.
8. SMT / „2 jádra“ – opraveno v `11y`, `nastaveni_AI.md`, `projekt/`, `testing_plan.md`.
9. Soubory agenta v `tmp/` – B10 (`numkit_agent/`), B11 (`moments.py`) i projekt (`projekt/`) mají soubory agenta mimo `tmp/`. V `tmp/` zůstávají jen úlohy bez agenta.
10. DU5 – hotovo.

## Ověření (vše prošlo)
- `run_notebooks.py Week_* _solutions/Week_* --check-clean -j 8`: **65 prošlo, 0 selhalo** (628,7 s).
- `strip_solutions.py --check` pro týdny 01–11: všechny veřejné soubory odpovídají masterům.
- DU mastery (viditelné + skryté testy): DU1 55, DU2 40, DU3 33, DU4 34, DU5 31 passed. Veřejné sbírání testů: 11 / 13 / 20 / 12 / 16.
- `.venv/bin/pytest tests -q`: 64 passed. `.venv/bin/ruff check .`: All checks passed.
- Audit emoji: 0 nálezů v 65 notebookách. Zakázaná API se vyskytují jen v 🪤, ⚠️ Verze, úlohách na kritiku, `solution-note` a ve Shrnutí ve tvaru „X → Y“.
- Smazány složky `tmp/` po bězích (12 ve `Week_*`/`_solutions`, 2 v DU4) a kořenové `.pytest_cache`. `git status` neukazuje zbloudilé soubory.

## Ponecháno záměrně
- B01 §2–§4 používá emoji režimů v tabulce a výkladu, protože tady se režimy zavádějí (stejně jako v `docs/`). Poznámky `solution-note` (jen v masteru) zmiňují ✏️/💬/🔮 jako odkazy na sekce.
- Hlavičky úloh B07–B11 zmiňují 🤝 v poznámce o rozpočtu, stejně jako to dělá předepsaná věta o doplňování (`u 🤝/🤖`).
- Úlohy 🧑‍🏫 mají řádek `Použití AI: …` (zápis toho, na co se student tutora ptal), jednotně v 8 úlohách.
- Poznámky bloku v hlavičkách B03–B06 („Za každou úlohou je kontrolní buňka …“) a v B08 (o řádu konvergence) zůstávají jako poznámky konkrétního bloku.
- Lokální odkaz „(→ §1)“ uvnitř B06. Buňky `%%bash` v B01 s tagem `needs-solution` (příkazy gitu).
- `tools/README.md` (⚠️ a číslování §7.x z v1) leží mimo rozsah.

## Rozhodnutí pro vyučujícího
1. **Rozpočet Copilotu:** platí kanonické znění „relace agenta ≈ 15–30 kreditů“. Agentní týdny tak vycházejí na ≈ 20–35 kreditů a semestr na ≈ 125–185. V lednu kalibruj na Free (T-agent-cost). Při malém přídělu: agentní úlohy ve dvojici, případně jen ukázka vyučujícího. Šest dotazů za blok (B07–B09) je při pesimistické ceně ≈ 18 kreditů, případně snížit na 5.
2. **`match`:** zůstává jen v doplňku `04x` (návrh), nebo ho přesunout do jádra B02 §3?
3. **Přestávky:** B04 po §2 (≈ 50. min) místo 55. minuty, B06 po §2 (≈ 60. min). B08 (≈ 94 min) při skluzu zkrať závěr nebo vynech §5. V B05 jsou na část B jen těsné 3 minuty.
4. **Kontrolní testy:** T1 (testy, nebo ústní zkoušení) zůstává otevřené. Oba testy jsou nově jen na papíře; pokud chceš variantu na počítači, doplň ji jednotně do ukázek i variant. KT1 C8 používá generátor místo `map` (pro `map` by ho musel učit B03). KT2 varianta B nemá položku na `isclose`/`atol`.
5. **Termíny a obhajoby:** T2 DU5 v W12 (ponecháno). T3 obhajoby v W13, nebo ve zkouškovém. Dřívější obhajoba hodnotí odevzdání k neděli 12. týdne. W13 má kapacitu 15 obhajob v 10min termínech, s asistentem dvě linky. T4 váha práce na cvičení (návrh: žádná).
6. **Prostředí – ověřit v lednu:**
   - git ≥ 2.28 v učebně,
   - Codespace „2-core“ = 2 vCPU jednoho jádra? Pak paralelní zrychlení ukaž na svém počítači,
   - funguje `chat.agent.maxRequests: 15`?,
   - funguje doplňování bez rozšíření `GitHub.copilot`?,
   - ukázka agenta přes `code -n` potřebuje desktopový VS Code.
7. **Zálohy všech ukázek 💬** zatím nejsou skutečné záznamy (`solution-note`). V testovacím kole je nahraď skutečnými.
8. **Hilbertovo cvičení (B06):** práh `n_first_bad` je na hraně (11, na jiném BLAS 12). Kontrola obojí přijme.
