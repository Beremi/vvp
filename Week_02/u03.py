"""3. 🤝 Prvních n prvočísel"""

if not __debug__:
    raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")


def is_prime(k):
    """Je k prvočíslo?"""
    raise NotImplementedError("TODO")


def first_primes(n):
    """Seznam prvních n prvočísel."""
    raise NotImplementedError("TODO")


print(first_primes(10))

# --- Kontrola ---
assert [k for k in range(20) if is_prime(k)] == [2, 3, 5, 7, 11, 13, 17, 19], (
    "is_prime nesedí pro čísla 0–19 (pozor na 0, 1 a 2)."
)
assert first_primes(10) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], "first_primes(10) nesedí."
assert first_primes(0) == [], "first_primes(0) má vrátit prázdný seznam."
print("OK")
