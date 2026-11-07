# 13 · Projektový týden 2: obhajoby a konzultace

**Blok 13 · 180 min · bez notebooku.** Blok má dvě souběžné části: **obhajoby** studentů, kteří se
přihlásili na dřívější termín (odevzdáno do neděle 12. týdne), a **práci a konzultace** pro ostatní.
Zadání projektu: [projekt/zadani.md](../projekt/zadani.md), hodnocení: [projekt/rubrika.md](../projekt/rubrika.md).

| min | Co se děje |
|---|---|
| 0–5 | Úvod: pořadí obhajob (přihlášení na dřívější termín, podle abecedy), pravidla obhajoby. |
| 5–165 | **Obhajoby** u stolu vyučujícího v 10minutových termínech (8 min obhajoba, 2 min zápis hodnocení a výměna), nejvýš 15 studentů; poslední termín je rezerva. Ostatní pracují na projektu; na 3minutovou konzultaci se lze zapsat do rezervního termínu, nebo za asistentem, je-li k dispozici. |
| 165–180 | Závěr: jak vypadají obhajoby ve zkouškovém, jak se skládá výsledná známka, anonymní dotazník ke kurzu. |

Přihlásí-li se víc než 15 studentů, obhajují ostatní ve zkouškovém období (pořadí podle data přihlášky).
Pokud se na dřívější termín přihlásí méně než 10 studentů, je blok 13 druhým konzultačním blokem
(stand-upy po 3 minutách jako v [bloku 12](../Week_12/README.md)) a všechny obhajoby jsou ve zkouškovém období.

## Obhajoba (8 min, 🚫 bez AI)

Projekt máš otevřený ve VS Code, **chat zavřený a doplňování kódu vypnuté** (vidět ve stavovém řádku).
Vyučující tě může požádat, abys otevřel/a přehled stavu Copilotu. Editor, terminál a dokumentace
NumPy/SciPy jsou povolené.

1. **Orákula** (1 min): ukážeš graf konvergence nebo kontrolu invariantu a pojmenuješ orákula svých testů.
2. **Náhodná funkce** (3 min): vyučující náhodně vybere veřejnou funkci tvého balíku. Vysvětlíš ji
   řádek po řádku a odpovíš na jedno „proč“ k numerice (tolerance, volba metody, stabilita).
3. **Živá úprava s předpovědí** (3 min): malá změna zadaná vyučujícím. **Nejdřív předpovíš** účinek
   (který test selže, jak se změní řád nebo graf), pak spustíš a porovnáš.
4. **AI log** (1 min): jedna otázka, např. „Co jsi odmítl/a a proč?“

Obhajoba je za 10 bodů a může snížit body za ostatní kritéria, když vlastní kód nevysvětlíš nebo neupravíš.
Podrobnosti: [zadání, §6](../projekt/zadani.md#6-ústní-obhajoba-8-minut--bez-ai).

## Kdo dnes neobhajuje

- Pracuj podle písemné zpětné vazby ve svém `projekt/STATUS.md` a podle kontrolního seznamu
  v [zadání, §7](../projekt/zadani.md#7-odevzdání-a-kontrola).
- Před konzultací aktualizuj `STATUS.md` (téma, API, testy, CI, výkon, co tě blokuje, AI).
- Pravidla jsou stejná jako v bloku 12: agent jen na `.py` s testy, commit před každým krokem agenta,
  rozpočet jedna krátká relace agenta týdně (≈ 15–30 kreditů) a nejvýš dva dotazy v *Ask*.

## Co tě čeká dál

- **Odevzdání** projektu: poslední commit před termínem v LMS (ve zkouškovém období, neděle před obhajobou).
  Po termínu vyučující spustí `uv sync --locked`, testy, ruff, mypy a report (§7 zadání).
- **Obhajoby ve zkouškovém období** mají stejný formát (8 min, 🚫); termín si zapíšeš v LMS.
- **Výsledná známka:** kontrolní testy 2 × 10 b, DU 40 b, projekt 40 b; k absolvování aspoň 51 bodů,
  splněné minimum obou kontrolních testů a obhájený projekt (viz [README kurzu](../README.md#hodnocení)).
