# Nastavení účtů a nástrojů AI (checklist k týdnu 1)

Projdi kroky 1–9 ještě **před prvním cvičením**, nebo nejpozději v něm. Ověření studentského statusu
na GitHubu může trvat až 72 hodin, proto začni co nejdřív.

> 🕰️ **Verze.** Stav k listopadu 2026. Nabídky, limity i názvy položek v menu se mění často.
> Položky označené **🔄** vyučující znovu ověří v lednu 2027. Když se něco liší, napiš do fóra v LMS.

Pravidla, *kdy* smíš AI použít, jsou v [pravidlech AI](pravidla_AI.md). Tady je jen *jak* ji nastavit.

## Doporučené nástroje

| Role | Hlavní volba | Záložní varianta |
|---|---|---|
| Asistent ve VS Code (doplňování, chat, agent) | **GitHub Copilot Student** (přes GitHub Education) | Copilot Free s vypnutým tréninkem, dokud ověření neproběhne |
| Chatovací tutor (vysvětlování) | **Microsoft 365 Copilot Chat** s účtem VŠB 🔄 | ChatGPT Free (Study Mode), Claude Free (Learning mode), Gemini (Google AI Plus pro studenty) |
| Agent v terminálu (od T10, volitelné) | **GitHub Copilot CLI** (součást Copilot Student) | Codex CLI s účtem ChatGPT Free, Antigravity CLI 🔄 |
| Maximální soukromí | lokální model přes Ollama (např. Qwen2.5-Coder-7B) na vlastním notebooku | – |

Nedoporučujeme: hostovaný DeepSeek (varování NÚKIB), Cursor ani Windsurf (studentské nabídky skončily
a oproti Copilotu nepřinášejí nic navíc). Nic v kurzu nevyžaduje placený nástroj.

## 1. GitHub účet a dvoufázové ověření (2FA)

1. Pokud účet nemáš, založ si ho na <https://github.com>. Jméno účtu (login) pošleš vyučujícímu.
2. Zapni **2FA**: *Settings → Password and authentication → Two-factor authentication*.
   Použij autentizační aplikaci nebo passkey. **Ulož si záchranné kódy (recovery codes)** mimo počítač.
   Bez 2FA studentskou nabídku nedostaneš.
3. V *Settings → Emails* přidej a ověř svůj školní e-mail `@vsb.cz`.

## 2. GitHub Education (studentský status)

1. Otevři <https://education.github.com> → *Get student benefits* (žádost o studentské výhody).
2. Jako školu vyber VŠB – Technickou univerzitu Ostrava. Jako doklad nahraj **ISIC s vyznačenou
   platností** nebo **potvrzení o studiu** ze studijního systému VŠB. Fotka musí být čitelná a dokument
   musí obsahovat datum.
3. Schválení a aktivace výhod trvá **až 72 hodin**. V roce 2026 byly registrace dočasně pozastavené 🔄;
   pokud to trvá déle, použij mezitím Copilot Free (krok 4).

## 3. GitHub Copilot Student ve VS Code / Codespaces

1. Po schválení zkontroluj <https://github.com/settings/copilot>: má tam být aktivní plán Copilot Student.
2. V Codespace (nebo ve VS Code s Dev Containers) jsou rozšíření GitHub Copilot a Copilot Chat
   předinstalovaná. Vlevo dole klikni na ikonu účtu a přihlas se GitHubem.
3. Otevři chat (*Ctrl+Alt+I*, nebo ikona chatu nahoře) a zeptej se třeba „Co dělá příkaz `git status`?“.
   Když odpoví, je to funkční.
4. Co plán obsahuje 🔄: neomezené doplňování kódu, chat, agentní režim, Copilot CLI a malý měsíční
   příděl „AI kreditů“ (dříve „prémiové požadavky“). Model se vybírá automaticky. Zbývající příděl uvidíš po
   kliknutí na ikonu Copilotu ve stavovém řádku. **Agent spotřebuje kreditů mnohem víc než chat.**

## 4. Záložní varianta: Copilot Free

Na <https://github.com/settings/copilot> zapni Copilot Free a **vypni využití svých dat pro
trénink a vylepšování produktu** (přepínače v sekci *Privacy* 🔄). Copilot Free má omezený počet
doplnění a požadavků na chat za měsíc. Copilot Student má trénink vypnutý už ve výchozím nastavení 🔄.

## 5. Chatovací tutor a soukromí

Vyber si **jednoho** asistenta na vysvětlování a nastav ho:

| Nástroj | Přihlášení | Režim pro výuku | Soukromí |
|---|---|---|---|
| Microsoft 365 Copilot Chat 🔄 | <https://m365.cloud.microsoft>, účet `osCislo@vsb.cz` | „Study and learn“ / tutorský prompt | ochrana dat organizace, netrénuje se na tvých datech |
| ChatGPT Free | osobní účet | **Study Mode** | *Settings → Data Controls → Improve the model for everyone* → **vypnout** |
| Claude Free (18+) | osobní účet | styl **Learning** | *Settings → Privacy → Help improve Claude* → **vypnout** |
| Gemini (18+) | osobní účet Google; studentský rok Google AI Plus je nutné **uplatnit do 31. 12. 2026** 🔄 | **Guided Learning** | *Activity / Keep Activity* → **vypnout** |

Pro režim 🧑‍🏫 vlož na začátek konverzace [tutorský prompt](tutor_prompt.md) (nebo ho ulož jako
instrukce projektu / vlastního asistenta). Pak se ptej.

**Nikdy do AI nevkládej:** osobní údaje (své ani cizí), hesla, tokeny, API klíče, obsah souboru `.env`,
nezveřejněná výzkumná data ani data třetích stran. Materiály kurzu jsou veřejné, ty vkládat smíš.

## 6. Doplňování kódu (inline suggestions): vypnuto do týdne 7

Šedý text, který Copilot navrhuje při psaní, je **generování kódu**. V režimech 🚫 a 🧑‍🏫 ho
nepoužíváš.

- V obou repozitářích (kurz i tvůj `vvp-DU`) je v `.vscode/settings.json` nastaveno
  `"editor.inlineSuggest.enabled": false`. Do týdne 7 to neměň.
- **Od týdne 7** ve svém repozitáři změň v `.vscode/settings.json` hodnotu na `true`, ulož a commitni.
  (Nastavení pracovního prostoru má přednost před uživatelským, proto nestačí přepnout jen
  uživatelské nastavení.)
- Rychlé dočasné vypnutí kdykoli: klikni na **ikonu Copilotu ve stavovém řádku** → vypnout doplňování
  (*Snooze* / *Disable completions*) 🔄.
- Před kontrolním testem nebo úlohou 🚫 zavři i panel chatu.

## 7. Chat: Ask vs. Agent

Dole v panelu Copilot Chat je přepínač režimu 🔄:

- **Ask** – jen odpovídá a nic nemění. To je režim pro 🧑‍🏫 (s tutorským promptem) i pro většinu otázek v 🤝.
- **Plan** (pokud je k dispozici) – navrhne postup a nic needituje. Dobrý první krok v 🤖.
- **Agent** – sám edituje soubory a spouští příkazy v terminálu. Jen v režimu 🤖 (a 🤝, pokud to zadání
  dovolí). Každý příkaz si před potvrzením přečti. **Před spuštěním agenta commitni.**

Copilot si automaticky čte `AGENTS.md` v kořeni repozitáře (pravidla pro AI v kurzu).
Do chatu přidáš kontext tlačítkem *Add Context* nebo napsáním `#` a názvu souboru.

## 8. Copilot CLI (od týdne 10, volitelné)

V Codespace je Copilot CLI předinstalovaný (instaluje ho `.devcontainer/setup.sh`). Pokud chybí,
nainstaluj ho příkazem `npm install -g @github/copilot`.

```bash
copilot          # spustí agenta v terminálu
/login           # první spuštění: přihlášení přes github.com (kód zadáš v prohlížeči)
/help            # nápověda
```

Automatický token Codespace na Copilot nestačí, proto se přihlas přes `/login` 🔄. CLI čerpá
stejný měsíční příděl jako agent ve VS Code. Alternativy jsou Codex CLI (přihlášení účtem ChatGPT
Free) a Antigravity CLI (týdenní limit) 🔄.

## 9. Codespaces: kvóta a úspora

- Ověření studenti mají **180 jádrohodin a 20 GB měsíčně** 🔄. To je **90 hodin** na 2jádrovém
  stroji, který kurz používá.
- Když nepracuješ, Codespace zastav: *github.com/codespaces → … → Stop codespace*. Automatické
  zastavení po nečinnosti nastavíš v *Settings → Codespaces → Default idle timeout* (doporučeno 30 min).
- Staré Codespaces smaž (zabírají úložiště). Tvoje práce je v gitu, ne v Codespace: **commituj a pushuj**.
- Když kvóta dojde: nainstaluj si VS Code, Docker a rozšíření *Dev Containers*, naklonuj svůj
  `vvp-DU` a zvol *Reopen in Container*. Prostředí bude stejné.

## Kontrolní seznam (zkopíruj si do cvičení 01, úloha 1.2)

- [ ] GitHub účet, 2FA zapnuté, záchranné kódy uložené, školní e-mail ověřený
- [ ] žádost o GitHub Education odeslaná / schválená
- [ ] Copilot Student aktivní (nebo Copilot Free s vypnutým tréninkem)
- [ ] chat ve VS Code odpovídá
- [ ] vybraný chatovací tutor, trénink vypnutý, tutorský prompt vyzkoušený
- [ ] doplňování kódu vypnuté (`editor.inlineSuggest.enabled: false`)
- [ ] vím, kde přepnout Ask / Agent
- [ ] soukromý repozitář `vvp-DU` ze šablony, vyučující přidán jako collaborator, Codespace běží
  (viz [odevzdávání](odevzdavani.md))
- [ ] vím, jak Codespace zastavit
