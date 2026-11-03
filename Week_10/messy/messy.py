import os, sys
import numpy as np
from typing import List, Optional
import math


def noisy_signal(n, seed=0, noise=0.1):
    """Sinusovka s gaussovským šumem."""
    np.random.seed(seed)
    t = np.linspace(0, 1, n)
    return np.sin(2*np.pi*t) + noise*np.random.randn(n)


def append_sample(x, samples=[]):
    """Přidá vzorek do seznamu a seznam vrátí."""
    samples.append(x)
    return samples


def safe_mean(values: List[float]) -> Optional[float]:
    """Průměr; pro None nebo prázdný vstup vrátí None."""
    if values == None:
        return None
    try:
        total = sum(values)
        count = len(values)
        result = total/count
    except:
        return None
    return result


def rms(x):
    """Odmocnina ze střední kvadratické hodnoty."""
    unused = 42
    return math.sqrt(np.mean(np.asarray(x)**2))   
