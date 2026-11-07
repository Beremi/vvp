# Nástroje pro správu materiálů kurzu

Skripty v této složce slouží vyučujícímu (a autorům materiálů) k udržování
notebooků. Všechny příkazy se spouštějí **z kořene repozitáře** v prostředí kurzu
(`uv run …`, případně přímo `.venv/bin/python …`).

| Skript | K čemu |
|---|---|
| `strip_solutions.py` | z master verzí s řešením (`_solutions/Week_XX/`) vygeneruje veřejné verze (`Week_XX/`) |
| `run_notebooks.py` | spustí notebooky odshora dolů (respektuje tagy) a ohlásí chyby; vhodné pro CI |

## Master a veřejná verze

Hlavní notebook bloku, notebook s úlohami a domácí úkoly mají **jediný zdroj**: master verzi s řešením.

```
_solutions/Week_03/03_iterace_vyjimky_overovani.ipynb  ← master hlavního notebooku (řešení cvičení ✏️, poznámky vyučujícího)
_solutions/Week_03/03_ukoly.ipynb        ← master úloh (s řešením; gitignorováno, patří do vvp-solutions)
_solutions/Week_03/DU1/du1.py            ← master modul s řešením
_solutions/Week_03/DU1/hidden_tests/     ← skryté testy (do veřejné verze se nekopírují)
            │
            │  uv run python tools/strip_solutions.py _solutions/Week_03 --out Week_03
            ▼
Week_03/03_iterace_vyjimky_overovani.ipynb, Week_03/03_ukoly.ipynb  ← veřejné verze (commitují se)
Week_03/DU1/du1.py                       ← kostra s raise NotImplementedError("TODO")
```

Master verzi má i **hlavní notebook** bloku (`XX_<tema>.ipynb`): řešení společných
cvičení ✏️ jsou mezi značkami, poznámky pro vyučujícího v buňkách `solution-note`.
Jen nepovinné doplňky (`XXx_doplnek_…`) řešení neobsahují a píšou se přímo do
`Week_XX/`. Soubory ve `Week_XX/`, které nemají předlohu v `_solutions/`, skript
nemaže ani nemění.

### Značky řešení

V kódových buňkách notebooků a v souborech `.py`:

```python
def heron_sqrt(a, n):
    # --- ŘEŠENÍ ---
    x = a
    for _ in range(n):
        x = (a / x + x) / 2
    return x
    # --- KONEC ŘEŠENÍ ---
```

Celý blok včetně obou značek se nahradí jedním řádkem s odsazením počáteční značky:

- v notebooku: `    ...  # TODO: doplň`
- v modulu `.py`: `    raise NotImplementedError("TODO")`

Neuzavřený, vnořený nebo osiřelý blok je chyba (návratový kód 2, nic se nezapíše).

### Tagy buněk (§7.6)

| Tag | Master verze | Veřejná verze |
|---|---|---|
| `raises-exception` | buňka musí skončit výjimkou | beze změny |
| `skip-execution` | nespouští se | beze změny |
| `needs-solution` | spouští se normálně (ověří řešení) | přejmenuje se na `skip-execution` |
| `solution-note` | poznámka pro vyučujícího | **buňka se odstraní** |

> ⚠️ Proměnné definované v buňkách `needs-solution` ve veřejné verzi neexistují.
> Pozdější buňky na nich nesmí záviset — proto je nutné spustit **obě** verze.

### Co dalšího skript dělá

- Notebooky: smaže výstupy a `execution_count`; z metadat buněk ponechá jen
  `tags`, `editable`, `deletable`, `jupyter`, `slideshow`, `vscode`; metadata
  notebooku nastaví přesně podle §7.7 (`kernelspec` python3 /
  „Python (vvp .venv)“, `language_info = {"name": "python"}`); zapíše
  nbformat 4.5 a zachová id buněk (chybějící doplní deterministicky).
- Nekopírují se: vše v adresáři `hidden_tests/`, soubory `reseni_*`,
  `__pycache__/`, `.ipynb_checkpoints/`, `tmp/`, `build/`, `*.pyc`, `*.so`, `*.o`, `*.prof`, ….
- Ostatní soubory (data, `.md`, `.c`, `.h`, `.csv`, `.wav`, viditelné testy) se
  kopírují beze změny.
- Výstup je deterministický: opakované spuštění dá bajtově stejné soubory a
  nezměněné soubory se nepřepisují. Výstup je zároveň „čistý“ pro
  `nbstripout --keep-id`.

### Kontrola v CI

```bash
uv run python tools/strip_solutions.py _solutions/Week_03 --out Week_03 --check
```

Nic nezapisuje; skončí s kódem 1 a vypíše soubory, které chybí nebo se liší
od toho, co by se vygenerovalo (např. někdo upravil veřejnou verzi ručně).

## Spouštění notebooků

```bash
uv run python tools/run_notebooks.py Week_03                      # všechny notebooky týdne
uv run python tools/run_notebooks.py _solutions/Week_03 Week_03   # master i veřejná verze
uv run python tools/run_notebooks.py Week_03/03_*.ipynb --save-executed tmp/executed
uv run python tools/run_notebooks.py Week_03 --check-clean --max-seconds 90
```

- Každý notebook běží v novém jádře `python3` (= Python, kterým je skript
  spuštěn, tj. `.venv`) s pracovním adresářem ve složce notebooku.
- `skip-execution` se přeskočí; `raises-exception` **musí** skončit výjimkou
  (záměrné chyby z výkladu tak nemohou nepozorovaně „zmizet“); vypnout lze
  přepínačem `--lenient-raises`.
- `--check-clean` navíc kontroluje uložený soubor: žádné výstupy ani
  `execution_count`, metadata podle §7.7, nbformat 4.5 s id buněk.
- `--save-executed DIR` uloží spuštěné notebooky s výstupy (pro prohlédnutí).
- `--max-seconds S` hlídá rozpočet doby běhu (§7.5), `--timeout` je limit na buňku
  (výchozí 600 s), `-j N` spouští N notebooků paralelně, `-x` skončí po první chybě.
- Při procházení adresářů se přeskakují `tmp/`, `.ipynb_checkpoints/`,
  `_solutions/`, `student_template/` a skryté složky (explicitně zadanou cestu lze
  spustit vždy).
- Návratový kód 0 = vše prošlo, 1 = něco selhalo.

**Proč ne jen `pytest --nbmake`?** nbmake (stejný engine nbclient) tagy
`raises-exception` i `skip-execution` respektuje, ale (1) nekontroluje, že buňka
s `raises-exception` opravdu selže, (2) při spuštění na adresáři sbírá i soubory
`test_*.py` (testy ke kostrám DU ve veřejné verzi selhávají) a (3) na každý
notebook uplatní `timeout = 120` z `pyproject.toml`. Pokud nbmake použiješ,
předej jen notebooky a přidej limit:
`uv run pytest --nbmake --nbmake-timeout=900 --timeout=900 Week_03/*.ipynb`.

## Testy a kontrola kódu

```bash
uv run pytest tests -q                 # testy balíku vvp a nástrojů v tools/
uv run ruff check src tools tests      # lint
uv run ruff format --check src tools   # formátování
uv run pre-commit install              # jednou: hooky ruff + nbstripout --keep-id při commitu
```

Viditelné testy DU (`Week_XX/DUn/tests/`) importují modul úkolu (`from du1 import …`);
spouštěj je ze složky úkolu (`cd Week_03/DU1 && uv run pytest -q`) nebo přidej
do `DUn/` prázdný `conftest.py`, aby pytest našel modul i při spuštění z kořene.

## Doporučený postup při tvorbě cvičení / DU

1. Napiš master verzi do `_solutions/Week_XX/` (stejná jména souborů jako ve veřejné verzi).
2. `uv run python tools/run_notebooks.py _solutions/Week_XX` — master musí projít celý.
3. `uv run python tools/strip_solutions.py _solutions/Week_XX --out Week_XX`
4. `uv run python tools/run_notebooks.py Week_XX --check-clean` — veřejná verze musí projít také.
5. Zkontroluj rozdíl (`git diff Week_XX`) a commitni jen veřejné soubory; `_solutions/` patří do soukromého repozitáře `vvp-solutions`.
