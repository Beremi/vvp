"""Generátor syntetických dat ``senzory.csv`` pro doplněk 09x (pandas 3).

Tři senzory teploty (T), relativní vlhkosti (RH) a tlaku (p) měří po 5 minutách
10 dní. Data záměrně obsahují typické vady měřených dat:

- 3 výpadky (chybějící řádky) po 1–3 h na každém senzoru,
- 2 % odlehlých hodnot teploty (skok o ±15 °C),
- 1 % zástupných hodnot ``-999`` (v náhodně vybraném sloupci T, RH nebo p).

Spuštění (z libovolného adresáře)::

    uv run python Week_09/data/generate_senzory.py

Skript je deterministický (seed 2027): opakované spuštění vytvoří bajtově stejný
soubor. Na konec vypíše skutečný počet odlehlých hodnot; doplněk 09x (§4) ho
porovnává s počtem hodnot, které najde z-skóre.
"""

from pathlib import Path

import numpy as np
import pandas as pd

SEED = 2027
START = "2026-03-01 00:00"
N_DAYS = 10
STEP_MIN = 5
OUTLIER_FRACTION = 0.02
PLACEHOLDER_FRACTION = 0.01
PLACEHOLDER = -999.0
OUT = Path(__file__).with_name("senzory.csv")

# senzor: (průměrná T [°C], amplituda denního cyklu [°C], průměrná RH [%], posun tlaku [hPa])
SENSORS = {
    "S1": (21.0, 1.0, 45.0, 0.0),
    "S2": (16.0, 2.5, 60.0, -1.5),
    "S3": (8.0, 3.5, 75.0, -4.0),
}


def make_sensor(rng: np.random.Generator, name: str, times: pd.DatetimeIndex) -> pd.DataFrame:
    """Vyrobí čistá data jednoho senzoru a vyřízne z nich tři výpadky."""
    t_mean, amp, rh_mean, dp = SENSORS[name]
    hours = (times - times[0]) / pd.Timedelta(hours=1)
    days = np.asarray(hours) / 24.0
    phase = 2 * np.pi * (days - 0.375)  # minimum kolem 3:00, maximum kolem 15:00
    n = len(times)
    temp = t_mean + amp * np.sin(phase) + rng.normal(0.0, 0.3, n)
    rh = rh_mean - 2.5 * amp * np.sin(phase) + rng.normal(0.0, 1.0, n)
    pres = 1013.0 + dp + 4.0 * np.sin(2 * np.pi * days / 5.0) + rng.normal(0.0, 0.2, n)
    df = pd.DataFrame({"cas": times, "senzor": name, "T": temp, "RH": rh, "p": pres})

    # tři výpadky po 1–3 h, ne na okrajích (1. až 9. den) a navzájem se nepřekrývající
    keep = np.ones(n, dtype=bool)
    per_day = 24 * 60 // STEP_MIN
    starts = np.sort(rng.choice(np.arange(1, N_DAYS - 1), size=3, replace=False)) * per_day
    for s in starts:
        offset = rng.integers(0, per_day // 2)
        length = rng.integers(12, 37)  # 12–36 vzorků = 1–3 h
        keep[s + offset : s + offset + length] = False
    return df[keep].reset_index(drop=True)


def main() -> None:
    rng = np.random.default_rng(SEED)
    times = pd.date_range(START, periods=N_DAYS * 24 * 60 // STEP_MIN, freq=f"{STEP_MIN}min")
    df = pd.concat([make_sensor(rng, name, times) for name in SENSORS], ignore_index=True)
    n = len(df)

    # odlehlé hodnoty teploty: ±15 °C
    n_out = round(OUTLIER_FRACTION * n)
    out_idx = rng.choice(n, size=n_out, replace=False)
    df.loc[out_idx, "T"] += rng.choice([-15.0, 15.0], size=n_out)

    # zástupné hodnoty -999 (jen v řádcích bez odlehlé hodnoty)
    free = np.setdiff1d(np.arange(n), out_idx)
    n_ph = round(PLACEHOLDER_FRACTION * n)
    ph_idx = np.sort(rng.choice(free, size=n_ph, replace=False))
    ph_col = rng.choice(["T", "RH", "p"], size=n_ph)
    for col in ("T", "RH", "p"):
        df.loc[ph_idx[ph_col == col], col] = PLACEHOLDER

    df["T"] = df["T"].round(2)
    df["RH"] = df["RH"].round(1)
    df["p"] = df["p"].round(1)
    df.to_csv(OUT, index=False, date_format="%Y-%m-%d %H:%M", lineterminator="\n")

    print(f"Zapsáno: {OUT.name} ({n} řádků, {OUT.stat().st_size / 1e3:.0f} kB)")
    print(f"Skutečný počet odlehlých hodnot T: {n_out}")
    print(f"Zástupné hodnoty -999: {n_ph} (T: {(ph_col == 'T').sum()})")


if __name__ == "__main__":
    main()
