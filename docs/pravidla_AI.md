# Pravidla používání AI v předmětu Vědecké výpočty v Pythonu (LS 2026/27)

Tento předmět stanovuje pravidla pro používání nástrojů umělé inteligence (AI) ve smyslu
čl. 2 odst. 3 dokumentu *Pravidla a doporučení pro využívání AI na VŠB-TUO* (TUO_LEG_24_002,
verze B, účinnost od 1. 5. 2026). Podle tohoto článku se dokument na studenty vztahuje jen tehdy,
stanoví-li tak pravidla předmětu. **Pro tebe jsou tedy závazná pravidla níže.** Pravidla
akademické integrity a disciplinární řád platí vždy.

> **Kdo smí napsat kód?** Už od první hodiny může agent napsat celou část vymezenou v zadání 🤖. V projektu může napsat veškerý kód. V 🤝 můžeš po specifikaci převzít návrh z chatu. Režim 🧑‍🏫 vyhrazuje psaní tobě a 🚫 vylučuje veškerou AI. Při obhajobě předvedeš porozumění bez ní.

## Za co ručíš

Dokážeš vysvětlit, co se počítá a pro jaké vstupy, přečíst každý převzatý řádek a určit jeho účinek. Na malém příkladu předem určíš očekávaný výsledek, drobnou změnu zvládneš s dokumentací a ověříš ji v čistém jádře. U cizí knihovny vysvětlíš použité rozhraní a předpoklady metody. Nepožadujeme reprodukci dlouhých programů zpaměti.

Příklad z první dílny ukazuje, proč procvičujeme i samostatné čtení. Funkce může zanedbat dobu jízdy a přesto projít kontrolou pro jednu sekundu. Člověk vybírá druhý případ a rozhoduje, co bude ochoten převzít.

## 1. Dvě vrstvy

1. **Výklad a společná cvičení (hlavní notebook bloku, cvičení ✏️): AI je vždy dovolená jako vysvětlovač.**
   Kdykoli se můžeš Copilota (nebo jiného asistenta) zeptat, co dělá buňka, co znamená chyba nebo pojem.
   U ukázek 💬 může vyučující použít živého asistenta nebo připravenou odpověď. Ptej se na konkrétní místo a výsledek si ověř. Vlastní předpovědi dělej vždy bez AI.
2. **Úlohy, DU a obhajoby: každá položka má režim.** Je vyznačený jedním emoji
   v nadpisu úlohy nebo v hlavičce DU.

## 2. Režimy AI u úloh

| Režim | Rozsah práce |
|---|---|
| 🚫 bez AI | Chat, agent i doplňování vypnuté. Patří sem všechny předpovědi, ústní kontroly a obhajoby. |
| 🧑‍🏫 tutor | Smíš žádat vysvětlení pojmu, chyby a zadaného kódu. Žádné generování řešení ani jeho částí. Použij `tutor` nebo [tutorský pokyn](tutor_prompt.md). |
| 🤝 s ověřením | Po specifikaci může asistent navrhovat kód. Vložíš ho ty, samostatně zkontroluješ a zapíšeš použití. |
| 🤖 agentní práce | Povolíš zásah do vymezené části pracovní kopie. Nejdřív plán, pak jeden krok, ověření, diff, rozhodnutí a commit. V notebooku vedeš záznam. |

Režim platí jen uvnitř označené úlohy. Pokud dvě úlohy v jednom notebooku mají jiný režim, agent nesmí řešit tu druhou. V 🤖 při nejistotě předej pouze příslušnou buňku bez ostatních úloh. Zadání a nezávislé očekávání stanovíš předem. Výsledky vysvětluješ vlastními slovy.

- Každá úloha má svůj režim. Kdyby přesto někde chyběl, platí 🧑‍🏫.
- Úlohy „Odhadni, pak spusť“ jsou **vždy 🚫**.
- **Hodnocené práce:** DU1–DU3 🧑‍🏫 · DU4–DU5 🤝 · projekt 🤖 · ústní kontroly a obhajoby 🚫.

**Hodnocení**

| Složka | Body | Kdy | Režim AI |
|---|---|---|---|
| DU1–DU5 | 5 × 10 = **50** (+2 bonus u každého, strop 50) | DU1 B03→T5, DU2 B04→T6, DU3 B06→T8, DU4 B08→T10, DU5 B09→T12 | DU1–3 🧑‍🏫, DU4–5 🤝 |
| Projekt + obhajoba | **50** | zadání B10; M1 neděle T11; M2 neděle T12; obhajoba T13 nebo ve zkouškovém | 🤖 (obhajoba 🚫) |

**Podmínky absolvování:** aspoň 51 bodů celkem a obhájený projekt. (B = blok, T = týden semestru.)

V blocích 01–06 zkoušíš vždy jeden omezený zásah agenta. Od 07 přibývá samostatné zadání celého výstupu, od 10 také práce na projektu. U konkrétní úlohy rozhoduje její značka, stejný režim platí i doma.

## 3. Doplňování kódu

Doplňování je generování kódu. Šablona ho má vypnuté. Zapínej ho jen u 🤝 a 🤖, před další úlohou ho zase vypni.

## 4. Výběr nástroje

[Průvodce nastavením](nastaveni_AI.md) popisuje školní OpenCode v době cvičení, agenta ve VS Code i postup bez připojení. Na školním serveru začínáš modelem Haiku. Aktuální limity uvidíš v přehledu serveru. Placený účet ani použití konkrétního modelu se nehodnotí.

## 5. Ústní kontroly a obhajoby jsou vždy bez AI

**Kontrolou základů bez AI je ústní obhajoba DU.** Každý během semestru obhájí aspoň jeden DU
(5 minut v bloku, §7): vysvětlíš vlastní kód, provedeš malou úpravu a předpovíš její účinek. Tím
ukážeš, že základy (objektový model Pythonu, floaty, pole NumPy, pohledy a kopie, broadcasting,
ověřování) zvládáš sám/sama. Obhajoba DU, namátkové ústní kontroly i obhajoba projektu
probíhají bez jakékoli AI. Používat AI během ověřování znalostí je nepřípustné i podle
čl. 5 odst. 2 pravidel VŠB-TUO.

## 6. Záznam o použití AI

Použití AI přiznáváš v sekci **Použití AI** přímo v notebooku (čl. 4 odst. 2).

- U menší úlohy stačí řádek: `Použití AI: <nástroj/model> · <k čemu> · <převzato/upraveno/odmítnuto> · <jak ověřeno>`.
- DU1–DU3: napiš, co jsi řešil/a s tutorem; kód píšeš sám/sama.
- DU4–DU5 a projekt: průběžná tabulka podle [šablony](AI_LOG_sablona.md) a krátká reflexe.
- Když AI nepoužiješ, napiš „Nepoužil/a jsem AI.“

Pokud rozhraní neukazuje model, uveď nástroj a „model nezobrazen“. Přiznané použití v dovoleném režimu je v pořádku.
AI nemůže být uvedena jako spoluautor (čl. 4 odst. 3).

## 7. Odpovědnost a ústní kontroly

Za odevzdaný kód odpovídáš ty, ne nástroj (čl. 4 odst. 1). Musíš rozumět každému řádku a umět ho
**bez AI** vysvětlit a upravit. Proto:

- v každém bloku vyučující během samostatné práce namátkově zkouší 2 studenty (3 min),
- každý obhajuje aspoň jeden DU (5 min, bloky 05–12, termín oznámen týden předem) – to je kontrola základů bez AI (§5),
- projekt obhajuješ ústně (8 min) v 13. týdnu nebo ve zkouškovém období.

Když kód nevysvětlíš nebo neupravíš, může být hodnocení sníženo bez ohledu na to, zda kód funguje.

## 8. Ověřování

- Numerické výsledky ověřuješ **nezávisle na AI**: analytické řešení, řád konvergence, invarianty
  a zákony zachování, srovnání s referenční knihovnou, vyrobené řešení. Návod: [ověřovací checklist](overovaci_checklist.md).
- Od DU4 má notebook úkolu sekci **„Ověření“** s výčtem použitých kontrol a zdůvodněním, proč jsou nezávislé.
- AI **nesmí** upravovat, mazat ani přeskakovat dodané kontroly ani povolovat tolerance, aby kontrola „prošla“.
  Vlastní kontroly projektu volíš a zdůvodňuješ ty; očekávané výsledky musí být nezávislé na implementaci.
- Otázka „Je to správně?“ je návodná. Ptej se „Najdi chybu“ nebo „Uveď tři způsoby, jak to může
  být numericky špatně“ a tvrzení si ověř. Víc v [taháku k AI](ai_tahak.md).

## 9. Ochrana dat

- Do AI nevkládej osobní údaje (své ani cizí), hesla, tokeny, klíče ani nezveřejněná výzkumná data
  či data třetích stran (čl. 4 odst. 4 pravidel VŠB-TUO). Data z kurzu jsou veřejná, ta vkládat smíš.
- U externích chatů vypni využití obsahu k trénování. Zkontroluj také automaticky přiložené soubory a výstupy. Pokud to nemůžeš zajistit, použij připravenou variantu bez AI.
- Hostovanou službu DeepSeek nepoužívej (varování NÚKIB).

## 10. Rovný přístup

Všechny úlohy lze splnit bez placeného nástroje a také zcela bez AI. Pokud služba nefunguje, použij připravený návrh k recenzi nebo pracuj samostatně. Stejné cíle, ověření a obhajoba platí i v této variantě. U cvičení ve dvojici každý doloží, co převzal a ověřil. Nepředávej jinému člověku přístup ke svému účtu.

## 11. Vyučující

Vyučující nepoužívají AI k hodnocení tvých prací ani k opravě testů (čl. 5 odst. 4 pravidel VŠB-TUO).
Kontrolní buňky jsou deterministické programy, nejde o AI. Detektory „textu psaného AI“
se nepoužívají (jsou nespolehlivé).

## 12. Porušení pravidel

Porušením je zejména: použití AI v úloze 🚫, nechat si v režimu 🧑‍🏫 vygenerovat řešení,
nepřiznané použití AI, nechat agenta měnit dodané kontroly nebo tolerance, odevzdat kód, který neumíš vysvětlit.
Důsledkem může být 0 bodů za danou práci, opakování obhajoby a v závažných případech postup podle
disciplinárního řádu. Když si nejsi jistý/á, zda je něco povolené, **zeptej se předem** a zapiš to.

## 13. Časté otázky

**Smím se při výkladu ptát na probranou látku?** Ano. Režim platí pro
jednotlivá zadání. Odhady a obhajoby zůstávají vždy bez AI.

**Smím v režimu 🧑‍🏫 vložit do chatu svůj kód s chybou?** Ano: požádej o vysvětlení chyby a nápovědu,
ne o opravený kód. Opravu napíšeš sám/sama.

**Smím v režimu 🧑‍🏫 používat doplňování kódu?** Ne. Doplňování je generování kódu.

**Došly mi kredity. Co teď?** Úlohy 🚫 a 🧑‍🏫 to neovlivní (tutor funguje i v prohlížečovém chatu
s [tutorským promptem](tutor_prompt.md)). U 🤝/🤖 použij záložní možnosti z [nastavení AI](nastaveni_AI.md)
nebo pracuj ve dvojici se spolužákem (jeden řídí, druhý ověřuje; oba zapíšou).

**Smím si nechat od AI opravit češtinu v odpovědích v notebooku?** Ano (jazykové úpravy povoluje
i čl. 5 odst. 1 pravidel VŠB-TUO). Uveď to jednou větou v záznamu o použití AI.

**Smím se v režimu 🤝 zeptat dvakrát a vybrat lepší výsledek?** Ano. Zapiš obě odpovědi
(a modely, které Copilot ukázal) a uveď, proč jsi vybral/a jednu z nich.

**Agent navrhl změnit `rtol=1e-10` na `rtol=1e-3`, aby kontrola prošla. Co teď?** Odmítni a zjisti,
proč kontrola selhává. Do logu zapiš „odmítnuto“ a důvod.

---

*Dokument se může během semestru upřesnit; platná verze je vždy v repozitáři kurzu
(`docs/pravidla_AI.md`). Změny vyučující oznámí v LMS.*
