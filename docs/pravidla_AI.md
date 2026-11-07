# Pravidla používání AI v předmětu Vědecké výpočty v Pythonu (LS 2026/27)

Tento předmět stanovuje pravidla pro používání nástrojů umělé inteligence (AI) ve smyslu
čl. 2 odst. 3 dokumentu *Pravidla a doporučení pro využívání AI na VŠB-TUO* (TUO_LEG_24_002,
verze B, účinnost od 1. 5. 2026). Podle tohoto článku se dokument na studenty vztahuje jen tehdy,
stanoví-li tak pravidla předmětu. **Pro tebe jsou tedy závazná pravidla níže.** Pravidla
akademické integrity a disciplinární řád platí vždy.

> **Stručně:** ve výkladu a ve společných cvičeních se AI smíš kdykoli ptát na vysvětlení.
> Každá úloha, DU, kontrolní test a obhajoba má režim AI (🚫 / 🧑‍🏫 / 🤝 / 🤖) a ten platí.
> Kontrolní testy a obhajoby jsou bez AI. Použití AI přiznáváš. Za kód odpovídáš ty a musíš ho
> umět vysvětlit a upravit bez AI. Vše jde splnit s bezplatným GitHub Copilot Free.

## Proč taková pravidla

Napsat kód je dnes levné, asistent ho napíše rychle a většinou dobře. Chyby, které zůstanou,
jsou ale tiché: numericky špatný, ale věrohodný výsledek, zastaralé API, testy, které nic netestují,
sebejistě chybné vysvětlení. Studie ukazují, že když AI **nahrazuje** procvičování, samostatné
dovednosti klesají; když AI **vysvětluje**, neklesají. Proto kurz rozlišuje dvě vrstvy:
AI jako vysvětlovač je vítaná vždy, generování kódu jen tam, kde to úloha dovolí a kde výsledek
umíš nezávisle ověřit.

## 1. Dvě vrstvy

1. **Výklad a společná cvičení (hlavní notebook bloku, cvičení ✏️): AI je vždy dovolená jako vysvětlovač.**
   Kdykoli se můžeš Copilota (nebo jiného asistenta) zeptat, co dělá buňka, co znamená chyba nebo pojem.
   Vyučující ve výkladu běžně předvádí živé ukázky s Copilotem (💬). Jediná rada: ptej se na vysvětlení,
   výsledky si ověř, a raději jeden dobře položený dotaz než deset rychlých.
2. **Úlohy, DU, kontrolní testy a obhajoby: každá položka má režim.** Je vyznačený jedním emoji
   v nadpisu úlohy nebo v hlavičce DU.

## 2. Režimy AI u úloh

| Emoji | Režim | Co smíš | Nastavení Copilotu |
|---|---|---|---|
| 🚫 | **bez AI** | Žádnou AI. Úlohy „odhadni, pak spusť“, kontrolní testy, obhajoby, jedna základní úloha v každém bloku. | Doplňování vypnuté, chat zavřený. |
| 🧑‍🏫 | **AI jako tutor** | Ptát se na vysvětlení pojmů, chybových hlášek, tracebacků a **zadaného** kódu; žádat nápovědu a co si přečíst. **Žádné generování kódu pro úlohu** (ani „ukázka, která je vlastně řešením“). | Doplňování vypnuté; v Chatu vlastní agent **`tutor`** (jen čte, vysvětluje, neřeší), nebo libovolný chat s [tutorským promptem](tutor_prompt.md). |
| 🤝 | **AI s ověřením** | AI smí psát kód. Musíš (a) úlohu zadat (Kontext · Úkol · Omezení · Ověření), (b) výsledek ověřit nezávisle na AI, (c) použití zapsat (§6), (d) umět vysvětlit každý řádek. | Doplňování smíš zapnout; Chat → *Ask* nebo inline chat (`Ctrl+I`); *Agent* jen tehdy, když to úloha říká. |
| 🤖 | **agentní práce** | Agent (Copilot *Agent*, u notebooků Session Target *Local*, nebo Copilot CLI) edituje soubory a spouští testy. Postup: `AGENTS.md` → plán → jeden malý krok → `uv run pytest -q` → přečíst `git diff` → commit. **Agent nikdy needituje testy ani tolerance.** `AI_LOG.md` je povinný. | Agent; Permissions *Manual*; nová konverzace pro každý úkol. |

- Každá úloha má svůj režim. Kdyby přesto někde chyběl, platí 🧑‍🏫.
- Úlohy „Odhadni, pak spusť“ jsou **vždy 🚫**.
- **Hodnocené práce:** DU1–DU3 🧑‍🏫 · DU4–DU5 🤝 · projekt 🤖 · kontrolní testy a obhajoby 🚫.

**Režimy úloh podle bloků**

| Blok | Téma | Režimy úloh |
|---|---|---|
| 01–06 | Git, AI a první Python; jádro Pythonu; iterace a ověřování; funkce a třídy; NumPy I a II | 🚫, 🧑‍🏫 |
| 07–09 | grafy; SciPy I; řídké matice a FFT | 🚫, 🤝 |
| 10–11 | testy, balíčky a agent; výkon a paralelismus | 🚫, 🤝, 🤖 |
| 12–13 | projektové týdny | 🤖 (projekt), 🚫 (obhajoba) |

## 3. Doplňování kódu (šedý text v editoru)

Doplňování kódu je generování kódu. V obou repozitářích (kurz i tvůj `vvp-DU`) je proto ve výchozím
stavu **vypnuté** (`"editor.inlineSuggest.enabled": false` v `.vscode/settings.json`).
Zapínáš ho ikonou Copilotu ve stavovém řádku **jen u úloh 🤝 a 🤖** a po úloze ho zase vypneš.
Důvody: (1) v úlohách 🚫 a 🧑‍🏫 je generovaný kód zakázaný, (2) Copilot Free má 2 000 doplnění
měsíčně, společných pro všechny tvoje předměty.

## 4. Copilot Free jako společné prostředí

Kurz počítá s **GitHub Copilot Free** pro všechny: model *Auto*, měsíční příděl kreditů, který se
obnovuje 1. dne v měsíci, a 2 000 doplnění kódu. Každá úloha s AI se do Free vejde, pokud dodržíš
**rozpočet ≈ 15 kreditů týdně** na práci pro kurz (v agentních týdnech jedna krátká relace agenta,
≈ 15–30 kreditů podle délky). Copilot Student (GitHub Education) dává víc
rezervy, ale není nutný. Nastavení, rozpočet, návyky a co dělat, když kredity dojdou:
[nastavení AI](nastaveni_AI.md).

## 5. Kontrolní testy a ústní obhajoby jsou vždy bez AI

Kontrolní test 1 (blok 05) a 2 (blok 07), namátkové ústní kontroly, obhajoba DU i obhajoba projektu
probíhají bez jakékoli AI. Generovat si pomocí AI podklady k testům během zkoušky je nepřípustné
i podle čl. 5 odst. 2 pravidel VŠB-TUO.

## 6. Transparentnost: záznam o použití AI

Podle čl. 4 odst. 2 pravidel VŠB-TUO musíš použití AI přiznat včetně rozsahu.

- **Úlohy 🤝 a 🤖 na cvičení:** jeden řádek v markdownové buňce úlohy:
  `Použití AI: <nástroj/model> · <k čemu> · <převzato/upraveno/odmítnuto> · <jak ověřeno>`, nebo `Použití AI: ne`.
  U úloh 🤖 navíc `AI_LOG.md` ve složce úlohy (plán, co jsi odmítl/a, jak ověřeno, model a cena).
- **DU1–DU3:** poslední markdownová buňka v `zadani.ipynb` s nadpisem **„Použití AI“**: 1–3 věty,
  na co ses tutora ptal/a.
- **DU4, DU5 a projekt:** soubor `AI_LOG.md` ve složce úkolu podle [šablony](AI_LOG_sablona.md):
  datum, nástroj/model, k čemu, klíčový prompt, co jsi převzal/a, upravil/a či odmítl/a, **jak jsi to ověřil/a**,
  a tři řádky „co jsem se naučil/a“.
- Zapisuj model, který Copilot ukáže po najetí myší na odpověď (*Auto* vybírá model pokaždé jinak).
- **„Nepoužil/a jsem AI.“** je platný záznam.

**Přiznané a ověřené použití AI v povoleném režimu je v pořádku a není podvodem.**
Nepřiznané použití je porušením akademické integrity: pravidla VŠB-TUO označují převzetí výstupu AI
v doslovné nebo jen mírně upravené podobě a jeho vydávání za vlastní dílo za podvod (čl. 4 odst. 2).
AI nemůže být uvedena jako spoluautor (čl. 4 odst. 3).

## 7. Odpovědnost a ústní kontroly

Za odevzdaný kód odpovídáš ty, ne nástroj (čl. 4 odst. 1). Musíš rozumět každému řádku a umět ho
**bez AI** vysvětlit a upravit. Proto:

- v každém bloku vyučující během samostatné práce namátkově zkouší 2 studenty (3 min),
- každý obhajuje aspoň jeden DU (5 min, bloky 05–11, termín oznámen týden předem),
- projekt obhajuješ ústně (8 min) v 13. týdnu nebo ve zkouškovém období.

Když kód nevysvětlíš nebo neupravíš, může být hodnocení sníženo bez ohledu na to, zda kód funguje.

## 8. Ověřování

- Numerické výsledky ověřuješ **nezávisle na AI**: analytické řešení, řád konvergence, invarianty
  a zákony zachování, srovnání s referenční knihovnou, vyrobené řešení. Návod: [ověřovací checklist](overovaci_checklist.md).
- Od DU4 má notebook úkolu sekci **„Ověření“** s výčtem použitých kontrol a zdůvodněním, proč jsou nezávislé.
- AI **nesmí** upravovat, mazat ani přeskakovat testy ani povolovat tolerance, aby testy „prošly“.
  Testy k projektu píšeš ty (nebo je po AI přepíšeš a zdůvodníš orákulum).
- Otázka „Je to správně?“ je návodná. Ptej se „Najdi chybu“ nebo „Uveď tři způsoby, jak to může
  být numericky špatně“ a tvrzení si ověř. Víc v [taháku k AI](ai_tahak.md).

## 9. Ochrana dat

- Do AI nevkládej osobní údaje (své ani cizí), hesla, tokeny, klíče ani nezveřejněná výzkumná data
  či data třetích stran (čl. 4 odst. 4 pravidel VŠB-TUO). Data z kurzu jsou veřejná, ta vkládat smíš.
- Copilot Free ve výchozím stavu používá tvoje interakce k tréninku modelů. **Vypni to** (a vypni i
  zkušební modely), postup je v [nastavení AI](nastaveni_AI.md), krok 2. Totéž udělej u každého
  dalšího chatu, který používáš (ChatGPT, Claude, Gemini).
- Hostovanou službu DeepSeek nepoužívej (varování NÚKIB).

## 10. Rovný přístup

Vše v kurzu lze splnit s **GitHub Copilot Free**; placené nástroje při hodnocení nezvýhodňují.
Když ti kredity dojdou, máš záložní možnosti ([nastavení AI](nastaveni_AI.md), §„Když dojdou kredity“).
**Kdo nechce AI používat, nemusí:** každou úlohu s AI jde vyřešit i bez ní, jen pomaleji.
Kdo nechce používat cloudové služby, může použít lokální model.

## 11. Vyučující

Vyučující nepoužívají AI k hodnocení tvých prací ani k opravě testů (čl. 5 odst. 4 pravidel VŠB-TUO).
Automatické testy (pytest) jsou deterministické programy, nejde o AI. Detektory „textu psaného AI“
se nepoužívají (jsou nespolehlivé).

## 12. Porušení pravidel

Porušením je zejména: použití AI v úloze 🚫, nechat si v režimu 🧑‍🏫 vygenerovat řešení,
nepřiznané použití AI, nechat agenta měnit testy nebo tolerance, odevzdat kód, který neumíš vysvětlit.
Důsledkem může být 0 bodů za danou práci, opakování obhajoby a v závažných případech postup podle
disciplinárního řádu. Když si nejsi jistý/á, zda je něco povolené, **zeptej se předem** a zapiš to.

## 13. Časté otázky

**Smím se Copilota ptát během výkladu, i když blok má jen úlohy 🚫 a 🧑‍🏫?** Ano. Režim platí pro
úlohy, ne pro výklad. Ve výkladu a ve cvičeních ✏️ se smíš ptát kdykoli.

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

**Agent navrhl změnit `rtol=1e-10` na `rtol=1e-3`, aby test prošel. Co teď?** Odmítni a zjisti,
proč test selhává. Do logu zapiš „odmítnuto“ a důvod.

---

*Dokument se může během semestru upřesnit; platná verze je vždy v repozitáři kurzu
(`docs/pravidla_AI.md`). Změny vyučující oznámí v LMS.*
