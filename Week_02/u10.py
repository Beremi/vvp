"""10. 🚫 `is` vs. `==`"""

a, b = [], []
x = None
print(a == b, a is b)
print(x == None, x is None)  # noqa: E711 (linter by tu správně upozornil na == None)
