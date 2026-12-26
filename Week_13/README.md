# 13 · Obhajoby projektů

**Týden 13 · 180 min · bez nové látky.** Týden patří **obhajobám projektů** studentů,
kteří se přihlásili na termín v tomto týdnu, a **konzultacím** pro ostatní. Zbytek obhajob proběhne
ve zkouškovém období. Zadání projektu: [projekt/zadani.md](../projekt/zadani.md), hodnocení:
[projekt/rubrika.md](../projekt/rubrika.md).

| min | Co se děje |
|---|---|
| 0–5 | Úvod: pořadí obhajob (přihlášení v LMS, podle abecedy), pravidla obhajoby. |
| 5–165 | **Obhajoby** u stolu vyučujícího v 10minutových termínech (8 min obhajoba, 2 min zápis hodnocení a výměna), nejvýš 15 studentů; poslední termín je rezerva. Ostatní pracují na projektu; na 3minutovou konzultaci se lze zapsat do rezervního termínu. |
| 165–180 | Závěr: jak vypadají obhajoby ve zkouškovém, jak se skládá výsledná známka, anonymní dotazník ke kurzu. |

## Kdo obhajuje v tomto týdnu

Do **neděle 12. týdne** (stejný den jako milník M2) pushni hotový projekt a zapiš se v LMS na termín
v týdnu 13. Tím projekt odevzdáváš: hodnotí se poslední commit pushnutý do neděle 23:59, pozdější commity už ne.
Přihlásí-li se víc než 15 studentů, obhajují ostatní ve zkouškovém období (pořadí podle data přihlášky).
Přihlásí-li se málo studentů, zbytek bloku slouží jako konzultace.

## Obhajoba (8 min, 🚫 bez AI)

Složku `projekt/` se skripty a zápisem máš otevřenou ve VS Code, **chat zavřený, agent zastavený a doplňování kódu vypnuté** (vidět ve stavovém řádku).
Vyučující tě může požádat, abys otevřel/a přehled stavu Copilotu. Editor, terminál a dokumentace
NumPy/SciPy jsou povolené.

1. **Ověření (1 min)** · Ukaž předpověď z historie, zjištěný výsledek a nezávislou kontrolu. Co by jí uniklo?
2. **Čtení (3 min)** · Projdi jeden vstup vybraným kódem řádek po řádku. Vysvětli tvar, jednotky a numerickou volbu.
3. **Živá změna (3 min)** · Vyučující vybere jiný vstup nebo malou úpravu. Nejdřív předpověz účinek, potom uprav výpočet a porovnej výsledek s předpovědí. Kontroly neměň.
4. **Převzetí (1 min)** · Ukaž změnu, kterou jsi přijal/a nebo odmítl/a, a vysvětli důvod. Při práci bez AI vyber vlastní rozhodnutí.

Obhajoba je za 10 bodů a může snížit body za ostatní kritéria, když vlastní kód nevysvětlíš nebo neupravíš.
Podrobnosti: [zadání, §6](../projekt/zadani.md#6-ústní-obhajoba-8-minut-bez-ai).
K přípravě si ve dvojici vyzkoušejte [živou změnu pro své téma](../docs/metodika.md#jedna-změna-pro-každé-téma). Jeden vybere vstup, druhý předpoví výsledek, upraví volání a vysvětlí pozorování. Potom si role vyměňte.

## Kdo dnes neobhajuje

- Pracuj podle zpětné vazby k milníkům v `zapis.md` a podle kontrolního seznamu
  v [zadání, §7](../projekt/zadani.md#7-odevzdání-a-kontrola).
- Na konzultaci si připrav konkrétní funkci a její nezávislou kontrolu; řekni, co tě blokuje.
- Mimo obhajobu používej [postup pro práci s agentem](../docs/ai_tahak.md). K přípravě stačí také tvůj projekt, jeho historie a dokumentace.

## Co tě čeká dál

- **Odevzdání** projektu (kdo neobhajuje v týdnu 13): poslední commit před termínem v LMS
  (ve zkouškovém období, neděle před obhajobou). Po termínu vyučující spustí
  z `projekt/` příkazy `python check.py` a `python main.py` a přečte ověření i závěry (§7 zadání).
- **Obhajoby ve zkouškovém období** mají stejný formát (8 min, 🚫); termín si zapíšeš v LMS.
- **Výsledná známka:** DU 50 b (5 × 10 b) + projekt 50 b; k absolvování aspoň 51 bodů celkem
  a obhájený projekt (viz [README kurzu](../README.md#hodnocení)).
