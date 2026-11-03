"""Ukázková úloha se třemi různými úzkými místy (Týden 12, notebook 12a).

Modul je napsaný schválně „neoptimálně“, aby každý profiler měl co ukázat:

1. ``python_hotspot`` – smyčka v čistém Pythonu přes prvky pole
   (čas stráví interpret Pythonu),
2. ``compute_signal`` – transcendentní funkce NumPy na celých polích
   (čas stráví nativní kód NumPy),
3. ``expand`` – ``np.repeat(...).copy()`` vyrábí velká dočasná pole
   (čas i paměť stojí kopírování dat).

Spuštění z terminálu (profil celého programu)::

    python workload.py          # jedno kolo
    python workload.py 3        # tři kola
"""

from __future__ import annotations

import sys

import numpy as np


def make_batches(n_batches: int = 8, rows: int = 500, cols: int = 500, seed: int = 42):
    """Vyrobí seznam náhodných matic (dávek) tvaru ``(rows, cols)``."""
    rng = np.random.default_rng(seed)
    return [rng.random((rows, cols)) for _ in range(n_batches)]


def compute_signal(matrix: np.ndarray) -> np.ndarray:
    """Normalizuje řádky a aplikuje transcendentní funkce (úzké místo č. 2: NumPy)."""
    centered = matrix - matrix.mean(axis=1, keepdims=True)
    scaled = centered / (matrix.std(axis=1, keepdims=True) + 1e-9)
    return np.sin(scaled) + np.sqrt(np.abs(scaled) + 1.0) + np.exp(-(scaled**2))


def expand(features: np.ndarray, repeat: int) -> np.ndarray:
    """Zopakuje každý sloupec `repeat`-krát (úzké místo č. 3: kopírování paměti)."""
    return np.repeat(features, repeat, axis=1).copy()


def python_hotspot(matrix: np.ndarray, width: int) -> list[float]:
    """Pro každý řádek sečte ``v*v / (1 + v)`` přes prvních `width` prvků.

    Úzké místo č. 1: smyčka v čistém Pythonu přes prvky pole NumPy.
    """
    row_scores = []
    for row in matrix:
        acc = 0.0
        for value in row[:width]:
            acc += (value * value) / (1.0 + value)
        row_scores.append(acc)
    return row_scores


def process_batches(batches, repeat: int = 8, width: int = 150, keep_every: int = 2):
    """Zpracuje všechny dávky; vrátí skóre dávek a seznam ponechaných polí."""
    kept = []
    scores = []
    for index, batch in enumerate(batches):
        features = compute_signal(batch)
        expanded = expand(features, repeat)
        row_scores = python_hotspot(expanded, width)
        scores.append(float(np.mean(row_scores)))
        if index % keep_every == 0:
            kept.append(expanded)  # ponecháme si velké pole -> roste paměť
    return np.array(scores), kept


def run(scale: int = 1):
    """Celá úloha: připraví data a `scale`-krát je zpracuje."""
    batches = make_batches()
    all_scores = []
    history = []
    for _ in range(scale):
        scores, kept = process_batches(batches)
        all_scores.append(scores)
        history.extend(kept)
    return np.concatenate(all_scores), history


if __name__ == "__main__":
    scale = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    scores, history = run(scale)
    print(f"Hotovo: {scores.size} skóre, ponecháno {len(history)} polí")
