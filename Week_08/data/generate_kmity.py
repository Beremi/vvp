"""Vygeneruje syntetická „měření“ tlumených kmitů pro cvičení 8 (úloha 3.3).

Model (malé výchylky, lineární tlumení)::

    y(t) = A * exp(-gamma * t) * cos(omega * t + phi) + c + šum,

kde šum je normální s nulovou střední hodnotou a směrodatnou odchylkou ``sigma``.
Data jsou reprodukovatelná: stejné parametry a stejné semínko dají bajtově
stejný soubor.

Použití (ze složky ``Week_08``)::

    python data/generate_kmity.py                  # výchozí data -> data/kmity.csv
    python data/generate_kmity.py --seed 7 --out tmp/jina_data.csv --gamma 0.2

Soubor má hlavičku ``t,y`` (čas v sekundách, výchylka v metrech).
Skutečné parametry jsou ve slovníku ``DEFAULTS`` – kontrola v cvičení je používá.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

DEFAULTS = {
    "A": 1.3,
    "gamma": 0.25,
    "omega": 4.0,
    "phi": 0.3,
    "c": 0.1,
    "sigma": 0.05,
    "t_max": 10.0,
    "n": 200,
    "seed": 2027,
}


def generate(
    *,
    A: float,
    gamma: float,
    omega: float,
    phi: float,
    c: float,
    sigma: float,
    t_max: float,
    n: int,
    seed: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Vrátí dvojici polí ``(t, y)`` délky ``n`` (rovnoměrné časy na [0, t_max])."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0.0, t_max, n)
    y = A * np.exp(-gamma * t) * np.cos(omega * t + phi) + c
    y = y + sigma * rng.standard_normal(n)
    return t, y


def write_csv(path: Path, t: np.ndarray, y: np.ndarray) -> None:
    """Zapíše data do CSV s hlavičkou ``t,y`` (pevný formát -> deterministický soubor)."""
    lines = ["t,y"]
    lines += [f"{ti:.6f},{yi:.8f}" for ti, yi in zip(t, y, strict=True)]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    for name, value in DEFAULTS.items():
        parser.add_argument(f"--{name.replace('_', '-')}", type=type(value), default=value)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("kmity.csv"),
        help="výstupní soubor (výchozí data/kmity.csv vedle skriptu)",
    )
    args = parser.parse_args(argv)
    params = {name: getattr(args, name) for name in DEFAULTS}
    t, y = generate(**params)
    write_csv(args.out, t, y)
    print(f"Zapsáno {len(t)} řádků do {args.out}")


if __name__ == "__main__":
    main()
