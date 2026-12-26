"""4. 🤝 Prvočísla: najdi úzké místo"""

import numpy as np
from numba import njit

from vvp.bench import bench

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def eratosthenes_sieve(n):
    sieve = np.ones(n, dtype=np.bool_)
    sieve[:2] = False
    for i in range(2, int(np.sqrt(n)) + 1):
        if sieve[i]:
            sieve[i * i :: i] = False
    return np.flatnonzero(sieve)


def primes_test(n):
    primes = [2]
    i = 3
    while i < n:
        for p in primes:
            if i % p == 0:
                break
            if p > np.sqrt(i):
                primes.append(i)
                break
        i += 2
    return np.array(primes)


np.testing.assert_array_equal(primes_test(1000), eratosthenes_sieve(1000))

# Profil primes_test pro n = 20 000
raise NotImplementedError("TODO")


def primes_test_fast(n):
    raise NotImplementedError("TODO")


# Přelož primes_test_fast a eratosthenes_sieve pomocí @njit, ověř výsledky a změř zrychlení obou.
raise NotImplementedError("TODO")

# --- Kontrola ---
N_PRIMES = 50_000
np.testing.assert_array_equal(primes_test_fast(N_PRIMES), eratosthenes_sieve(N_PRIMES))
speedup_fix = bench(primes_test, N_PRIMES, repeat=1) / bench(primes_test_fast, N_PRIMES, repeat=3)
print(f"zrychlení opravou: {speedup_fix:.1f}×")
assert speedup_fix >= 3, "Oprava má přinést aspoň 3×; co v profilu stálo nejvíc?"
print("OK")
