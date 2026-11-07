# Data k doplňku 09x

Používá je `Week_09/09x_doplnek_pandas_a_soubory.ipynb` (pandas 3 pro měřená data).

## `aku.csv`

Export z českého Excelu: oddělovač `;`, desetinná čárka, kódování UTF-8, 86 řádků
(jeden řádek = jeden článek), načtení: `pd.read_csv("data/aku.csv", sep=";", decimal=",")`.

| Sloupce | Význam |
|---|---|
| `A5`, `B5`, `C5`, `D5` | kapacita článků čtyř typů A–D v podmínce „5“ |
| `A100`, `B100`, `C100`, `D100` | kapacita týchž článků v podmínce „100“ |

Kapacita článků čtyř typů A–D ve dvou podmínkách (5 / 100), pravděpodobně mAh po 5. a 100. cyklu;
význam potvrdí vyučující. Sloupce typů C a D mají prázdná pole (článek nebyl změřen).

## `senzory.csv`

Syntetická data, která vyrábí `generate_senzory.py` (seed 2027, deterministicky; spuštění:
`uv run python Week_09/data/generate_senzory.py`). Tři senzory (`S1`, `S2`, `S3`) měří
po 5 minutách 10 dní od 2026-03-01 00:00; dlouhý formát, jeden řádek = jedno měření.

| Sloupec | Význam |
|---|---|
| `cas` | časové razítko `YYYY-MM-DD HH:MM` (načítej s `parse_dates=["cas"]`) |
| `senzor` | `S1`, `S2`, `S3` |
| `T` | teplota [°C] (denní cyklus + šum) |
| `RH` | relativní vlhkost [%] |
| `p` | tlak [hPa] |

Záměrné vady: na každém senzoru 3 výpadky po 1–3 h (řádky chybí), 2 % odlehlých hodnot `T`
(skok o ±15 °C; skutečný počet vypíše generátor) a 1 % zástupných hodnot `-999` v náhodném
sloupci `T`, `RH` nebo `p`.
