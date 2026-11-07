# 12 · Projektový týden 1: práce a konzultace

**Blok 12 · 180 min · bez notebooku.** Celý blok pracuješ na projektu (🤖, zadání
[projekt/zadani.md](../projekt/zadani.md)). Dnešní cíl je **milník M2**; vyučující mezitím vede
3minutové stand-upy. V neděli tohoto týdne se odevzdává **DU5**.

| min | Co se děje |
|---|---|
| 0–10 | Úvod: souhrn M1 (kolik CI je zelených, typické problémy), cíl dne = M2, pořadí stand-upů (podle abecedy, vyvěšené). |
| 10–30 | Mini-lekce níže: jak vypadá dobrý `report.ipynb` a dobrá obhajoba. |
| 30–165 | Práce na projektu s Copilotem; souběžně stand-upy (3 min na studenta). |
| 165–180 | Závěr: tři nejčastější problémy ze stand-upů, co odevzdat do neděle pro dřívější obhajobu v bloku 13, DU5. |

## Co je M2 (dnes na cvičení)

- Aspoň **3 testy s orákuly různých typů**, které jsi napsal/a ty: analytické nebo vyrobené řešení,
  řád konvergence, invariant nebo srovnání s referenční knihovnou.
- **První graf konvergence** v `report.ipynb`.
- `AI_LOG.md` s aspoň jednou **žádostí o plán** a jedním **odmítnutým výstupem** agenta.
- Aktualizovaný `projekt/STATUS.md` (šablona v [zadání, §5](../projekt/zadani.md#5-harmonogram-a-konzultace)).

## Stand-up (3 min)

Až na tebe přijde řada, ukážeš:

1. výstup `uv run pytest -q` v `projekt/`,
2. odznak CI (poslední běh),
3. jeden test s orákulem a řekneš, **proč je nezávislý** na implementaci,
4. svůj další krok.

Vyučující tvůj kód neladí; dá ti jeden směr a zapíše 1–2 řádky do tvého `STATUS.md`.

## Pravidla na cvičení

- Agent pracuje jen na souborech `.py`, ke kterým už máš testy. Testy píšeš ty, agent je nemění.
- Před každým krokem agenta `git commit`; po kroku `uv run pytest -q` a `git diff`.
- Rozpočet: jedna krátká relace agenta týdně (nejdřív plán, podmínka „hotovo je, když…“; ≈ 15–30 kreditů
  podle délky) a nejvýš dva dotazy v *Ask*. Když kredity dojdou, pracuj ve dvojici nebo bez AI.
- Když potřebuješ pomoc: nejdřív *Ask* s přiloženým `AGENTS.md`, pak `STATUS.md`, pak stand-up.

---

## Mini-lekce: dobrý report a dobrá obhajoba

Projdeme [rubriku](../projekt/rubrika.md) po řádcích. U každé položky jeden dobrý a jeden slabý příklad.

### 1. Konvergence

**Slabé:** graf chyby bez měřítek, bez směrnice, bez komentáře. Čtenář neví, jestli metoda konverguje
správným řádem.

**Dobré:** log-log graf chyby proti kroku $h$ s referenční přímkou $C h^p$ a vypočteným pozorovaným řádem.
Pro lichoběžníkové pravidlo na $\int_0^\pi \sin x\,\mathrm{d}x = 2$:

| $n$ | chyba |
|---|---|
| 8 | 2,58·10⁻² |
| 16 | 6,43·10⁻³ |
| 32 | 1,61·10⁻³ |
| 64 | 4,02·10⁻⁴ |

Pozorovaný řád (`vvp.verify.observed_order`) je 2,00, teorie dává 2. Chyba klesá 4× při zdvojnásobení $n$.
Když řád nesedí, napiš proč (nehladká úloha, převládá zaokrouhlovací chyba, chyba v kódu).

### 2. Ověření

**Slabé:** „Testy prošly.“ (Kdo je psal? Proti čemu porovnávají?)

**Dobré:** tabulka *Ověření* v reportu:

| Orákulum | Typ | Proč je nezávislé |
|---|---|---|
| $\int_0^\pi \sin x\,\mathrm{d}x = 2$ | analytické řešení | známá hodnota, nevychází z mého kódu |
| pozorovaný řád 2,00 ± 0,05 | řád konvergence | plyne z teorie metody, ne z výstupu |
| `scipy.integrate.quad` | referenční knihovna | jiná implementace, jiná metoda |

### 3. Výkon

**Slabé:** „Zrychleno pomocí Numby.“ Bez čísel, bez profilu, bez kontroly, že výsledek je stejný.

**Dobré:** profil **před** (kde se tráví čas), jedna změna motivovaná profilem, časy před a po
(opakované měření, uvedená velikost úlohy), graf škálování s exponentem a test
`np.testing.assert_allclose(rychla(x), pomala(x), rtol=…)` se **stejnou tolerancí** jako před optimalizací.

### 4. Specifikace a meze

**Slabé:** README s větou „Balík řeší vedení tepla.“

**Dobré:** tabulka API (vstupy, výstupy, tvary, dtype, jednotky, přesnost, výjimky) a odstavec *Meze*
doložený výpočtem („pro $\Delta t > h^2/(2\kappa)$ explicitní schéma diverguje, viz graf 3“).

### 5. Co se ptáme u obhajoby (8 min, 🚫)

1. Ukaž graf konvergence nebo kontrolu invariantu a pojmenuj svá orákula.
2. Vysvětli náhodně vybranou funkci řádek po řádku. „Proč je tu tahle tolerance?“
3. Živá úprava: „Změň okrajovou podmínku“, „přidej metodu Heun“. **Nejdřív předpověz**, co se stane, pak spusť.
4. Jedna otázka k AI logu: „Co jsi odmítl/a a proč?“

Chat zavřený, doplňování vypnuté. Podrobnosti: [zadání, §6](../projekt/zadani.md#6-ústní-obhajoba-8-minut--bez-ai).

## Dřívější obhajoba v bloku 13

Chceš obhajovat už v bloku 13? Do **neděle tohoto týdne** pushni hotový projekt (implementace, testy,
report v podobě „správnost + výkon“) a zapiš se v LMS. Tím projekt odevzdáváš: hodnotí se poslední commit
před touto nedělí, pozdější commity už ne. Ostatní odevzdávají a obhajují ve zkouškovém období.
