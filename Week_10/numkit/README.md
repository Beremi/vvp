# numkit

Malý numerický balík pro kurz *Vědecké výpočty v Pythonu* (blok 10). Slouží jako
**běžící příklad** pro testy, typy, `pyproject.toml` a `uv` a zároveň jako
**vzor pro projekt** „Numerický mini-balík“ (`projekt/zadani.md`).

## Specifikace API

Všechny funkce pracují s `float64`. Integrand pro kvadraturu musí být
**vektorizovaný** (dostane pole uzlů, vrátí pole stejného tvaru).

| Funkce | Vstupy | Výstup | Přesnost / chování |
|---|---|---|---|
| `trapezoid(f, a, b, n)` | `n ≥ 1` podintervalů | `float` | chyba `O(h²)`, `h = (b − a)/n` |
| `simpson(f, a, b, n)` | `n ≥ 2`, **sudé** | `float` | chyba `O(h⁴)`, přesný pro polynomy stupně ≤ 3; liché `n` → `ValueError` |
| `gauss_legendre(f, a, b, n)` | `n ≥ 1` uzlů | `float` | přesný pro polynomy stupně ≤ `2n − 1` |
| `euler_step(f, t, y, h)` | `y` tvaru `(d,)` | pole `(d,)` | řád 1 |
| `rk4_step(f, t, y, h)` | `y` tvaru `(d,)` | pole `(d,)` | řád 4 |
| `integrate_fixed(f, (t0, t1), y0, n_steps, step=rk4_step)` | `y0` skalár nebo `(d,)` | `t` tvaru `(n+1,)`, `y` tvaru `(n+1, d)` | `step` je libovolný `Stepper` |
| `bisect(f, a, b, tol=1e-12, max_iter=200)` | `a < b`, `f(a)·f(b) < 0` | `float` | `|x − kořen| ≤ tol`; bez změny znaménka → `ValueError`; nedokonverguje → `ConvergenceError` |
| `newton(f, df, x0, tol=1e-12, max_iter=50)` | | `float` | nulová derivace / nekonvergence → `ConvergenceError` (atributy `iterations`, `estimate`) |

Chybné vstupy: neceločíselné `n` → `TypeError`, nekonečné meze nebo `n` mimo rozsah → `ValueError`.

## Jak spustit testy

S `uv` (doporučeno; vytvoří `.venv` a nainstaluje balík v editovatelném režimu):

```bash
cd numkit
uv run pytest -q              # všechny testy
uv run pytest -q -m "not slow"   # bez pomalých testů
uv run ruff check . && uv run ruff format --check .
uv run mypy
```

V prostředí kurzu bez instalace: `PYTHONPATH=src python -m pytest -q`.

## Struktura

```
numkit/
├── pyproject.toml        # metadata, závislosti, nastavení ruff/pytest/mypy
├── AGENTS.md             # pokyny pro AI agenta
├── src/numkit/           # kód balíku (src layout)
└── tests/                # testy (pytest + hypothesis)
```

Testy pro `simpson` záměrně chybí – doplníš je ve společném cvičení hlavního notebooku bloku 10.
Funkci `cumulative_trapezoid` přidáš s agentem v úloze 1 (`10_ukoly.ipynb`).
