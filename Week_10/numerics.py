"""Malý modul pro integraci naměřených hodnot (blok 10)."""

import numpy as np


def trapezoid_samples(samples, nodes):
    """Vrátí lichoběžníkový integrál hodnot v zadaných uzlech.

    Parameters
    ----------
    samples : array_like, tvar (n,)
        Naměřené hodnoty; n >= 2.
    nodes : array_like, tvar (n,)
        Odpovídající rostoucí souřadnice.

    Returns
    -------
    float
        Přibližný integrál mezi krajními uzly.
    """
    return float(np.trapezoid(samples, nodes))
