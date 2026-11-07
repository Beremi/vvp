# Nastavení Copilotu a prostředí (checklist k bloku 01)

Kurz používá jedno AI prostředí pro všechny: **GitHub Copilot Free** ve VS Code (v Codespace nebo
lokálně v Dev Containeru). Každá úloha s AI je navržená tak, aby se do Copilot Free vešla.
Copilot Student (GitHub Education) dává víc rezervy, ale není nutný.

Kroky 1–8 projdi **v bloku 01** (nebo dřív), nejpozději do bloku 03, kdy se zadává DU1.
Pravidla, *kdy* smíš AI použít, jsou v [pravidlech AI](pravidla_AI.md). Tady je jen *jak* ji nastavit.

> **Stav k listopadu 2026.** Nabídky, limity i názvy položek v menu se mění často. Údaje označené
> *(ověří se v lednu)* vyučující před semestrem zkontroluje. Když se něco liší, napiš do fóra v LMS.
> Názvy v rozhraní odpovídají VS Code 1.120 a novějšímu.

## 1. Co dostaneš: Copilot Free a Copilot Student

| | **Copilot Free** | **Copilot Student** (GitHub Education) |
|---|---|---|
| Cena, kdo | 0 Kč, každý osobní účet GitHub | 0 Kč, ověření studenti; nárok se ověřuje průběžně |
| Doplňování kódu | 2 000 měsíčně | neomezené |
| Chat a agent | měsíční příděl kreditů, jehož velikost GitHub nezveřejňuje | 200 kreditů měsíčně *(ověří se v lednu)* |
| Model | jen *Auto* (Copilot vybírá sám) | jen *Auto* |
| Ask, Agent, Plan, vlastní agenti, `AGENTS.md`, Copilot CLI | ano | ano |
| Trénink na tvých datech | **zapnutý, musíš ho vypnout** (krok 2) | nepoužívá se |
| Kvóta Codespaces (podle účtu) | 120 jádrohodin + 15 GB = 60 h na 2 jádrech | 180 jádrohodin + 20 GB (GitHub Pro v rámci Education) |
| Aktivace | okamžitě | ověření a aktivace trvají i několik dní |

**Co je dobré vědět:**

- Příděl kreditů i doplnění se obnovuje **1. dne v měsíci v 00:00 UTC** (v Česku 1:00, v létě 2:00);
  nevyčerpané kredity se nepřevádějí.
- Na Free si kredity **nedokoupíš**. Když dojdou, chat i agent se zastaví až do 1. dne dalšího měsíce;
  doplňování funguje dál, dokud zbývá z 2 000.
- Účtuje se podle délky textu, který model čte a píše: krátký dotaz v *Ask* stojí zhruba 0,3–3 kredity,
  jedna relace agenta ≈ 15–30 kreditů podle délky *(odhad; u levného modelu méně, s velkým kontextem víc)*. Dlouhá konverzace a velké přílohy stojí víc.

## 2. Nastavení krok za krokem

1. **Účet GitHub.** Pokud ho nemáš, založ si ho na <https://github.com>. V *Settings → Emails* přidej
   a ověř školní e-mail `@vsb.cz`. Zapni **dvoufázové ověření (2FA)**: *Settings → Password and
   authentication*. Použij autentizační aplikaci nebo passkey a **ulož si záchranné kódy** mimo počítač.
2. **Soukromí v Copilotu.** github.com → avatar → **Copilot settings**:
   - „Allow GitHub to use my data for AI model training“ → **Disabled**;
   - volitelně „Suggestions matching public code“ → **Block**;
   - *Settings → AI controls* → „Evaluation models in Copilot auto model selection“ → **Disabled**.
   Když přepínač nenajdeš, ukáže ho vyučující v bloku 01.
3. **GitHub Education (doporučeno).** Na <https://github.com/settings/education/benefits> požádej
   o studentské výhody (škola VŠB – Technická univerzita Ostrava, doklad ISIC s platností nebo potvrzení
   o studiu). Po schválení aktivuj **Copilot Student**. Do té doby jsi na Free.
   **Pokud se ti nabízejí jen placené varianty, nic nekupuj** a počkej.
4. **Codespace.** Ve svém repozitáři `vvp-DU` (viz [odevzdávání](odevzdavani.md)) otevři
   *Code → Codespaces → Create codespace* (stroj „2-core“, tj. 2 vCPU). Příprava nainstaluje Python, Jupyter a Copilot Chat.
5. **Přihlášení do Copilotu.** V Codespace najeď na **ikonu Copilotu ve stavovém řádku** →
   *Use AI Features* / přihlásit se GitHubem. Bez plánu tě to zapíše do **Copilot Free**.
6. **Chat.** Otevři Chat (`Ctrl+Alt+I`) → **New Chat** (+). Ve vstupním poli chatu zvol:
   - **Session Target:** *Local* (umí pracovat s notebooky), případně *Copilot*;
   - **Agent:** *Ask* (jen odpovídá), *Plan* (navrhne postup), *Agent* (edituje a spouští), nebo vlastní agent **`tutor`**;
   - **Model:** *Auto* (jediná možnost);
   - **Permissions:** *Manual* (výchozí; příkazy agenta v terminálu schvaluješ ty).
7. **Doplňování kódu** je v repozitářích kurzu ve výchozím stavu **vypnuté**
   (`"editor.inlineSuggest.enabled": false` v `.vscode/settings.json`). Zapínáš ho jen u úloh 🤝/🤖:
   ikona Copilotu ve stavovém řádku → zapnout doplňování; po úloze ho stejně vypni.
8. **Copilot CLI (volitelné, od bloku 10).** V Codespace je předinstalovaný; jinak
   `npm install -g @github/copilot` (Node ≥ 22). Spusť `copilot` a přihlas se příkazem `/login`.
   Automatický token Codespace na Copilot nestačí; kdyby se CLI přihlásilo špatně, spusť ho po
   `unset GITHUB_TOKEN` *(ověří se v lednu)*. CLI čerpá stejné kredity jako chat.

## 3. Kontrola za 5 minut

Uděláš ji v bloku 01 (stojí asi 1–3 kredity). Zapiš si model a cenu z kroku 4 do úlohy 1 v `01_ukoly.ipynb`.

| Krok | Co uděláš | Je to v pořádku, když |
|---|---|---|
| 1 (30 s) | Najeď na ikonu Copilotu ve stavovém řádku → přehled stavu (*status dashboard*). | Jsi přihlášen/a, plán je *Free* nebo *Student* a vidíš procento využití. |
| 2 (60 s) | Dočasně zapni doplňování. V `tmp/kontrola.py` napiš `def trapezoid_rule(f, a, b, n):` a Enter. Pak doplňování zase vypni. | Objeví se šedý návrh kódu. |
| 3 (90 s) | Chat → *Ask* → *Auto*: „Podle instrukcí tohoto repozitáře: na jakou verzi NumPy mám cílit a co je zakázané s testy?“ | Odpověď vychází z `AGENTS.md` (uvidíš ho mezi odkazy). V nabídce agentů je i `tutor`. |
| 4 (30 s) | Najeď myší na odpověď. | Vidíš název modelu a cenu v kreditech; obojí si zapiš. |
| 5 (60 s) | V novém notebooku `tmp/kontrola.ipynb` napiš buňku `s = 0` / `for i in range(10): s += i * i`, dej do ní kurzor, `Ctrl+I`: „Přepiš bez cyklu“ → *Accept and Run*. | Inline chat funguje a buňka běží v jádru **Python (vvp .venv)**. |
| 6 (30 s) | Otevři na github.com *Copilot settings*. | Trénink na tvých datech je *Disabled*. |

Když selže krok 1, máš ve VS Code nejspíš přihlášený jiný účet GitHub (menu *Accounts* → odhlásit
a přihlásit) nebo máš Copilot přidělený organizací.

## 4. Rozpočet a návyky

**Na práci pro kurz počítej v běžném týdnu s nejvýš ≈ 15 kredity**, tj. ≤ 6 dotazů v *Ask*
nebo v inline chatu. V agentních týdnech (blok 10, blok 11, projektové týdny 12 a 13) jedna krátká relace agenta (≤ 15 kroků, nejdřív plán), která stojí ≈ 15–30 kreditů podle délky – drž ji krátkou,
a ≤ 2 dotazy v *Ask*. Repozitáře kurzu mají
v `.vscode/settings.json` limit `"chat.agent.maxRequests": 15`: po 15 krocích se agent zastaví a zeptá,
jestli pokračovat *(ověří se v lednu)*. Je to signál relaci ukončit a dokončit práci ručně. Každá úloha s AI v kurzu
uvádí, kolik zhruba stojí, a součet za blok se do rozpočtu vejde. Zbytek přídělu ti zůstane na jiné předměty.

Osm návyků, které šetří kredity (podrobně v [taháku](ai_tahak.md), §0):

1. *Ask* před *Agent*, *Plan* před *Agent*.
2. Jeden dobře zadaný prompt s podmínkou, kdy je hotovo („hotovo je, když projde `uv run pytest -q`; testy neměň“).
3. Malý kontext: přilož jeden soubor nebo výběr, nikdy `#codebase`; vymaž výstupy notebooku; zavři nepotřebné karty.
4. Nová konverzace pro každý úkol.
5. Ověřuj lokálně (testy, Restart & Run All, graf), ne dalšími prompty; do chatu vkládej jen podstatné řádky chyby.
6. Na lokální úpravy používej inline chat (`Ctrl+I`), je levnější než konverzace v Chatu.
7. Najeď na odpověď a podívej se, kolik stála; jednou týdně zkontroluj přehled stavu.
8. `AGENTS.md` drž krátký: posílá se s každým dotazem.

## 5. Když dojdou kredity

| Možnost | Na co | Poznámka |
|---|---|---|
| Počkat na 1. den v měsíci (00:00 UTC) | na vše | Doplňování se zastaví, jen když dojde i 2 000 doplnění. |
| Požádat o Copilot Student | na vše | Aktivace trvá několik dní; proto o něj požádej hned v bloku 01. |
| Prohlížečový chat (Microsoft 365 Copilot Chat s účtem VŠB *(ověří se v lednu)*, ChatGPT, Claude, Gemini zdarma) | 🧑‍🏫 a 🤝: vysvětlení, nápověda, kód přes kopírování | Vypni trénink na svých datech; pro 🧑‍🏫 vlož [tutorský prompt](tutor_prompt.md). |
| Vlastní model nebo klíč (*Chat: Manage Language Models*, Session Target *Local*) | chat a agent (bez doplňování) | Funguje i bez plánu Copilot. Lokální model (rozšíření Ollama) potřebuje počítač s ≥ 16 GB RAM, v Codespace nepoběží. |
| Práce ve dvojici se spolužákem | úlohy na cvičení | Jeden řídí, druhý ověřuje; oba zapíšou použití AI. |
| Bez AI | na vše | Každou úlohu s AI jde vyřešit i bez ní. |

Copilot Pro za 10 $ měsíčně kurz nikdy nevyžaduje.

## 6. Ochrana dat

**Nikdy do AI nevkládej:** osobní údaje (své ani cizí), hesla, tokeny, API klíče, obsah souboru `.env`,
nezveřejněná výzkumná data ani data třetích stran. Materiály kurzu jsou veřejné, ty vkládat smíš.
U každého dalšího chatu, který používáš, vypni využití dat pro trénink (ChatGPT: *Settings → Data
Controls*; Claude: *Settings → Privacy*; Gemini: *Activity*).

## 7. Codespaces: kvóta a úspora

- Účet GitHub Free má **120 jádrohodin a 15 GB měsíčně** (60 h na 2jádrovém stroji, který kurz používá),
  ověření studenti s GitHub Pro 180 jádrohodin a 20 GB.
- Když nepracuješ, Codespace zastav: *github.com/codespaces → … → Stop codespace*. Automatické
  zastavení nastavíš v *Settings → Codespaces → Default idle timeout* (doporučeno 30 min).
- Staré Codespaces smaž (zabírají úložiště). Tvoje práce je v gitu, ne v Codespace: **commituj a pushuj**.
- Když kvóta dojde: nainstaluj si VS Code, Docker a rozšíření *Dev Containers*, naklonuj svůj
  `vvp-DU` a zvol *Reopen in Container*. Prostředí bude stejné.

## Kontrolní seznam (zkopíruj si do úlohy 1 v `01_ukoly.ipynb`)

- [ ] účet GitHub, 2FA zapnuté, záchranné kódy uložené, školní e-mail ověřený
- [ ] trénink na mých datech vypnutý, zkušební modely vypnuté
- [ ] žádost o GitHub Education odeslaná (nebo vím, proč ne)
- [ ] Copilot přihlášený, přehled stavu ukazuje plán *Free* nebo *Student*
- [ ] doplňování kódu vypnuté; vím, kde ho zapnout a vypnout
- [ ] v Chatu umím přepnout *Ask* / *Agent* / `tutor` a vidím model *Auto*
- [ ] kontrola za 5 minut hotová; model a cena jednoho dotazu zapsané
- [ ] soukromý repozitář `vvp-DU` ze šablony, vyučující přidán jako collaborator, Codespace běží
  (viz [odevzdávání](odevzdavani.md))
- [ ] vím, jak Codespace zastavit
