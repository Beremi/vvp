# statistiky – specifikace

Modul `statistiky.py` má implementovat tři funkce popisné statistiky. **Tento soubor je
specifikace**: testy piš podle něj, ne podle kódu.

## Společná pravidla

- Vstup `xs` je posloupnost reálných čísel (`list`, `tuple`, …; prvky `int` nebo `float`).
- Vstup se nemění (funkce nesmí seznam třídit „na místě“).
- **Prázdný vstup** → `ValueError` se zprávou obsahující slovo `prázdn` (např. „prázdný vstup“).
- Nečíselné prvky (např. řetězce) → `TypeError` (stačí ta, kterou vyhodí Python sám).
- Výsledek je `float`; porovnávej ho s tolerancí (`pytest.approx`).

## Funkce

| Funkce | Definice | Příklady |
|---|---|---|
| `mean(xs)` | aritmetický průměr `Σ xᵢ / n` | `mean([10, -10, 20, -20]) == 0`, `mean([10, 5, 15]) == 10`, `mean([10]) == 10` |
| `median(xs)` | prostřední prvek **seřazeného** vstupu; pro sudé `n` průměr dvou prostředních | `median([1, 3, 2]) == 2`, `median([4, 3, 2, 1]) == 2.5`, `median([10]) == 10` |
| `pvariance(xs)` | **populační** rozptyl `Σ (xᵢ − μ)² / n` (dělí se `n`, ne `n − 1`) | `pvariance([1, 2, 3, 4]) == 1.25`, `pvariance([5]) == 0` |

## Proč `ValueError`, a ne `None`?

Starší verze zadání chtěla pro prázdný vstup vracet `None`. To je pohodlné, ale nebezpečné:
`None` se tiše propaguje dál (`mean([]) + 1` spadne až o kus jinde, nebo – hůř – se
`None` uloží do tabulky). Výjimka selže **hned a na správném místě** a nutí volajícího
rozhodnout, co s prázdnými daty dělat. Totéž dělá standardní knihovna
(`statistics.mean([])` vyhodí `StatisticsError`, potomka `ValueError`).

## Mutační test

`python check_mutants.py` zkopíruje modul a tvoje testy do dočasné složky a postupně
v ní nahradí `statistiky.py` každým mutantem ze složky `mutants/` (kopie správného
řešení s jednou malou chybou). Dobrá testovací sada musí **každého** mutanta „zabít“
(aspoň jeden test selže). Do složky `mutants/` se nedívej, dokud nemáš testy hotové –
mutanti obsahují téměř správnou implementaci.

```bash
cd statistiky
python -m pytest -q          # tvoje testy na tvém (opraveném) modulu
python check_mutants.py      # kolik mutantů tvoje testy zabijí
```
