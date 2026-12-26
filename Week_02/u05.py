"""5. 🚫 Debugger: největší společný dělitel"""


def gcd(a, b):
    # Eukleidův algoritmus pro největší společný dělitel
    u = a
    w = b
    while w != 0:
        r = u % w
        u = w
        w = r
    return u


a = 2 * 2 * 3 * 5 * 7 * 11 * 13
b = 2 * 3 * 3 * 7 * 17
print(a, b, gcd(a, b))
