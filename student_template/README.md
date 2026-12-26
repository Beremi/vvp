# Vědecké výpočty v Pythonu – pracovní repozitář

Tento soukromý repozitář `vvp-DU` je pro cvičení, domácí úkoly a projekt.
Kurz má 12 výukových bloků a týden obhajob. Termíny jsou v LMS.

## Začni tady

1. Vytvoř soukromý repozitář ze šablony a přidej vyučujícího `Beremi` jako collaborator.
2. Adresu repozitáře zapiš do LMS a otevři *Code → Codespaces → Create codespace*.
3. Příprava naklonuje materiály do `kurz/` a připraví jediné prostředí pro celý kurz,
   včetně FEniCSx a gmsh. Pro výklad v Jupyteru vyber **Python (vvp)**.
4. Projdi [nastavení AI](kurz/docs/nastaveni_AI.md) a [pravidla AI](kurz/docs/pravidla_AI.md).
   Pokud je školní server dostupný, začni s Haiku. Můžeš také použít agenta ve VS Code nebo připravenou variantu bez AI. Doplňování zapínej jen u 🤝/🤖.

Lokálně použij VS Code + Docker + Dev Containers → *Reopen in Container*.
Materiály v `kurz/` jsou jen ke čtení a při startu se aktualizují. Pracuj v kopiích:

```bash
test -e cviceni/Week_01 || cp -r kurz/Week_01 cviceni/
```

V editoru otevři `cviceni/Week_01/01_git_ai_python.ipynb` jen pro výklad. Zadání je v `cviceni/Week_01/README.md`. V terminálu přejdi přes `cd cviceni/Week_01` do kopie a spusť `python u01.py`. V dílně upravíš `distance.py`, vyzkoušíš `python distance.py 36 5` a spustíš `python check.py`. Připrav si vlastní vstup předem. Porovnej očekávání se skutečným během a před commitem si prohlédni i `git diff --cached`.

[První běh v terminálu](kurz/docs/terminal.md) vysvětluje argumenty, chybová hlášení i kontrolu změn.

## Kde pracuješ

```text
kurz/                    materiály vyučujícího (needituj)
cviceni/Week_XX/          tvoje kopie bloků
DU1/du1.py …              domácí úkol: kód, kontroly, odpovědi, Použití AI
projekt/main.py           projekt: model, výpočet, ověření, grafy a AI log
```

Po zadání DU si zkopíruj celou složku, například `test -e DU1 || cp -r kurz/Week_03/DU1 DU1`. Ve složce každého DU najdeš `README.md` se zadáním, `duN.py` pro výpočet, `check.py` s kontrolami a `zapis.md` pro odpovědi a Použití AI. Případná data jsou v `data/`.
Zadané názvy funkcí, signatury ani dodané kontroly a tolerance neměň. Vlastní ověření přidej do svého skriptu.
Projekt má [zadání](kurz/projekt/zadani.md), [témata](kurz/projekt/temata_navrh_1rocnik.md)
a [rubriku](kurz/projekt/rubrika.md); ve složce `projekt/` spusť `python check.py` a `python main.py`. Příkazy a závěry patří do `zapis.md`.

## Pracovní postup

Ve složce DU spusť výpočet a kontroly. Zkontroluj grafy, odpovědi a změny. Příklad z kořene repozitáře

```bash
(cd DU1 && python du1.py && python check.py)
git status --short
git add -- DU1/du1.py DU1/zapis.md
git diff --cached
git commit -m "DU1: výpočet a ověření"
git push
```

Odevzdáním je poslední commit pushnutý před termínem, podrobnosti jsou v
[návodu k odevzdávání](kurz/docs/odevzdavani.md). Vyučující skripty znovu spustí a ověří další případy.

## Pravidla AI a hodnocení

Od první hodiny najdeš v každém bloku jednu úlohu 🤖. **V projektu může agent napsat 100 % kódu.** Ty stanovíš ověřitelný cíl, odvodíš očekávání, vysvětlíš každý převzatý krok a bez AI provedeš drobnou změnu. Vždy platí režim konkrétní úlohy.

- 🚫 bez AI: odhady, ústní kontroly a obhajoby.
- 🧑‍🏫 DU1–DU3: tutor vysvětluje, řešení píšeš sám/sama.
- 🤝 DU4–DU5: AI smí navrhnout kód; ty zadáš úlohu, ověříš a zapíšeš použití.
- 🤖 projekt a označené úlohy: plán → malý krok → `python check.py` → diff → commit → AI log.

Záznam **Použití AI** vedeš v `zapis.md`; [šablona](kurz/docs/AI_LOG_sablona.md).
DU mají dohromady 50 bodů, projekt s obhajobou dalších 50. Potřebuješ aspoň 51 bodů a obhájený projekt.

## Prostředí

Python 3.12 a knihovny připravuje `.devcontainer/setup.sh` podle `kurz/requirements.txt`.
`vvp` se instaluje z `kurz/`; vše běží v Pythonu obrazu `dolfinx/lab:v0.10.0`.
Při změně prostředí spusť `bash .devcontainer/setup.sh`; nové knihovny přidávej jen po dohodě s vyučujícím.
Když nepracuješ, Codespace zastav. Před smazáním vždy commitni a pushni svoji práci.
