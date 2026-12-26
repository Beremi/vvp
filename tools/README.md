# Nástroje pro autory materiálů

Tyto příkazy jsou pro vyučujícího. Spouštěj je z kořene repozitáře ve společném
kontejneru po `bash .devcontainer/setup.sh`. Studenti pracují v terminálu se skripty `.py`.

| Skript | Účel |
|---|---|
| `strip_solutions.py` | vygeneruje veřejné kopie z masterů v `_solutions/` |
| `run_notebooks.py` | spustí notebooky odshora, respektuje tagy a kontroluje uložené soubory |

## Master a veřejná kopie

Výklad v hlavním notebooku obsahuje hotové příklady. Doplňky jsou přímo ve veřejném repozitáři. Praktická úloha obsahuje zadání, skript a zápis. V agentní úloze i DU jsou dodané kontroly v samostatném `check.py`. Další kontroly vyučujícího a poznámky mají předponu `reseni_` a zůstávají v soukromých masterech.

```text
_solutions/Week_03/
├── 03_iterace_vyjimky_overovani.ipynb
├── README.md
├── u01.py …
├── safe_log.py
├── check.py
├── zapis.md
└── DU1/
    ├── README.md
    ├── du1.py
    ├── check.py
    ├── reseni_check.py
    └── zapis.md
```

V `.py` obal část určenou studentům k doplnění značkami `# --- ŘEŠENÍ ---` a `# --- KONEC ŘEŠENÍ ---` na vlastních řádcích se stejným odsazením. Veřejná verze je nahradí `raise NotImplementedError("TODO")`. Nápověda, importy a kontroly musí být mimo tyto bloky. Do Markdownu řešení nevkládej, kopíruje se beze změny. V notebooku se poznámky `solution-note` nezveřejní. Nový výklad nesmí vyžadovat doplňování.

```bash
python tools/strip_solutions.py _solutions --out .
python tools/strip_solutions.py _solutions --out . --check
(cd _solutions/Week_03 && python check.py && python reseni_check.py)
(cd _solutions/Week_03/DU1 && python du1.py --bonus && python check.py && python reseni_check.py)
```

Spouštěj každou úlohu v samostatném procesu ze složky zadání. Zkontroluj také veřejnou kostru. Nedokončený výpočet má zastavit kontrolu na `NotImplementedError`. Nástroj nepřepisuje soubory beze změny a nemaže soubory bez předlohy. Při přejmenování zkontroluj i starou cestu. Šablony projektu v `projekt/` a `student_template/projekt/` udržuj shodné.

**Metadata v2.2:** `kernelspec` python3 / „Python (vvp)“, `language_info = {"name": "python"}`,
nbformat 4.5, žádné uložené výstupy. Oba nástroje i jejich testy používají stejnou konvenci;
`setup.sh` společného kontejneru registruje jádro `python3` s tímto názvem.

## Spouštění notebooků

```bash
python tools/run_notebooks.py _solutions/Week_03 Week_03 --check-clean
python tools/run_notebooks.py Week_03 --save-executed tmp/executed
python tools/run_notebooks.py Week_03 --check-clean --max-seconds 600 -j 2
```

Každý notebook dostane nové jádro stejného Pythonu a pracovní adresář své složky.
`--timeout` omezuje jednu buňku, `--max-seconds` celý notebook, `-x` skončí po první chybě.
`--check-clean` ověřuje formát, metadata, id a chybějící výstupy.
`--save-executed` ukládá spuštěné kopie mimo zdroj. Po místním běhu smaž vytvořené složky `tmp/`.
Návratový kód 0 znamená úspěch, 1 chybu notebooku, 2 chybné použití.

Když sandbox nepovolí spuštění jádra přes socket, zaznamenej omezení. Pro místní ověření můžeš
spustit buňky postupně v jednom prostoru jmen na notebook, s cwd složky notebooku;
respektuj `skip-execution` a vyžaduj výjimku u `raises-exception`.
Takový běh nenahrazuje kontrolu skutečným Jupyter jádrem v CI.

## Kontroly nástrojů pro vyučujícího

```bash
python -m pytest tests -q
python -m ruff check .
python -m ruff format --check src tools tests
pre-commit install
```

`tests/` ověřují pomocný balík `vvp` a nástroje, nikoli studentské DU nebo projekt.
Neměň jejich aserce ani tolerance kvůli průchodu. Hooky používají nástroje z aktivního Pythonu;
`nbstripout --keep-id` odstraní výstupy a zachová id buněk.
