# AI log – DU5

**Jméno:** …  **Režim:** 🤝  **Hlavní nástroje:** např. GitHub Copilot (Student, auto model), Microsoft 365 Copilot Chat

Jeden řádek = jedno podstatné použití AI. „Nepoužil/a jsem AI.“ je platný záznam.
Sloupec **„Jak ověřeno“** musí říct, čím jsi výsledek zkontroloval/a nezávisle na AI
(referenční matice, porovnání s hustou maticí, přesná vlastní čísla, zákon zachování, …).
Jak vyplnit sloupce: `docs/AI_LOG_sablona.md`; pravidla: `docs/pravidla_AI.md`.

| Datum | Nástroj / model | K čemu | Klíčový prompt (zkráceně) | Výsledek | Jak ověřeno |
|---|---|---|---|---|---|
| *(příklad – smaž)* 2027-04-20 | Copilot Chat (Ask), auto | kód | „`assemble_vectorized(n, eps)`: dvojice sousedů z `idx = np.arange(n*n).reshape(n, n)`, `coo_array`, bez cyklů přes buňky, jen *array* API“ | upraveno: asistent použil `csr_matrix` a `A * x` | `reference_3x3(0.1)`, shoda s `assemble_loop` pro n = 1…12, řádkové součty 1 |
|  |  |  |  |  |  |

## Co jsem se naučil/a o práci s AI (3 řádky)

1. …
2. …
3. …
