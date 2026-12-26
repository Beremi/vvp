# Vědecké výpočty v Pythonu – tvoje notebooky

Tento soukromý repozitář `vvp-DU` je pro cvičení, domácí úkoly a projekt.
Kurz má 12 výukových bloků a týden obhajob. Termíny jsou v LMS.

## Začni tady

1. Vytvoř soukromý repozitář ze šablony a přidej vyučujícího `Beremi` jako collaborator.
2. Adresu repozitáře zapiš do LMS a otevři *Code → Codespaces → Create codespace*.
3. Příprava naklonuje materiály do `kurz/` a připraví jediné prostředí pro celý kurz,
   včetně FEniCSx a gmsh. V notebooku vyber **Python (vvp)**.
4. Projdi [nastavení AI](kurz/docs/nastaveni_AI.md) a [pravidla AI](kurz/docs/pravidla_AI.md).
   Pokud je školní server dostupný, začni s Haiku. Můžeš také použít agenta ve VS Code nebo připravenou variantu bez AI. Doplňování zapínej jen u 🤝/🤖.

Lokálně použij VS Code + Docker + Dev Containers → *Reopen in Container*.
Materiály v `kurz/` jsou jen ke čtení a při startu se aktualizují. Pracuj v kopiích:

```bash
test -e cviceni/Week_01 || cp -r kurz/Week_01 cviceni/
```

V editoru otevři `cviceni/Week_01/01_git_ai_python.ipynb` a potom `01_ukoly.ipynb`. První změnu přijmeš nebo odmítneš v `01_agent.ipynb`. Připrav si vlastní vstup předem. Porovnej očekávání se skutečným během a před commitem si prohlédni i `git diff --cached`.

## Kde pracuješ

```text
kurz/                    materiály vyučujícího (needituj)
cviceni/Week_XX/          tvoje kopie bloků
DU1/du1.ipynb …           domácí úkol: kód, kontroly, odpovědi, Použití AI
projekt/projekt.ipynb     projekt: model, výpočet, ověření, grafy a AI log
```

Po zadání DU si zkopíruj celou složku, například `test -e DU1 || cp -r kurz/Week_03/DU1 DU1`. DU řešíš v jediném notebooku `duN.ipynb`, případná data jsou vedle v `data/`.
Zadané názvy funkcí, signatury ani dodané kontroly a tolerance neměň. Vlastní ověření přidej do dalších buněk.
Projekt má [zadání](kurz/projekt/zadani.md), [témata](kurz/projekt/temata_navrh_1rocnik.md)
a [rubriku](kurz/projekt/rubrika.md); pomocný `.py` je volitelný.

## Pracovní postup

Průběžně spouštěj kontrolní buňky. Před odevzdáním dej **Restart & Run All**, přečti závěry,
vymaž uložené výstupy (*Clear All Outputs*) a ulož notebook. Pak commitni a pushni:

```bash
git status --short
git add -- DU1/du1.ipynb
git diff --cached
git commit -m "DU1: výpočet a ověření"
git push
```

Odevzdáním je poslední commit pushnutý před termínem, podrobnosti jsou v
[návodu k odevzdávání](kurz/docs/odevzdavani.md). Vyučující notebook znovu spustí a ověří další případy.

## Pravidla AI a hodnocení

Od první hodiny najdeš v každém bloku jednu úlohu 🤖. **V projektu může agent napsat 100 % kódu.** Ty stanovíš ověřitelný cíl, odvodíš očekávání, vysvětlíš každý převzatý krok a bez AI provedeš drobnou změnu. Vždy platí režim konkrétní úlohy.

- 🚫 bez AI: odhady, ústní kontroly a obhajoby.
- 🧑‍🏫 DU1–DU3: tutor vysvětluje, řešení píšeš sám/sama.
- 🤝 DU4–DU5: AI smí navrhnout kód; ty zadáš úlohu, ověříš a zapíšeš použití.
- 🤖 projekt a označené úlohy: plán → malý krok → kontrola v notebooku → diff → commit → AI log.

Záznam **Použití AI** vedeš přímo v notebooku; [šablona](kurz/docs/AI_LOG_sablona.md).
DU mají dohromady 50 bodů, projekt s obhajobou dalších 50. Potřebuješ aspoň 51 bodů a obhájený projekt.

## Prostředí

Python 3.12 a knihovny připravuje `.devcontainer/setup.sh` podle `kurz/requirements.txt`.
`vvp` se instaluje z `kurz/`; vše běží v Pythonu obrazu `dolfinx/lab:v0.10.0`.
Při změně prostředí spusť `bash .devcontainer/setup.sh`; nové knihovny přidávej jen po dohodě s vyučujícím.
Když nepracuješ, Codespace zastav. Před smazáním vždy commitni a pushni svoji práci.
