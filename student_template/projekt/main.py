"""Spusť numerickou studii a vytvoř grafy v zadané složce."""

import argparse
from pathlib import Path


def compute():
    """Doplň vstupní parametry podle tématu a vrať výsledek vlastního algoritmu."""
    raise NotImplementedError("TODO: vlastní výpočet")


def reference():
    """Pro stejné vstupy vrať nezávislý výsledek pro srovnání."""
    raise NotImplementedError("TODO: knihovní reference")


def report(result, comparison, output_dir):
    """Vypiš čísla s jednotkami a ulož grafy do output_dir."""
    raise NotImplementedError("TODO: grafy a odpověď zadavateli")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("tmp"), help="složka grafů")
    # Sem přidej argumenty pro vstupy svého modelu a jejich jednotky.
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report(compute(), reference(), args.output_dir)


if __name__ == "__main__":
    main()
