"""Ověř výpočet nezávisle na vykreslení a na předchozích bězích."""

from main import compute, reference


def check_known_case():
    """Zvol malý vstup a odvoď očekávaný výsledek před prvním během."""
    result = compute()
    raise NotImplementedError(f"TODO: porovnej {result!r} s očekáváním a zdůvodni toleranci")


def check_reference():
    """Porovnej stejnou veličinu na stejných datech a zkontroluj také její tvar."""
    result, expected = compute(), reference()
    raise NotImplementedError(f"TODO: porovnej {result!r} s referencí {expected!r}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Spusť Python bez -O, jinak neproběhnou všechny kontroly.")
    check_known_case()
    check_reference()
    # Sem přidej další kontroly podle zadání svého tématu.
    print("OK")
