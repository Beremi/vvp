# První otevření kurzu ve VS Code

Cílem je spustit skript v pracovní kopii a ověřit jednu změnu. **Nic nekupuj.** Základní postup funguje i bez přístupu k agentovi. Pokud připojení zabere víc než pět minut, pokračuj připravenou variantou v [první dílně](../Week_01/README.md).

## 1. Kde pracuji?

1. Na GitHubu zapni dvoufázové ověřování a ulož si záchranné kódy mimo repozitář. Ze [šablony kurzu](https://github.com/Beremi/vvp-DU-template) vytvoř **soukromý** repozitář `vvp-DU`. Přidej vyučujícího `Beremi` jako spolupracovníka a zapiš adresu do LMS.
2. Vyber *Code → Codespaces → Create codespace*. Místně můžeš naklonovat stejný repozitář a ve VS Code s Dockerem a rozšířením Dev Containers zvolit *Reopen in Container*. Počkej na konec přípravy prostředí. Pro všechny bloky stačí jediný kontejner.
3. V *Exploreru* najdi `kurz/` s materiály, `cviceni/` pro svoje kopie a `AGENTS.md` s pravidly. V *Terminal → New Terminal* spusť následující příkazy z kořene `vvp-DU`. Třetí příkaz ponechá existující kopii beze změny.

```bash
pwd
git status -sb
test -e cviceni/Week_01 || cp -r kurz/Week_01 cviceni/
python3 --version
```

4. Ve VS Code otevři přes Ctrl+P `cviceni/Week_01/README.md` a vedle něj `u01.py`. V terminálu přejdi do složky skriptů a zkontroluj prostředí.

```bash
cd cviceni/Week_01
pwd
ls
python u01.py
python distance.py --help
```

   Ctrl+S uloží soubor. Šipka nahoru v terminálu vyvolá minulý příkaz. Po úpravě ho spusť znovu. K výkladu otevři `01_git_ai_python.ipynb`, vyber jádro **Python (vvp)** a ukázky spouštěj přes Shift+Enter. Vlastní práci dělej ve skriptech.
5. Otevři *Source Control* přes Ctrl+Shift+G. Písmeno U označuje nový nesledovaný soubor, M změnu sledovaného souboru. Kliknutím si prohlédneš změny. Ulož soubor. Před zásahem agenta potřebuješ uložený výchozí commit, postup je v dílně.

Pokud s příkazovou řádkou začínáš, projdi [první běh v terminálu](terminal.md).

## 2. Kterou cestou k agentovi?

Použij **jednu** z následujících možností. Každá končí stejnou kontrolou. U cvičení 🚫 měj zavřený chat i terminál s agentem a vypnuté doplňování. U 🧑‍🏫 používej pouze vysvětlení.

### A · Školní OpenCode, pokud vyučující otevřel server

Pro tuto cestu musí vyučující oznámit adresu v LMS a čas přístupu. Školní síť nebo VPN potřebuje počítač, na kterém běží agent. Vzdálený Codespace může být mimo školní síť i v učebně.

1. V terminálu kurzu zjisti `opencode --version`. Pro připravenou konfiguraci počítáme s klientem **1.19.6**. Standardní šablona ho sama neinstaluje. Pokud příkaz chybí nebo je připravená jiná verze, využij B nebo C a řekni to vyučujícímu.
2. Otevři v prohlížeči adresu z LMS přes HTTPS. Přihlas se univerzitním účtem, ověř předmět a na stránce **Přehled** vytvoř vlastní klíč. Jde o osobní klíč ke školnímu serveru. Nesdílej jej s kolegou ani s agentem.
3. Na stejném serveru otevři **Návod** (`/navod`). Příkazy pro uložení klíče a stažení nastavení spouštěj v terminálu **uvnitř kontejneru**. Klíč vlož teprve do skryté výzvy. Nastavení čte `~/.vvp-token` a pochází z `/opencode.json`. Oba soubory patří mimo repozitář. Pokud už máš v kontejneru vlastní nastavení OpenCode, nepřepisuj jej a použij B nebo C.
4. V druhém terminálu v kořeni `vvp-DU` spusť `opencode`. Začni s **Haiku**. Rozpočet a podmínku odemčení modelů Sonnet a Opus najdeš na přehledu. Další model použij až tehdy, když umíš ukázat, v čem předchozí návrh selhal. Na každé nové zadání otevři novou konverzaci přes `/new`. Model zkontroluješ v `/models`.
5. U školního nastavení smí agent upravovat soubory rovnou. U příkazů, které vyžadují souhlas, přečti cestu a účinek a povol pouze jednotlivý příkaz. První plán nemá nic měnit. Po každé úpravě zkontroluj i nové soubory. Pokud hrozí únik klíče, okamžitě ho na přehledu zruš a informuj vyučujícího.

Obsah dotazů prochází přes školní server k poskytovateli Anthropic. Neposílej osobní ani neveřejné údaje. Při nedostupnosti služby, po skončení cvičení nebo vyčerpání limitu pokračuj v editoru a terminálu. Po přestavbě kontejneru může být potřeba zopakovat nastavení.

### B · Agent přímo ve VS Code

1. Pokud máš dostupný Copilot, přihlas se v editoru. V [nastavení účtu](https://github.com/settings/copilot) vypni využití vlastního obsahu k trénování a zkušební modely. Pokud to nedokážeš ověřit, použij C. [GitHub Education](https://github.com/settings/education/benefits) je volitelný.
2. V panelu chatu zvol pro vysvětlení `tutor` ze šablony nebo vlož [tutorský pokyn](tutor_prompt.md). Pro 🤝 můžeš převzít návrh z chatu. Pro 🤖 zvol [agenta ve VS Code](https://code.visualstudio.com/docs/agents/overview), který pracuje v aktuálním kontejneru. Nech ruční schvalování, vypni automatické přijímání příkazů a nepovoluj trvalý přístup.
3. Předávej jen potřebnou část zadání bez jména, cest k osobním souborům a dlouhých výstupů. Zkontroluj, jaký soubor agent otevírá. V 🤖 povol úpravu jediné funkce ve skriptu a vždy si přečti rozdíl v Gitu.
4. Doplňování kódu je v šabloně vypnuté. Pokud ho během 🤝 nebo 🤖 zapneš, po práci ho zase vypni. Při práci v jiné aplikaci zkontroluj doplňování také tam.

### C · Připravený návrh bez účtu u AI

V první dílně si zapiš odhad a potom spusť `python draft.py`. V dalších blocích hledej „Varianta bez agenta“ nebo připravený příklad v hlavním notebooku. Sepiš postup, posuď nabídnutý návrh, potřebnou změnu proveď ve své kopii a ověř ji stejnými kontrolami. Zapiš „Práce bez AI, posoudil/a jsem připravený návrh.“ Do `projekt/zapis.md` patří i při práci bez AI obě zdůvodněná rozhodnutí.

## 3. První zkouška připojení a pravidel

Použij ji jen v 🤖. Před prvním během i po něm porovnej `git status --short` a `git diff`.

> Přečti jen pravidla v AGENTS.md a zadání funkce distance_m v cviceni/Week_01/README.md (úloha 4, soubor distance.py). Popiš ve dvou větách, co smíš změnit a kdy musíš zastavit. Zatím nic neměň, nespouštěj příkazy a nepiš řešení.

Podařilo se, pokud znáš povolenou funkci, víš, které části musí zůstat stejné, a nepřibyla žádná změna. Odpověď zkontroluj podle zadání. Pak pokračuj v dílně. Výstupem cvičení je ověřená změna a rozhodnutí o ní.

## 4. Až něco selže

| Příznak | První krok |
|---|---|
| Jádro nezná knihovnu | Porovnej `sys.executable` s interpretem v kontejneru a zkontroluj jádro. |
| Python nenajde skript nebo data | Přes `pwd` a `ls` ověř pracovní složku a jméno souboru. Spouštěj ze složky s daným zadáním. |
| Agent mění originál nebo kontrolu | Zastav ho, prohlédni změny a odděl své úpravy. Vrať pouze nepovolený zásah. |
| V Gitu nevidíš soubor | Zkontroluj složku, stav U, `git diff --cached` a zda soubor neleží v ignorovaném `tmp/` nebo `kurz/`. |
| Server odmítá dotaz | Ověř v přehledu čas, síť, model, stav klíče a limit. Klíč při diagnostice nevypisuj. |
| Končí kvóta Codespaces | Ověř push na GitHubu, Codespace zastav a pokračuj ve stejném kontejneru lokálně. |

Než zavřeš počítač, zkontroluj [odevzdání](odevzdavani.md) a zastav nepoužívaný Codespace.
