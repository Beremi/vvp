# AI log – šablona

AI log je záznam o tom, jak jsi při práci použil/a AI. Splňuje povinnost přiznat použití AI
(čl. 4 odst. 2 pravidel VŠB-TUO, viz [pravidla AI](pravidla_AI.md)) a vyučující z něj hodnotí,
**jak jsi výsledky ověřoval/a**.

- **DU4, DU5 a projekt:** zkopíruj šablonu níže do `AI_LOG.md` ve složce úkolu (`DU4/AI_LOG.md`, `projekt/AI_LOG.md`).
- **Úlohy 🤖 na cvičení (bloky 10 a 11):** `AI_LOG.md` ve složce úlohy (např. `cviceni/Week_10/numkit_agent/AI_LOG.md`)
  a k tomu řádek „Použití AI“ v buňce úlohy.
- **Úlohy 🤝 na cvičení:** soubor nevedeš; stačí jeden řádek v buňce úlohy
  `Použití AI: <nástroj/model> · <k čemu> · <převzato/upraveno/odmítnuto> · <jak ověřeno>`.
- **DU1–DU3 (režim 🧑‍🏫):** místo souboru stačí poslední buňka v `zadani.ipynb` (viz konec stránky).
- Zapisuj průběžně, ne až před odevzdáním. Jeden řádek = jedno podstatné použití
  (ne každá drobná otázka).

---

```markdown
# AI log – <DU4 / DU5 / projekt>

**Jméno:** …  **Režim:** 🤝 / 🤖  **Hlavní nástroje:** např. GitHub Copilot Free (Auto), Microsoft 365 Copilot Chat

| Datum | Nástroj / model | K čemu | Klíčový prompt (zkráceně) | Výsledek | Jak ověřeno |
|---|---|---|---|---|---|
| 2027-04-02 | Copilot Chat (Plan) · model z odpovědi | spec | „Navrhni plán pro … zatím nic needituj“ | upraveno: vyřadil/a jsem krok 3 (zbytečná třída) | plán jsem porovnal/a se zadáním |
| 2027-04-02 | Copilot (Agent) | kód | „Implementuj `simpson(f, a, b, n)`, testy neměň“ | převzato | vlastní testy: ∫₀^π sin = 2, pozorovaný řád 3,98 |
| 2027-04-03 | Copilot (Agent) | test | agent navrhl `rtol=1e-3` | **odmítnuto** | chyba byla v kódu (n lichý), opraveno ručně, test s `rtol=1e-10` prošel |

## Co jsem se naučil/a o práci s AI (3 řádky)

1. …
2. …
3. …
```

---

## Jak vyplnit sloupce

| Sloupec | Co tam patří |
|---|---|
| **Nástroj / model** | Nástroj a režim (Copilot Chat Ask/Agent, Copilot CLI, ChatGPT Study Mode, …). Model, který Copilot ukáže po najetí myší na odpověď (*Auto* ho vybírá sám a pokaždé jinak). |
| **K čemu** | Jedno z: *spec* (zadání, plán), *kód*, *vysvětlení*, *test*, *review*, *ladění*, *text* (jazyková úprava). |
| **Klíčový prompt** | Jedna věta nebo zkrácená citace. Celý přepis konverzace nepiš. |
| **Výsledek** | *převzato* / *upraveno* (co a proč) / *odmítnuto* (proč). |
| **Jak ověřeno** | Konkrétní nezávislá kontrola: analytická hodnota, řád konvergence, invariant, srovnání se SciPy, vlastní test, review diffu podle checklistu. **„Vypadalo to dobře“ ani „testy prošly“ (pokud je psal stejný agent) není ověření.** |

**Dobrý záznam:** „Agent napsal `diffusion_matrix`; ověřeno: matice je symetrická, součty řádků
uvnitř jsou 0, vlastní čísla sedí s analytickým vzorcem na 1e-12; přijato po úpravě dtype na float64.“

**Nepoužitelný záznam:** „Použil jsem ChatGPT na kód, fungovalo to.“

„**Nepoužil/a jsem AI.**“ je platný záznam. Napiš ho do logu, ať je jasné, že jsi na log nezapomněl/a.

---

## DU1–DU3: buňka „Použití AI“

Poslední markdownová buňka v `zadani.ipynb`:

```markdown
## Použití AI

V režimu tutora jsem se ptal/a Microsoft 365 Copilot Chatu, proč `x = x + [1]` a `x += [1]` dávají
u sdíleného seznamu různý výsledek, a nechal/a jsem si vysvětlit traceback `TypeError` v úloze 2.
Kód jsem psal/a sám/sama.
```
