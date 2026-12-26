"""6. 🚫 Cache prvočísel třikrát"""

import functools
import math

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def is_prime(k):
    return k >= 2 and all(k % d for d in range(2, math.isqrt(k) + 1))


def primes_cached(n, _cache=[2]):  # noqa: B006 (záměrně sdílená cache)
    raise NotImplementedError("TODO")


def make_prime_finder():
    raise NotImplementedError("TODO")


@functools.cache
def nth_prime(k):
    raise NotImplementedError("TODO")


# --- Kontrola ---
first_10 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
leaked = primes_cached(5)
leaked.append(-1)
assert primes_cached(10) == first_10, "Funkce má vracet kopii, změna výsledku nesmí poškodit cache."
finder = make_prime_finder()
assert finder(10) == first_10 and [nth_prime(k) for k in range(1, 11)] == first_10, (
    "Varianty nesouhlasí s prvními deseti prvočísly."
)
assert primes_cached(100)[-1] == nth_prime(100) == finder(100)[-1] == 541, "Sté prvočíslo je 541."
print("OK")
