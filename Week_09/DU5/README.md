# DU5 · Řídká matice ze sousedů

**🤝 Režim: AI s ověřením.** · 10 b + 2 b bonus · odevzdání v neděli 12. týdne · odhad práce 4–6 h

Asistent smí psát kód. Nejdřív mu napiš Kontext · Úkol · Omezení · Ověření, potom výsledek ověř nezávisle a vyplň oddíl **Použití AI** přímo v řešení. Každý převzatý řádek dokážeš vysvětlit bez AI.

## Práce v terminálu

V kořeni `vvp-DU` zkopíruj zadání jen jednou. Příkazy spusť v kontejneru kurzu.

```bash
test -e DU5 || cp -r kurz/Week_09/DU5 .
cd DU5
python du5.py
python check.py
```

Doplň [du5.py](du5.py) v místech `raise NotImplementedError("TODO")`. Zachovej názvy a parametry funkcí i tříd. První příkaz s Pythonem spustí výpočty a experimenty, druhý načte tvé funkce v novém procesu. Zpočátku se zastaví u nehotové části. Po každé změně soubor ulož a spusť kontroly znovu. Neměň [check.py](check.py), data ani tolerance. Přidej vlastní nezávislý případ. Vyučující ověří i další vstupy.

Odhady, tabulky, odpovědi a **Použití AI** piš do [zapis.md](zapis.md). Uveď i práci bez AI. Výstupy v `tmp/` se neodevzdávají, musí jít znovu vytvořit. Před odevzdáním spusť oba příkazy a projdi `git diff`. Volitelnou část zapneš pomocí `python du5.py --bonus`.

Experimenty ve skriptu mají následující rozhraní. Každá funkce vytvoří požadovaný výstup a vrátí hodnoty pro kontrolu.

- `matrix_study()` → `n, A`
- `solve_study()` → `x, relative_residual`
- `evolution_study()` → `history`

- Během semestru ústně obhájíš alespoň jeden DU (5 minut v bloku, bez AI). Uměj svůj postup vysvětlit a drobně změnit.

- Bonus nahrazuje ztracené body; za všechny DU získáš nejvýš 50 b.

### Hodnocení (10 b + 2 b)

| Část | Body |
|---|---|
| Správnost výsledků: kontroly v `check.py` a skrytá kontrola vyučujícího | 5 b |
| Ověření, grafy a komentáře | 4 b |
| Přehlednost řešení a Použití AI | 1 b |
| Dobrovolné rozšíření v oddílu Bonus | +2 b |

## Motivace

Na čtvercové mřížce sleduješ jednu hodnotu v každé buňce. Vyrovnávání mezi sousedy si představ jako postupné rozlévání tepla; přes okraj nic nepřidáváme ani neodebíráme.

Buňky čísluj `p=i*n+j`. Matice `L` má na diagonále počet existujících sousedů a na jejich pozicích −1. Sestav `A=I+eps*L`, kde `eps>0` je síla vyrovnávání, a řeš `A @ x = u`. Odvozování diferenciální rovnice nepotřebuješ.

### Od mřížky k matici

![Číslování buněk a sousedé](mrizka.png)

Každý řádek `A` má na diagonále `1+eps*počet_sousedů` a u sousedů `-eps`. Roh má dva sousedy, hrana tři a vnitřní buňka čtyři (pro mřížku alespoň `2×2`). Jediná buňka nemá žádného souseda.

Pro `n=3` je níže zadaná ruční reference. Na velkou matici použij `spy`, nikoli `.toarray()`.

## 1. Sestavení cyklem

Doplň `assemble_loop(n, eps)`. Vytvoř `lil_array`, projdi buňky, zkontroluj existenci každého ze čtyř sousedů, zapiš jeho příspěvek a vrať CSR.

Pro `n=3`, `eps=0.1` porovnej výsledek s ruční referencí. Vykresli strukturu pro `n=30` a napiš, proč se na konci řádku mřížky nesmí přidat vazba na začátek dalšího.

**Zadání před implementací.** Smíš převzít celý návrh kódu. Předem nakresli malou mřížku, vyber poslední buňku jednoho řádku a mimo chat si ponech kontrolní vstup s jedničkou právě tam a nulami jinde. V návrhu ověř, které složky se mohou změnit jediným násobením maticí (bez řešení soustavy).

Vstupy a typ matice … · pravidlo sousedství … · zakázané změny … · očekávaný účinek na konkrétní pozici …

*Tvoje vysvětlení indexů:*

## 2. Stejná matice z polí indexů

Doplň `assemble_vectorized(n, eps)` pomocí COO, bez cyklu přes všechny buňky:
1. Vytvoř `idx=np.arange(n*n).reshape(n,n)`.
2. Vyber dvojice sousedů z řezů `idx[:, :-1]`, `idx[:, 1:]` a `idx[:-1, :]`, `idx[1:, :]`.
3. Za dvojici `(p,q)` přidej `-eps` na `(p,q)` i `(q,p)`; počet výskytů indexu v dvojicích dá počet sousedů (`np.bincount`).
4. Přidej diagonálu `1+eps*počet_sousedů`, sestav COO a převeď na CSR.

Porovnej obě sestavení i pro `n=1`. Rychlostní limit není součástí úkolu; důležitá je správná matice.

## 3. Vlastnosti jako kontrola

Pro `n=20`, `eps=0.3` ověř symetrii, součet každého řádku 1 a počet nenulových hodnot `n*n+4*n*(n-1)`. Součet řádku si zdůvodni z příspěvků sousedů, vzorec pro počet hodnot z diagonály a vodorovných i svislých vazeb.

Proč z těchto vlastností čekáš, že se při řešení zachová součet hodnot? Stačí argument z lineární algebry nebo vysvětlení na malé mřížce.

*Tvoje zdůvodnění součtu řádků a zachování součtu hodnot:*

## 4. Řešení soustavy

Doplň `solve_step(A, u)` pomocí `spsolve`. Vstup `u` může být vektor nebo mřížka; výsledek vrať ve stejném tvaru.
Pro dodaný horký čtverec na mřížce `40×40` použij `eps=0.5`, vykresli vstup a řešení se společnou škálou a vypiš relativní reziduum. Na malé matici porovnej s hustým `np.linalg.solve`; to je nezávislá kontrola řešiče, nikoli sestavení.

*Tvoje interpretace:* Kde se hodnoty po vyrovnání změnily nejvíc? Proč samotné malé reziduum neověřuje pravidlo sousedů?

## 5. Opakované vyrovnávání

Doplň `simulate(n, eps, u0, n_steps)`: matici sestav a rozlož pomocí `splu` jen jednou. V každém kroku použij `lu.solve`. Vrať pole tvaru `(n_steps+1, n, n)` včetně vstupu.

Na stejném vstupu jako v části 4 proveď 30 kroků s `eps=0.5`. Vykresli kroky 0, 1, 10 a 30 se společnou škálou. Zkontroluj součet všech hodnot a sleduj, zda maximum neroste a minimum neklesá. Není třeba dokazovat teorii tohoto jevu.

*Tvoje odpověď:* Proč rozkládáš matici jen jednou? Co by se změnilo, kdybys mezi kroky změnil/a `eps`?

## 6. Ověření

Popiš tři nezávislé kontroly, které jsi skutečně provedl/a: ruční referenci, hustý řešič na malé úloze, zachování konstanty nebo součtu. U každé napiš toleranci a její důvod.

Porovnání dvou sestavení je užitečné, ale oba postupy mohou mít stejnou chybu v zadání sousedů. Vysvětli, kterou kontrolou jsi toto riziko ošetřil/a.

*Tvoje odpověď:*

Jednou z kontrol může být impuls z úvodu. Agent navrhl spojit poslední buňku v řádku s první v následujícím řádku a upravit obě diagonály tak, aby součty řádků zůstaly stejné. Rozhodni, které existující zkoušky by takovou změnu zaznamenaly. Dolož rozhodnutí očekáváním a výsledkem pro svůj vstup.

## Bonus (+2 b): jiná síla vyrovnávání

Pro stejnou mřížku `20×20` a stejný počáteční čtverec porovnej jeden krok s `eps=0.1`, `1.0` a `10.0`. Nakresli výsledky se společnou škálou a vypiš jejich minima, maxima a součty. Ověř součet proti vstupu (`rtol=1e-10`) a jednou větou popiš vliv `eps`.

*Tvoje interpretace:*

## Příprava na obhajobu

Bez AI vysvětlíš například:
- Jak z indexů `(i,j)` získáš řádek matice a kde hledáš sousedy?
- Proč se u jediné buňky nic nevyrovnává?
- Co kontroluje reziduum a co ruční referenční matice?
- Proč se zachovává součet hodnot a k čemu je jeden rozklad pro více kroků?

- Které chybné propojení může zachovat součet hodnot? Jak bys ho odhalil/a bez husté matice?

## Použití AI

Zapiš nástroj a model, pokud ho znáš, zkrácený prompt, co jsi převzal/a či upravil/a a kterou vlastní kontrolou jsi výsledek ověřil/a. Když AI nepoužiješ, napiš „Nepoužil/a jsem AI.“

| Datum | Nástroj / model | K čemu a zkrácený prompt | Převzato / upraveno / odmítnuto | Jak ověřeno |
|---|---|---|---|---|
| … | … | … | … | … |

Co sis z úkolu odnesl/a (doplň tři krátké věty):
- Rozumím teď lépe …
- Nejvíc mi pomohla kontrola …
- Příště bych změnil/a …
