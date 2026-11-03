# Tahák: jak zadávat úlohy AI a jak ji kontrolovat

Platí pro režimy 🤝 a 🤖 (od týdne 7). V režimu 🧑‍🏫 používej [tutorský prompt](tutor_prompt.md).
Pravidla jsou v [pravidlech AI](pravidla_AI.md), kontrola výsledků v [ověřovacím checklistu](overovaci_checklist.md)
a v [checklistu pro review](review_checklist.md).

Hlavní myšlenka: **kvalitu výsledku víc zvedne přesné zadání a nezávislé ověření než výběr modelu.**

## 1. Šablona zadání: Kontext · Úkol · Omezení · Ověření

```text
KONTEXT:  Na čem pracuju, které soubory/funkce se týkají (#soubor), verze (Python 3.14, NumPy 2.5,
          SciPy 1.18), co už existuje.
ÚKOL:     Jedna konkrétní věc. Vstupy a výstupy: typy, tvary, dtype, jednotky.
          Příklad vstupu → očekávaný výstup.
OMEZENÍ:  Co nesmí dělat (neměnit testy, žádné nové balíky, jen tento soubor, žádné třídy),
          jaké API použít (np.trapezoid, scipy.fft, csr_array, default_rng), styl (docstring NumPy, česky).
OVĚŘENÍ:  Jak výsledek ověřím já (analytická hodnota, řád konvergence, invariant, srovnání se SciPy)
          a co má asistent spustit (uv run pytest -q).
```

**Příklad (🤝).**

```text
KONTEXT: Soubor kvadratura.py, Python 3.14, NumPy 2.5. Funkce trapezoid_rule zatím neexistuje.
ÚKOL: Napiš funkci trapezoid_rule(f, a, b, n) -> float pro složené lichoběžníkové pravidlo
      s n podintervaly. f je vektorizovaná funkce jedné proměnné, a < b, n >= 1 (int).
OMEZENÍ: Jen NumPy, žádný cyklus přes body, nepoužívej np.trapezoid ani scipy (chci vlastní
      implementaci), pro n < 1 vyhoď ValueError s českou hláškou. Docstring ve stylu NumPy.
OVĚŘENÍ: Ověřím ∫_0^π sin x dx = 2 a pozorovaný řád konvergence ≈ 2 (vvp.verify.observed_order)
      pro n = 8, 16, …, 256. Testy nepiš, napíšu je sám.
```

### Šablona zadání grafu (týden 7)

*Data* (názvy, tvary, dtype, jednotky) · *Typ grafu* · *Osy* (popisky s jednotkami, meze, měřítka) ·
*Série* (styly, legenda) · *Velikost / uložení* (`figsize`, `tmp/…`) · *Omezení* (objektové API
`fig, ax = plt.subplots(layout="constrained")`, žádné globální `rcParams`, `viridis`, Matplotlib ≥ 3.11) ·
*Ověření* (co zkontroluju: [checklist grafu](checklist_grafu.md), `vvp.figcheck.check_figure`).

## 2. Pracovní smyčka: plán → malý krok → test → diff → commit

```text
0. git status              ← čistý stav; jinak nejdřív commit
1. PLÁN                    ← „Navrhni plán, zatím nic needituj.“ Zkontroluj metodu a rozsah.
2. MALÝ KROK               ← jedna funkce nebo jedna změna; agent edituje
3. TEST                    ← uv run pytest -q  (+ Restart & Run All u notebooku)
4. DIFF                    ← git diff: přečti každý řádek (checklist pro review)
5. COMMIT / ZAHOZENÍ       ← git commit -m "…"  nebo  git restore <soubor>
6. AI LOG                  ← řádek do AI_LOG.md (co, jak ověřeno, převzato/upraveno/odmítnuto)
```

**Stop pravidla.** Po dvou neúspěšných pokusech agenta přestaň a přečti si kód sám. Napiš minimální
příklad, na kterém chyba nastává (MRE). Nepouštěj smyčku „oprav to“, když nevíš, co je špatně.
Když změna zasahuje do souborů, o kterých v zadání nebyla řeč: `git restore` a zadej to znovu, úžeji.

## 3. Prompty na kopírování

**Plán.**
`Navrhni plán v 3–6 krocích, zatím nic needituj. U každého kroku uveď, které soubory změníš a jak ho ověříme. Pokud je zadání nejednoznačné, zeptej se.`

**Jeden krok.**
`Proveď jen krok 2 plánu. Změň jen soubor X. Pak spusť "uv run pytest -q" a ukaž výstup. Testy neměň; když selžou, ukaž chybu a navrhni příčinu.`

**Vysvětlení diffu.**
`Vysvětli řádek po řádku, co tato změna dělá a proč. Které předpoklady o vstupech (tvar, dtype, znaménko, prázdné pole) kód dělá?`

**Adversariální review (v nové konverzaci, ideálně jiným modelem).**
- `Najdi 3 způsoby, jak může být tento kód numericky špatně (zaokrouhlení, krácení, přetečení, dtype, podmíněnost). U každého navrhni test, který by chybu odhalil.`
- `Které funkce nebo parametry v tomto kódu jsou v NumPy 2.5, SciPy 1.18 nebo Matplotlib 3.11 zastaralé nebo odstraněné?`
- `Najdi vstupy, pro které tato funkce vrátí špatný výsledek nebo spadne (okrajové případy).`
- `Tento test má ověřit X. Napiš mutaci implementace, kterou test neodhalí.`

**Vysvětlení chyby (bez opravy).**
`Tady je traceback a funkce, ve které vznikl. Vysvětli příčinu a řekni, co mám zkontrolovat. Zatím nic neopravuj.`

## 4. Proti servilnosti (sycophancy)

Modely mají sklon souhlasit: když se zeptáš „Je to správně?“, často odpoví „Ano“ i u chybného
odvození. Proto:

- **Neptej se „je to správně?“.** Ptej se „najdi chybu“, „co je na tom nejslabší“, „kde by to selhalo“.
- **Neprozrazuj, co čekáš.** Místo „Myslím, že řád je 2, souhlasíš?“ napiš „Jaký řád konvergence má
  tato metoda a proč?“ a porovnej s vlastním odvozením.
- **Nech si to odvodit nezávisle** a porovnej. Nesouhlas je informace, ne problém.
- **Recenzi dělej v nové konverzaci**, nejlépe jiným modelem; v původní relaci model hájí, co napsal.
- **Rozhoduje výpočet, ne model:** SymPy, konečné diference, test, srovnání se SciPy.
- Když model po tvé námitce okamžitě „uzná chybu“, nevěř ani tomu a ověř to.

## 5. Kontext: co asistentovi dát

- **`AGENTS.md`** v kořeni repozitáře: verze, konvence, jak spouštět testy, co je zakázáno
  (v T10 si ho rozšíříš pro projekt). Copilot, Codex i Claude Code ho čtou automaticky.
- V chatu odkazuj na konkrétní soubory (`#du4.py`), ne na celý repozitář.
- Při chybě vlož **traceback + příslušnou funkci**, ne celý notebook.
- Uveď tvary a dtype vstupů a jeden malý příklad s očekávaným výsledkem.
- Nevkládej celé zadání DU doslova; rozlož si ho na malé úkoly sám.
- Krátké relace: na každý úkol novou konverzaci (dlouhý kontext zhoršuje kvalitu a spotřebuje kvótu).
- Nástroj podle velikosti úkolu: doplňování na rutinní řádky, chat na otázky a malé funkce,
  agent na změny ve více souborech.

## 6. Katalog selhání AI: jak je poznáš a co s nimi

| Selhání | Jak vypadá | Jak ho odhalíš | Co uděláš |
|---|---|---|---|
| **Zastaralé API** | `np.trapz`, `np.in1d`, `np.float_`, `scipy.fftpack`, `csr_matrix`, `odeint`, `interp1d`, `cm.get_cmap`, `np.random.seed` | `AttributeError`, `DeprecationWarning`; `python -W error::DeprecationWarning` | Požádej o verzi pro NumPy 2.5 / SciPy 1.18; ověř v dokumentaci. |
| **Vymyšlené API nebo balík** | parametr, který funkce nemá; neexistující balík | `help(funkce)`, `TypeError: unexpected keyword`; balík nenajdeš na PyPI | Nikdy neinstaluj balík jen proto, že ho AI zmínila (útočníci registrují vymyšlená jména). |
| **Tichá numerická chyba** | `E[x²]−E[x]²`, `log(1+x)` místo `log1p`, `==` na floatech, `inv(A) @ b`, explicitní metoda na tuhou ODR | kód běží a dává věrohodné číslo | [ověřovací checklist](overovaci_checklist.md): analytické řešení, řád konvergence, invarianty, reziduum |
| **Hraní na testy (test gaming)** | upravený test, povolená tolerance (`rtol=1e-3`), `pytest.skip`, speciální větev pro testovací vstup | `git diff tests/`; podezřelé `if` na konkrétní hodnoty | Odmítni. Testy mění jen člověk. Zapiš do logu. |
| **Testy, které nic netestují** | assert jen na tvar a typ; očekávané hodnoty opsané z výstupu kódu | ručně vlož do kódu chybu (mutace) a sleduj, jestli test selže | Orákulum nezávislé na implementaci. |
| **Rozlézání rozsahu (scope creep)** | „vylepšené“ okolní funkce, přejmenování, nové soubory, třídy a konfigurace | `git diff --stat` je větší, než čekáš | `git restore`, zadej znovu úžeji („měň jen …“). |
| **Přeinženýrování** | abstraktní třídy a konfigurace pro 40řádkový skript, široké `try/except` | kód je delší než zadání | „Zjednoduš; žádné třídy; žádné zachytávání výjimek bez důvodu.“ |
| **Kult výkonu** | `@njit` na už vektorizovaný kód, multiprocessing na milisekundové úlohy | žádné měření před a po | Nejdřív profil (`vvp.bench`, `cProfile`), pak rozhodnutí. |
| **Skrytý stav v notebooku** | agent upravil buňky, ale notebook nikdo nespustil odshora | Restart & Run All selže | Logika do `.py` modulu, notebook jen volá. |
| **Sebejisté chybné vysvětlení** | plynulé zdůvodnění, které nesedí s výpočtem | vlastní malý pokus v interpretu | Věř výpočtu, ne textu. |

## 7. AI log

Po každém podstatném použití AI přidej řádek do `AI_LOG.md` ([šablona](AI_LOG_sablona.md)).
Nejdůležitější sloupec je **Jak ověřeno**. „Vypadalo to dobře“ není ověření.
