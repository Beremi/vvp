# vvp-DU – domácí úkoly a projekt z Vědeckých výpočtů v Pythonu

[![testy](https://github.com/<tvuj-login>/vvp-DU/actions/workflows/tests.yml/badge.svg)](https://github.com/<tvuj-login>/vvp-DU/actions/workflows/tests.yml)

<!-- Po vytvoření repozitáře nahraď v odznaku výše <tvuj-login> svým GitHub loginem (2×). -->

Tvůj soukromý repozitář pro předmět **Vědecké výpočty v Pythonu** (VŠB-TUO, LS 2026/27).
Pracuješ v něm celý semestr: domácí úkoly DU1–DU5, cvičení, která si chceš uložit, a závěrečný projekt.
Materiály kurzu jsou v repozitáři <https://github.com/Beremi/vvp> a v Codespace je máš ve složce `kurz/`.

## 1. Jak začít (jednou, v týdnu 1)

1. Na stránce šablony `Beremi/vvp-DU-template` klikni **Use this template → Create a new repository**.
   Owner: tvůj účet, jméno **`vvp-DU`**, viditelnost **Private**.
2. *Settings → Collaborators → Add people* → přidej vyučujícího **`Beremi`**.
3. Svůj GitHub login a adresu repozitáře zapiš do formuláře v LMS.
4. *Code → Codespaces → Create codespace*. První spuštění trvá několik minut: naklonuje se kurz do
   `kurz/`, vytvoří se prostředí `.venv` a zaregistruje se jádro **Python (vvp .venv)**.
5. V tomto souboru nahraď `<tvuj-login>` v odznaku, commitni a pushni. V záložce *Actions* uvidíš testy.

Nastavení GitHub Education, Copilotu a chatovacího tutora: `kurz/docs/nastaveni_AI.md`.

## 2. Co je kde

```
vvp-DU/
├── kurz/            materiály kurzu (git clone Beremi/vvp; NEcommituje se, NEupravuj)
├── DU1/ … DU5/      domácí úkoly zkopírované z kurz/Week_XX/DUn
├── cviceni/         kopie složek týdnů z kurz/ (Week_XX), ve kterých děláš cvičení
├── projekt/         závěrečný projekt (od týdne 10; vlastní pyproject.toml a uv.lock)
├── AI_LOG.md        AI log ke cvičením od týdne 7
├── AGENTS.md        pravidla pro AI asistenty v tomto repozitáři (v týdnu 10 je rozšíříš)
├── pyproject.toml   prostředí (uv) – stejné knihovny jako kurz
└── uv.lock          přesné verze knihoven
```

## 3. Materiály kurzu v `kurz/`

- Při každém startu Codespace se stáhnou novinky (`git -C kurz pull --ff-only`). Ručně:
  `git -C kurz pull`.
- **V `kurz/` nic neupravuj.** Změny by kolidovaly s aktualizací. Cvičení si zkopíruj i se složkou týdne
  (čte soubory vedle sebe: `data/`, `tests_XX/` …): `cp -r kurz/Week_02 cviceni/` a otevři
  `cviceni/Week_02/02_cviceni.ipynb`. Přednáškové notebooky v `kurz/` spouštěj, ale neukládej.
- Když `pull` hlásí konflikt: zkopíruj si své změny jinam, pak `git -C kurz restore .` a znovu `pull`.

## 4. Domácí úkol

```bash
cp -r kurz/Week_03/DU1 DU1          # když je DU zadaný (DU1 T3, DU2 T4, DU3 T6, DU4 T8, DU5 T9)
git add DU1 && git commit -m "DU1: zadání" && git push
```

Řešení píšeš do `DU1/du1.py`, experimenty a odpovědi do `DU1/zadani.ipynb`. Neměň názvy funkcí
ani soubory v `DU1/tests/`. **Odevzdáním je poslední commit pushnutý před termínem** (termíny v LMS).
Celý postup a hodnocení: `kurz/docs/odevzdavani.md`.

## 5. Testy

```bash
uv run pytest            # všechny DU, které máš v repozitáři
uv run pytest DU1        # jen DU1
uv run pytest DU1 -x -q  # zastavit na první chybě, stručný výstup
```

Nebo panel **Testing** (ikona baňky) ve VS Code. Po každém push pustí GitHub tytéž testy
(`.github/workflows/tests.yml`) a výsledek ukáže odznak nahoře. Dokud DU není hotový, je červený.
Po termínu vyučující přidá **skryté testy**, takže zelený odznak ještě neznamená plný počet bodů.

## 6. AI

Každý úkol má režim AI: 🚫 bez AI, 🧑‍🏫 AI jako tutor, 🤝 AI s ověřením, 🤖 agentní práce.
DU1–DU3 jsou 🧑‍🏫, DU4–DU5 🤝, projekt 🤖. Pravidla: `kurz/docs/pravidla_AI.md`.

- DU1–DU3: poslední buňka „Použití AI“ v `zadani.ipynb`.
- DU4, DU5, projekt: `AI_LOG.md` ve složce úkolu (šablona `kurz/docs/AI_LOG_sablona.md`).
- Cvičení od týdne 7: `AI_LOG.md` v kořeni.
- Doplňování kódu je do týdne 7 vypnuté (`.vscode/settings.json`, `"editor.inlineSuggest.enabled": false`).
  Od týdne 7 ho tam přepni na `true`.

## 7. Prostředí (uv)

- `pyproject.toml` + `uv.lock` určují přesné verze (Python 3.14, NumPy 2.5, SciPy 1.18, …).
  Prostředí je v `.venv` a spouštíš v něm příkazy přes `uv run …`.
- Skupina závislostí `kurz` instaluje balík `vvp` z `kurz/` (v editovatelném režimu) a s ním
  celé prostředí kurzu. Díky tomu funguje `from vvp.verify import observed_order` a notebooky
  z `kurz/` mají všechny knihovny. CI ji vynechává (`uv sync --no-group kurz`), protože testy DU
  balík `vvp` nepotřebují.
- Když kurz přidá knihovnu, `.devcontainer/setup.sh` při startu upraví `uv.lock`. Změnu commitni.
- Novou knihovnu přidáš příkazem `uv add nazev` (jen pokud to zadání dovoluje). Nikdy `pip install`.
- Bez Codespaces: VS Code + Docker + rozšíření *Dev Containers* → *Reopen in Container*.
  Prostředí bude stejné.
