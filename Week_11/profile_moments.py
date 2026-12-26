"""Změř čas a přečti profil referenční funkce."""

import numpy as np
import workload
from line_profiler import LineProfiler

from vvp.bench import bench

rng = np.random.default_rng(42)


# Krok 1: změř a profiluj slow_moments (bench, LineProfiler na 300 bodech).
P_small = rng.random((300, 3))
print(f"bench, n = 300: {bench(workload.slow_moments, P_small, 0.1, repeat=3) * 1e3:.1f} ms")
lp = LineProfiler(workload.slow_moments)
lp.runcall(workload.slow_moments, P_small, 0.1)
lp.print_stats(output_unit=1e-3)
