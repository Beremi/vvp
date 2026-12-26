# Nástroje pro autory materiálů

Tyto příkazy jsou pro vyučujícího. Spouštěj je z kořene repozitáře ve společném
kontejneru po `bash .devcontainer/setup.sh`. Studenti pracují s kontrolními buňkami v notebooku.

| Skript | Účel |
|---|---|
| `strip_solutions.py` | vygeneruje veřejné kopie z masterů v `_solutions/` |
| `run_notebooks.py` | spustí notebooky odshora, respektuje tagy a kontroluje uložené soubory |

## Master a veřejná kopie

Master má hlavní notebook, notebook s úlohami i DU:

```text
_solutions/Week_03/03_iterace_vyjimky_overovani.ipynb
_solutions/Week_03/03_ukoly.ipynb
_solutions/Week_03/DU1/du1.ipynb
```

Doplňky jsou přímo ve `Week_XX/` a master nemají. `_solutions/` patří do soukromého
repozitáře `vvp-solutions`, veřejné kopie se commitují do tohoto repozitáře.

```bash
python tools/run_notebooks.py _solutions/Week_03
python tools/strip_solutions.py _solutions/Week_03 --out Week_03
python tools/strip_solutions.py _solutions/Week_03 --out Week_03 --check
python tools/run_notebooks.py Week_03 --check-clean
```

V masteru vyznač řešení mezi `# --- ŘEŠENÍ ---` a `# --- KONEC ŘEŠENÍ ---`.
V notebooku je skript nahradí `...  # TODO: doplň`. Neuzavřená, vnořená nebo osiřelá značka je chyba.
Id existujících buněk zachovej. Veřejné soubory neupravuj ručně.

| Tag | Master | Veřejná kopie |
|---|---|---|
| `needs-solution` | kontrola řešení se spustí | změní se na `skip-execution` |
| `solution-note` | poznámka nebo dodatečná kontrola vyučujícího | celá buňka se odstraní |
| `skip-execution` | přeskočí se | přeskočí se |
| `raises-exception` | musí skončit výjimkou | musí skončit výjimkou |

Dodatečné kontroly DU převeď z původních skrytých sad do kódových buněk `solution-note`
v masteru `duN.ipynb`; zachovej jejich matematická orákula. AI log je sekce v témže notebooku.
Dodané veřejné kontrolní buňky mají jen několik asercí s českými zprávami.

Proměnné vytvořené jen v `needs-solution` nebo `solution-note` nesmí být potřeba pro zbytek veřejné kopie.
Proto spouštěj **master i veřejný notebook**, každý odshora v novém jádře.
Skript odstraní výstupy a počítadla spuštění, zachová id buněk a normalizuje metadata.
Jiné soubory s předlohou zkopíruje, složky `hidden_tests/`, `tmp/` a produkty překladu vynechá.
Soubory bez předlohy nemaže; při migraci DU proto odstraň staré moduly a složky výslovně.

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
