# DU4 · Kyvadlo: simulace a měření

**🤝 Režim: AI s ověřením.** · 10 b + 2 b bonus · odevzdání v neděli 10. týdne · odhad práce 4–6 h

Asistent smí psát kód. Nejdřív mu napiš Kontext · Úkol · Omezení · Ověření, potom výsledek ověř nezávisle a vyplň oddíl **Použití AI** přímo v řešení. Každý převzatý řádek dokážeš vysvětlit bez AI.

## Práce v terminálu

V kořeni `vvp-DU` zkopíruj zadání jen jednou. Příkazy spusť v kontejneru kurzu.

```bash
test -e DU4 || cp -r kurz/Week_08/DU4 .
cd DU4
python du4.py
python check.py
```

Doplň [du4.py](du4.py) v místech `raise NotImplementedError("TODO")`. Zachovej názvy a parametry funkcí i tříd. První příkaz s Pythonem spustí výpočty a experimenty, druhý načte tvé funkce v novém procesu. Zpočátku se zastaví u nehotové části. Po každé změně soubor ulož a spusť kontroly znovu. Neměň [check.py](check.py), data ani tolerance. Přidej vlastní nezávislý případ. Vyučující ověří i další vstupy.

Odhady, tabulky, odpovědi a **Použití AI** piš do [zapis.md](zapis.md). Uveď i práci bez AI. Výstupy v `tmp/` se neodevzdávají, musí jít znovu vytvořit. Před odevzdáním spusť oba příkazy a projdi `git diff`. Volitelnou část zapneš pomocí `python du4.py --bonus`.

Experimenty ve skriptu mají následující rozhraní. Každá funkce vytvoří požadovaný výstup a vrátí hodnoty pro kontrolu.

- `energy_study()` → `times, sol, energies`
- `period_study()` → `periods`
- `error_study()` → `errors_by_method`
- `fit_study()` → `params`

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

Základy fyziky popisují kyvadlo úhlem a úhlovou rychlostí. Tady dostaneš jejich rychlost změny jako hotový model a použiješ `solve_ivp`; teorii diferenciálních rovnic nepotřebuješ.

Pro netlumené kyvadlo ověříš zachování energie a u malého úhlu porovnáš periodu se známým přibližným vzorcem. Nakonec jednoduchým modelem proložíš měření.

## 1. Stav, simulace a energie

Stav je `y=[theta, omega]`: úhel [rad] a úhlová rychlost [rad/s]. Dodaný model je $[\theta',\omega']=[\omega,-(g/L)\sin\theta-\gamma\omega]$; `gamma` určuje tlumení.

Doplň `pendulum_rhs`, `simulate` a `energy` ve skriptu. `simulate` předá argumenty do `solve_ivp` a vrátí jeho výsledek. Energie na jednotku hmotnosti je $E=L^2\omega^2/2+gL(1-\cos\theta)$.
V `energy_study()` pro `gamma=0` pusť kyvadlo z klidu z úhlu `1.0` do času `20.0`. Použij 1001 rovnoměrných časů a `rtol=1e-10`. Vykresli úhel a relativní změnu energie.

**Zadání před implementací.** Zapiš je i při práci bez AI. Smíš převzít celý návrh kódu. Model, nezávislé očekávání a interpretaci piš ty. Vyber délku jinou než jeden metr a stav, v němž se vliv délky projeví. Jak bys odhalil/a vynechaný faktor $1/L$, i kdyby graf vypadal správně?

Vstupy a jednotky … · požadovaný výstup a jeho tvar … · nedotknutelné části … · vlastní očekávání a přesnost …

*Tvoje odpověď:* Proč je energie nezávislá kontrola? Co její přibližné zachování ještě nezaručuje?

## 2. Perioda z událostí

Doplň `period_numeric(theta0, g=…, L=…)`: událost vrátí `theta` a vybírá průchod zdola nahoru. Rozdíl časů dvou takových průchodů je perioda. Použij dostatečně dlouhý interval a jemné tolerance.

Pro malé úhly znáš přibližný vzorec $T_0=2\pi\sqrt{L/g}$; je to kontrola z fyziky, žádné speciální funkce nepotřebuješ. Pro úhly 0.01, 0.5, 1 a 2 rad vypiš periodu a poměr `T/T0`.
Kontrola pro úhel `0.01` dovolí relativní rozdíl `1e-4`, protože vzorec je aproximace malého kmitu.

*Tvoje odpověď:* Proč nelze odečíst libovolné dva po sobě jdoucí průchody nulou? Co pozoruješ při větším počátečním úhlu?

## 3. Eulerova metoda a RK4

Doplň `euler_step` a `rk4_step` podle výkladu v bloku 8. Připravená funkce `integrate_fixed` vrátí časy a pole stavů, ve kterém každý řádek odpovídá jednomu času.

Ve funkci `error_study()` porovnej obě metody pro $y'=-y$, $y(0)=1$. Pro kroky `0.2, 0.1, 0.05, 0.025` změř absolutní chybu v čase 2 vůči $e^{-2}$. Vrať slovník `errors_by_method` s klíči `"Euler"` a `"RK4"` a poli chyb ve stejném pořadí jako kroky. Vypiš pozorované řády a rozhodni, jestli menší krok pomohl. Teoretické odvození se nevyžaduje.

*Tvoje odpověď:* Jak se liší cena jednoho kroku a pokles chyby u obou metod?

## 4. Měřené kmity a rezidua

V `data/kyvadlo_mereni.csv` jsou čas v sekundách a úhel v radiánech. V `model` popiš průběh funkcí $A e^{-\gamma t}\cos(\omega t+\varphi)+c$. Parametr $\gamma$ zde popisuje pokles amplitudy. Nezaměňuj ho se stejně označeným koeficientem v pohybové rovnici.

V `fit_measurement` použij `scipy.optimize.curve_fit` a připravenou úpravu parametrů `normalise_parameters`. Vrať dvojici upravených parametrů a odmocnin diagonály kovarianční matice. Statistický rozbor není potřeba. Funkce má přijmout také jiné počáteční odhady.

Ve `fit_study()` načti měření, zvol `p0=[0.25, 0.1, 3.0, 0.0, 0.0]` a vrať nalezené parametry. Vykresli měření s proloženou křivkou a zvlášť rezidua. Kontrolní skript porovná odhad také s parametry předem známého umělého průběhu.

*Tvoje odpověď:* Vidíš v reziduích pravidelnou strukturu? Co se stane při jiném rozumném `p0`?

## 5. Ověření

Uveď dvě konkrétní zkoušky nezávislé na implementaci. U každé napiš očekávání, jeho zdroj, toleranci s důvodem, skutečný výsledek a chybu, kterou by zkouška mohla přehlédnout. Využij už provedené běhy.

1. Jiná délka …
2. Energie nebo perioda …

**Při převzetí cizí funkce** `integrate_fixed` rozliš požadovaný a skutečný krok. Pro interval od 0 do 1 s a požadavek 0,03 s předem rozhodni, jestli je důležitější zasáhnout konec intervalu, nebo dodržet přesně každý krok. Podívej se na poslední čas a rozestup výstupních bodů. Co tato funkce zaručuje a jaký údaj patří do grafu chyby?

Moje rozhodnutí a pozorování …

## Bonus (+2 b): tlumení a energie

Pro počáteční úhel `1.2` a nulovou rychlost porovnej simulaci bez tlumení a s `gamma=0.3` na intervalu `[0,10]`. Vykresli obě energie. U tlumeného pohybu zkontroluj, že energie neroste (dovol absolutní numerickou odchylku `1e-9`). Napiš, proč tady zachování energie není vhodná kontrola.

*Tvoje interpretace:*

## Příprava na obhajobu

Bez AI vysvětlíš například:
- Jaký tvar má `sol.y` a kde je vektor stavu?
- Proč při měření periody vybíráš jeden směr průchodu nulou?
- Co kontroluje energie a co změna tolerance?
- Jak bys poznal/a, že fit sice doběhl, ale nevystihuje měření?

- Co bys u výpočtu periody zkontroloval/a po změně délky? Jak rozeznáš chybu ve fyzice od nepřesnosti integrace?

## Použití AI

Zapiš nástroj a model, pokud ho znáš, zkrácený prompt, co jsi převzal/a či upravil/a a kterou vlastní kontrolou jsi výsledek ověřil/a. Když AI nepoužiješ, napiš „Nepoužil/a jsem AI.“

| Datum | Nástroj / model | K čemu a zkrácený prompt | Převzato / upraveno / odmítnuto | Jak ověřeno |
|---|---|---|---|---|
| … | … | … | … | … |

Co sis z úkolu odnesl/a (doplň tři krátké věty):
- Rozumím teď lépe …
- Nejvíc mi pomohla kontrola …
- Příště bych změnil/a …
