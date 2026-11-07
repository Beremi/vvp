# Odevzdávání a hodnocení domácích úkolů (DU)

Domácí úkoly odevzdáváš **pushnutím do svého soukromého repozitáře `vvp-DU`** na GitHubu.
Nic se nenahrává do LMS. Přesné termíny jsou v LMS.

| DU | Zadání (blok) | Odevzdání (neděle týdne) | Složka | Režim AI | Body |
|---|---|---|---|---|---|
| DU1 | 03 | 5 | `Week_03/DU1` | 🧑‍🏫 | 8 + 2 bonus |
| DU2 | 04 | 6 | `Week_04/DU2` | 🧑‍🏫 | 8 + 2 bonus |
| DU3 | 06 | 8 | `Week_06/DU3` | 🧑‍🏫 | 8 + 2 bonus |
| DU4 | 08 | 10 | `Week_08/DU4` | 🤝 + `AI_LOG.md` | 8 + 2 bonus |
| DU5 | 09 | 12 (projektový týden) | `Week_09/DU5` | 🤝 + `AI_LOG.md` | 8 + 2 bonus |
| projekt | 10 | zkouškové období | [`projekt/`](../projekt/zadani.md) | 🤖 (obhajoba 🚫) | 40 |

**Termín odevzdání DU je neděle 23:59 v týdnu odevzdání.** Konkrétní datum najdeš v LMS.
Bonusové body jen doplňují ztracené body; za DU dohromady získáš nejvýš 40 bodů.

## 1. Jednorázové nastavení (blok 01, nejpozději do bloku 03)

1. Otevři šablonu <https://github.com/Beremi/vvp-DU-template> → **Use this template → Create a new repository**.
2. Owner: tvůj účet, jméno **`vvp-DU`**, viditelnost **Private** → *Create repository*.
3. *Settings → Collaborators → Add people* → přidej vyučujícího **`Beremi`**. (U osobního repozitáře
   dostane spolupracovník automaticky právo zápisu; vyučující do tvého repozitáře nic necommituje.)
4. Do formuláře v LMS zapiš svůj GitHub login a adresu repozitáře.
5. *Code → Codespaces → Create codespace*. Při prvním spuštění se do složky `kurz/` naklonují
   materiály kurzu a připraví se prostředí (několik minut).
6. V `README.md` svého repozitáře nahraď `<tvuj-login>` svým loginem, ať funguje odznak testů.
   Commitni a pushni. V záložce *Actions* uvidíš první běh testů.

Podrobnosti o účtu, Copilotu a Codespaces: [nastavení AI](nastaveni_AI.md).

## 2. Práce na DU

1. **Zkopíruj složku úkolu** z materiálů kurzu do kořene svého repozitáře (v terminálu Codespace):
   ```bash
   git -C kurz pull --ff-only          # (dělá se i automaticky při startu Codespace)
   cp -r kurz/Week_03/DU1 DU1
   git add DU1 && git commit -m "DU1: zadání" && git push
   ```
   Složky DU jsou ve složkách bloků 03 (DU1), 04 (DU2), 06 (DU3), 08 (DU4) a 09 (DU5).
2. **Obsah složky:**
   - `zadani.ipynb` – zadání, experimenty, grafy a tvoje **písemné odpovědi** (markdown);
   - `duN.py` – kostra funkcí s `raise NotImplementedError("TODO")`, sem píšeš řešení;
   - `tests/test_duN.py` – viditelné testy;
   - `AI_LOG.md` – od DU4 (šablona: [AI_LOG_sablona.md](AI_LOG_sablona.md));
   - případně `data/`.
3. **Neměň** názvy souborů, názvy a signatury funkcí ani soubory v `tests/`. Vlastní testy přidávej
   do nového souboru s číslem úkolu ve jméně (např. `DU1/tests/test_du1_moje.py`); stejně
   pojmenované testovací soubory ve dvou DU by se při `uv run pytest` z kořene pohádaly.
4. **Spouštěj testy** průběžně – obě formy jsou rovnocenné: `uv run pytest DU1` z kořene repozitáře,
   nebo ve složce úkolu `cd DU1 && uv run python -m pytest -q` (tak to uvádí zadání DU; modul najde
   díky `conftest.py` ve složce). Případně panel *Testing* ve VS Code. Notebook spouštěj jádrem *Python (vvp .venv)*.
5. **Commituj a pushuj často.** Po každém push spustí GitHub viditelné testy (CI) a výsledek
   ukáže odznak v README. Rozpracovaný DU je červený, dokud funkce nedopíšeš. To je v pořádku.
6. **Použití AI** zapisuj podle režimu: DU1–DU3 poslední buňka „Použití AI“ v `zadani.ipynb`,
   DU4–DU5 soubor `AI_LOG.md`. Viz [pravidla AI](pravidla_AI.md).

## 3. Co je odevzdáním

Odevzdáním je **poslední commit pushnutý do `vvp-DU` před termínem**. Rozhoduje čas, kdy commit
dorazil na GitHub (push), ne čas vytvoření commitu. Commity po termínu se při hodnocení
nepoužijí. Pravidla pro pozdní odevzdání najdeš v LMS.

Před termínem zkontroluj:

- [ ] `uv run pytest DUn` (z kořene) nebo `python -m pytest -q` ve složce `DUn` projde (nebo víš, proč některý test neprochází, a napsal/a jsi to do notebooku);
- [ ] `zadani.ipynb` projde **Restart & Run All** bez chyby, do 2 minut (výstupy z posledního běhu v něm klidně nech – vyučující notebook stejně spustí znovu);
- [ ] notebook načítá data relativní cestou (`data/…`), ne `/workspaces/...`; generované soubory jdou do `tmp/`;
- [ ] nepoužíváš knihovny mimo `pyproject.toml`;
- [ ] písemné odpovědi jsou vyplněné, od DU4 i sekce **„Ověření“** a `AI_LOG.md`;
- [ ] vše je pushnuté: `git status` nehlásí necommitnuté změny a píše, že větev je aktuální
  vůči `origin` (*up to date*); na GitHubu vidíš svůj poslední commit.

## 4. Jak se DU hodnotí

**Automatická část (testy, podle DU 3–4 z 8 bodů).** Po termínu spustí vyučující skript, který každý repozitář
naklonuje ve stavu posledního commitu před termínem, přidá do složky DU **skryté testy**, spustí
`pytest --timeout=60 -q` a zkusí provést `zadani.ipynb` odshora dolů (`jupyter nbconvert --execute`).
Skryté testy kontrolují totéž co viditelné, jen důkladněji (další vstupy, okrajové případy,
řád konvergence). **Projít viditelnými testy proto neznamená plný počet bodů.**
Hodnocení testy je deterministické (pytest), nejde o AI.

**Lidská část (zbytek, 4–5 z 8 bodů).** Vyučující čte písemné odpovědi v notebooku (např. „proč chyba klesá
4× při zdvojnásobení n?“), posuzuje kvalitu kódu a od DU4 sekci „Ověření“ a AI log. Přesné rozdělení
bodů je v tabulce *Hodnocení* v zadání každého DU. AI se k hodnocení nepoužívá.

**Bonus (+2).** Bonusová část zadání; body doplní ztráty v jiných DU (strop 40 bodů za DU celkem).

## 5. Ústní kontrola a obhajoba DU

- Každý obhajuje během semestru **aspoň jeden DU** (5 minut během samostatné práce v blocích 05–11,
  bez AI; tři obhajoby na blok). Koho se to týká, oznámí vyučující týden předem (náhodný výběr).
- V každém bloku vyučující namátkově zkouší 2 studenty (3 minuty).
- U obhajoby vysvětlíš vybranou funkci, provedeš malou úpravu a předpovíš její účinek.
  Když svůj kód nevysvětlíš, může být hodnocení DU sníženo bez ohledu na výsledky testů.

## 6. Když něco nejde

| Problém | Řešení |
|---|---|
| CI je červené a DU ještě nemáš hotový | Normální stav. Zelené bude, až projdou všechny viditelné testy. |
| `git -C kurz pull` hlásí konflikt | Upravil/a jsi soubor v `kurz/`. Zkopíruj si své změny jinam, pak `git -C kurz restore .` a znovu `pull`. V `kurz/` nic neupravuj. |
| `ModuleNotFoundError: du1` při testech | Spouštěj z kořene repozitáře (`uv run pytest DU1`) nebo ze složky DU (`cd DU1 && uv run python -m pytest`). Neměň název modulu. |
| `git push` odmítnut (rejected) | `git pull --rebase`, vyřeš případný konflikt a pushni znovu. |
| Došla kvóta Codespaces | Lokální VS Code + Docker + Dev Containers, viz [nastavení AI](nastaveni_AI.md), §7. |
| Zapomněl/a jsem přidat vyučujícího | Přidej ho hned. Bez přístupu nelze DU ohodnotit. |

---

## Standardní text do zadání DU (pro autory materiálů)

Sekce **„Instrukce k odevzdávání“** v každém `zadani.ipynb` (doplň číslo DU, týdny a modul).
Pod ní následuje `### Hodnocení (8 b + 2 b)` jako tabulka *Část | Body* (součet 8 b, bonus +2 b).
Struktura zadání: nadpis `# DUn · <Název>` a jeden řádek
`**<emoji> Režim: …** · 8 b + 2 b bonus · odevzdání v neděli N. týdne · odhad práce A–B h`
(emoji: DU1–DU3 🧑‍🏫, DU4–DU5 🤝), Instrukce k odevzdávání, Motivace, číslované části, Ověření (od DU4),
Bonus (+2 b), Příprava na obhajobu, Použití AI (DU1–DU3) / AI log (DU4–DU5).

```markdown
## Instrukce k odevzdávání

**Termín:** viz LMS (neděle N. týdne, 23:59). Hodnotí se poslední commit pushnutý před termínem.

- Složku `DUn/` zkopíruj do svého soukromého repozitáře `vvp-DU` (`cp -r kurz/Week_XX/DUn DUn`), commitni a pushni. Podrobnosti v `docs/odevzdavani.md`.
- Řešení piš do **`dun.py`** (doplň místa s `raise NotImplementedError("TODO")`); experimenty a odpovědi patří do tohoto notebooku. Neměň názvy souborů, jména a signatury funkcí, testy ani text zadání.
- Průběžně spouštěj viditelné testy: ve složce `DUn` příkazem `python -m pytest -q`, nebo z kořene repozitáře `uv run pytest DUn`. Po každém pushi běží i na GitHubu. Po termínu vyučující spustí ještě **skryté testy** (…) a tvůj notebook.
- Před odevzdáním: *Restart & Run All* – notebook musí doběhnout bez chyby a do 2 minut. Výstupy z posledního běhu v něm klidně nech (vyučující ho stejně spustí znovu).
- DU1–DU3: Použití AI krátce popiš v poslední buňce notebooku „Použití AI“ (režim AI jako tutor, viz `docs/pravidla_AI.md`). Jako tutora použij agenta `tutor` v Copilot Chatu, nebo prompt z `docs/tutor_prompt.md`.
  DU4–DU5: Vyplň `AI_LOG.md` ve složce úkolu (povinné; když AI nepoužiješ, napiš tam „Nepoužil/a jsem AI.“). Testy **neupravuj** a nenech je upravit ani asistenta.
- Každý student během semestru **ústně obhajuje** alespoň jeden DU (5 minut v bloku, bez AI). Kdo nedokáže vysvětlit nebo upravit vlastní kód, může přijít o body.
- Bonusové body jen nahrazují body ztracené v DU (za všechny DU dohromady nejvýš 40 b).
```
