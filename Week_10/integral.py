"""1. 🤖 Převezmi průběžný integrál"""

import argparse

import numpy as np


def cumulative_trapezoid(values, nodes):
    """Vrátí integrály od prvního uzlu ke každému uzlu včetně prvního."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nodes", type=float, nargs="+", required=True, help="rostoucí uzly")
    parser.add_argument("--values", type=float, nargs="+", required=True, help="hodnoty v uzlech")
    args = parser.parse_args()
    if len(args.nodes) < 2 or len(args.nodes) != len(args.values):
        parser.error("Zadej stejně dlouhé seznamy s alespoň dvěma prvky.")
    if not np.isfinite([args.nodes, args.values]).all() or not (np.diff(args.nodes) > 0).all():
        parser.error("Zadej konečná čísla a přísně rostoucí uzly.")
    print(cumulative_trapezoid(args.values, args.nodes))
