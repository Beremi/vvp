# Pravidla používání AI v předmětu Vědecké výpočty v Pythonu (LS 2026/27)

Tento předmět stanovuje pravidla pro používání nástrojů umělé inteligence (AI) ve smyslu
čl. 2 odst. 3 dokumentu *Pravidla a doporučení pro využívání AI na VŠB-TUO* (TUO_LEG_24_002,
verze B, účinnost od 1. 5. 2026). Podle tohoto článku se dokument na studenty vztahuje jen tehdy,
stanoví-li tak pravidla předmětu. **Pro tebe jsou tedy závazná pravidla níže.** Pravidla
akademické integrity a disciplinární řád platí vždy.

> **Stručně:** každý úkol má režim AI (🚫 / 🧑‍🏫 / 🤝 / 🤖). Kontrolní testy a obhajoby jsou bez AI.
> Použití AI přiznáváš v AI logu. Za kód odpovídáš ty a musíš ho umět vysvětlit a upravit bez AI.
> Numerické výsledky ověřuješ nezávisle na AI. Vše jde splnit s bezplatnými nástroji.

## Proč taková pravidla

Napsat kód je dnes levné, asistent ho napíše rychle a většinou dobře. Chyby, které zůstanou,
jsou ale tiché: numericky špatný, ale věrohodný výsledek, zastaralé API, testy, které nic netestují,
sebejistě chybné vysvětlení. Studie ukazují, že když AI **nahrazuje** procvičování, samostatné
dovednosti klesají; když AI **vysvětluje**, neklesají. Proto má kurz dvě fáze:

- **Týdny 1–6 – „mít to v hlavě“:** mentální model Pythonu, NumPy a čísel s plovoucí řádovou čárkou si musíš vybudovat sám/sama.
  AI smí nanejvýš vysvětlovat (tutor), doplňování kódu je vypnuté.
- **Týdny 7–13 a projekt – „ručit za výsledek“:** AI je plnohodnotný nástroj. Hodnotí se zadání
  (specifikace), ověření, měření výkonu a to, že výsledku rozumíš.

## 1. Režimy AI

Každý notebook má pod nadpisem odznak s režimem, úkoly ve cvičení ho mají u názvu.
**Úloha bez vlastního odznaku má režim svého týdne** (odznak notebooku, přehled níže); když chybí i ten, platí 🧑‍🏫. Úlohy „🔮 Odhadni, pak spusť“ jsou **vždy 🚫**.

| Odznak | Režim | Co smíš | Nastavení nástrojů |
|---|---|---|---|
| 🚫 | **bez AI** | Žádná AI. Kontrolní testy, ústní obhajoby, úlohy „odhadni, pak spusť“. | Doplňování vypnuté, chat zavřený. |
| 🧑‍🏫 | **AI jako tutor** | Ptát se na vysvětlení pojmů, chybových hlášek, tracebacků a **zadaného** kódu; žádat nápovědu; ptát se, co si přečíst. **Žádné generování kódu pro úkol** (ani „ukázka, která je vlastně řešením“). | Doplňování **vypnuté**; chat v režimu Study/Learning nebo s [tutorským promptem](tutor_prompt.md). |
| 🤝 | **AI s ověřením** | AI smí psát kód. Musíš (a) úlohu zadat (specifikace), (b) výsledek ověřit nezávisle na AI, (c) zapsat to do AI logu, (d) umět vysvětlit každý řádek. | Doplňování zapnuté; chat i agentní režim povolen. |
| 🤖 | **agentní práce** | Agent (Copilot agent mode, Copilot CLI, …) edituje soubory a spouští testy. Plán napřed, malé kroky, commit před každým krokem, **agent nikdy needituje testy**, AI log povinný. | Agentní režim zapnutý, v repozitáři `AGENTS.md`. |

**Režim podle týdnů:** T1 🧑‍🏫 · T2 🚫/🧑‍🏫 · T3 🧑‍🏫 · T4 🧑‍🏫 · T5 🚫/🧑‍🏫 · T6 🚫/🧑‍🏫 · T7 🤝 · T8 🤝 ·
T9 🤝 · T10 🤝→🤖 · T11 🤝 · T12 🤝 · T13 🤖.
**Hodnocené práce:** DU1–DU3 🧑‍🏫 · DU4–DU5 🤝 · projekt 🤖 · kontrolní testy a obhajoby 🚫.

## 2. Kontrolní testy a ústní obhajoby jsou vždy bez AI

Kontrolní test 1 (T5) a 2 (T7), ústní kontroly ve cvičení, obhajoba DU i obhajoba projektu probíhají
bez jakékoli AI. Generovat si pomocí AI podklady k testům během zkoušky je nepřípustné i podle
čl. 5 odst. 2 pravidel VŠB-TUO.

## 3. Transparentnost: AI log

Podle čl. 4 odst. 2 pravidel VŠB-TUO musíš použití AI přiznat včetně rozsahu.

- **DU1–DU3:** poslední markdownová buňka v `zadani.ipynb` s nadpisem **„Použití AI“**: 1–3 věty,
  na co ses tutora ptal/a.
- **DU4, DU5 a projekt:** soubor `AI_LOG.md` ve složce úkolu podle [šablony](AI_LOG_sablona.md):
  datum, nástroj/model, k čemu, klíčový prompt, co jsi převzal/a, upravil/a či odmítl/a, **jak jsi to ověřil/a**.
- **„Nepoužil/a jsem AI.“** je platný záznam.

**Přiznané a ověřené použití AI v povoleném režimu je v pořádku a není podvodem.**
Nepřiznané použití je porušením akademické integrity: pravidla VŠB-TUO označují převzetí výstupu AI
v doslovné nebo jen mírně upravené podobě a jeho vydávání za vlastní dílo za podvod (čl. 4 odst. 2).
AI nemůže být uvedena jako spoluautor (čl. 4 odst. 3).

## 4. Odpovědnost

Za odevzdaný kód odpovídáš ty, ne nástroj (čl. 4 odst. 1). Musíš rozumět každému řádku a umět ho
**bez AI** vysvětlit a upravit. Ve cvičeních vyučující namátkově zkouší 1–2 studenty (3 min),
každý obhajuje aspoň jeden DU a na konci projekt. Když kód nevysvětlíš nebo neupravíš, může být
hodnocení sníženo bez ohledu na to, zda kód funguje.

## 5. Ověřování

- Numerické výsledky ověřuješ **nezávisle na AI**: analytické řešení, řád konvergence, invarianty
  a zákony zachování, srovnání s referenční knihovnou, vyrobené řešení. Návod: [ověřovací checklist](overovaci_checklist.md).
- Od DU4 má notebook úkolu sekci **„Ověření“** s výčtem použitých kontrol a zdůvodněním, proč jsou nezávislé.
- AI **nesmí** upravovat, mazat ani přeskakovat testy ani povolovat tolerance, aby testy „prošly“.
  Testy k projektu píšeš ty (nebo je po AI přepíšeš a zdůvodníš orákulum).
- Otázka „Je to správně?“ je návodná. Ptej se „Najdi chybu“ nebo „Uveď tři způsoby, jak to může
  být numericky špatně“ a tvrzení si ověř. Víc v [taháku k AI](ai_tahak.md).

## 6. Ochrana dat

- Do AI nevkládej osobní údaje (své ani cizí), hesla, tokeny, klíče ani nezveřejněná výzkumná data
  či data třetích stran (čl. 4 odst. 4 pravidel VŠB-TUO). Data z kurzu jsou veřejná, ta vkládat smíš.
- U spotřebitelských verzí (ChatGPT, Claude, Gemini, Copilot Free) **vypni využití dat pro trénink**.
  Postup je v [nastavení AI](nastaveni_AI.md).
- Doporučené nástroje: GitHub Copilot Student a univerzitní Microsoft 365 Copilot Chat (účet VŠB).
- Hostovanou službu DeepSeek nepoužívej (varování NÚKIB).

## 7. Rovný přístup

Vše v kurzu lze splnit s bezplatnými nástroji (GitHub Copilot Student + jeden bezplatný chatovací
asistent). Placené nástroje při hodnocení nezvýhodňují. **Kdo nechce AI používat, nemusí:** každý
úkol s AI jde vyřešit i bez ní, jen pomaleji. Kdo nechce používat cloudové služby, může použít
lokální model (Ollama).

## 8. Vyučující

Vyučující nepoužívají AI k hodnocení tvých prací ani k opravě testů (čl. 5 odst. 4 pravidel VŠB-TUO).
Automatické testy (pytest) jsou deterministické programy, nejde o AI. Detektory „textu psaného AI“
se nepoužívají (jsou nespolehlivé).

## 9. Porušení pravidel

Porušením je zejména: použití AI v úloze 🚫, nechat si v režimu 🧑‍🏫 vygenerovat řešení,
nepřiznané použití AI, nechat agenta měnit testy nebo tolerance, odevzdat kód, který neumíš vysvětlit.
Důsledkem může být 0 bodů za danou práci, opakování obhajoby a v závažných případech postup podle
disciplinárního řádu. Když si nejsi jistý/á, zda je něco povolené, **zeptej se předem** a zapiš to do logu.

## 10. Časté otázky

**Smím v režimu 🧑‍🏫 vložit do chatu svůj kód s chybou?** Ano: požádej o vysvětlení chyby a nápovědu,
ne o opravený kód. Opravu napíšeš sám/sama.

**Smím v režimu 🧑‍🏫 používat doplňování kódu (šedý text v editoru)?** Ne. Doplňování je generování kódu.

**Smím si nechat od AI opravit češtinu v odpovědích v notebooku?** Ano (jazykové úpravy povoluje
i čl. 5 odst. 1 pravidel VŠB-TUO). Uveď to v logu jednou větou.

**Smím se v režimu 🤝 zeptat dvou různých modelů a vybrat lepší výsledek?** Ano, je to dobrá praxe.
Zapiš oba a uveď, proč jsi vybral/a jeden z nich.

**Agent navrhl změnit `rtol=1e-10` na `rtol=1e-3`, aby test prošel. Co teď?** Odmítni a zjisti
proč test selhává. Do logu zapiš „odmítnuto“ a důvod.

---

*Dokument se může během semestru upřesnit; platná verze je vždy v repozitáři kurzu
(`docs/pravidla_AI.md`). Změny vyučující oznámí v LMS.*
