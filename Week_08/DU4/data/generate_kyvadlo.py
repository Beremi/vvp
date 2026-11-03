"""Vygeneruje syntetické „měření“ tlumeného kyvadla pro DU4.

Model (malé výchylky, lineární tlumení)::

    theta(t) = A * exp(-gamma * t) * cos(omega * t + phi) + c + šum,

kde šum je normální s nulovou střední hodnotou a směrodatnou odchylkou ``sigma``.
Data jsou reprodukovatelná: stejné parametry a stejné semínko dají bajtově
stejný soubor.

Použití (ze složky ``DU4``)::

    python data/generate_kyvadlo.py                  # výchozí data -> data/kyvadlo_mereni.csv
    python data/generate_kyvadlo.py --seed 7 --out jina_data.csv --gamma 0.2

Soubor má hlavičku ``t,theta`` (čas v sekundách, úhel v radiánech).
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

DEFAULTS = {
    "A": 0.25,
    "gamma": 0.15,
    "omega": 3.13,
    "phi": 0.1,
    "c": 0.02,
    "sigma": 0.01,
    "t_max": 15.0,
    "n": 400,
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
    """Vrátí dvojici polí ``(t, theta)`` délky ``n`` (rovnoměrné časy na [0, t_max])."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0.0, t_max, n)
    theta = A * np.exp(-gamma * t) * np.cos(omega * t + phi) + c
    theta = theta + sigma * rng.standard_normal(n)
    return t, theta


def write_csv(path: Path, t: np.ndarray, theta: np.ndarray) -> None:
    """Zapíše data do CSV s hlavičkou ``t,theta`` (pevný formát -> deterministický soubor)."""
    lines = ["t,theta"]
    lines += [f"{ti:.6f},{yi:.8f}" for ti, yi in zip(t, theta, strict=True)]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    for name, value in DEFAULTS.items():
        parser.add_argument(f"--{name.replace('_', '-')}", type=type(value), default=value)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("kyvadlo_mereni.csv"),
        help="výstupní soubor (výchozí data/kyvadlo_mereni.csv vedle skriptu)",
    )
    args = parser.parse_args(argv)
    params = {name: getattr(args, name) for name in DEFAULTS}
    t, theta = generate(**params)
    write_csv(args.out, t, theta)
    print(f"Zapsáno {len(t)} řádků do {args.out}")


if __name__ == "__main__":
    main()
