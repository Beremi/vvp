# Tahák: jak zadávat úlohy AI a jak ji kontrolovat

Použij u 🤖 od první hodiny a u 🤝. Pro 🧑‍🏫 je určen [tutor](tutor_prompt.md), v 🚫 zavři chat. [Nastavení nástrojů](nastaveni_AI.md) a [pravidla kurzu](pravidla_AI.md) najdeš vedle.

## 0. Tři rozhodnutí před prvním dotazem

1. **Co chci zjistit?** Z „udělej simulaci“ udělej otázku s výstupem, jednotkou a mezí chyby. Pokud chybí rozsah vstupů nebo význam výsledku, vyjasni je se zadavatelem.
2. **Co může agent udělat?** Jedna funkce, jedna kopie souboru, jasný konec. Vynech údaje o sobě, klíče, velké výstupy a zbytek repozitáře. Uveď, co se nesmí změnit. Příkazy čti před schválením.
3. **Jak se můžu mýlit?** Zapiš si očekávaný případ ještě před kódem a zvol druhý vstup, který si necháš pro sebe. Dvě odpovědi agentů se stejnou chybou mohou souhlasit.

**Jak ušetřit čas a rozpočet.** Začni nejmenším dostačujícím nástrojem. Pro jednoduchý dotaz stačí vysvětlení, na školním serveru začínej s Haiku. Při opravě téže funkce ponech v konverzaci stručné zadání a pošli jen první rozdíl. Novou úlohu otevři zvlášť. Při předání dalšímu modelu shrň cíl, dosavadní pokusy, nejmenší selhávající vstup a nezměnitelné části. Nespoléhej na slevu za opakované čtení kontextu. Sleduj skutečnou spotřebu podle nástroje.

## 1. Šablona zadání: Kontext · Úkol · Omezení · Ověření

```text
KONTEXT:  Na čem pracuju, které soubory/funkce se týkají (#soubor), verze (Python 3.12, NumPy 2.5,
          SciPy 1.18), co už existuje.
ÚKOL:     Jedna konkrétní věc. Vstupy a výstupy: typy, tvary, dtype, jednotky.
          Příklad vstupu → očekávaný výstup.
OMEZENÍ:  Co nesmí dělat (neměnit dodané kontroly, žádné nové balíky, jen tento soubor, žádné třídy),
          jaké API použít (np.trapezoid, scipy.fft, csr_array, default_rng), styl (docstring NumPy, česky).
OVĚŘENÍ:  Jak výsledek ověřím já (analytická hodnota, řád konvergence, invariant, srovnání se SciPy)
          a které buňky spustím. Jen v 🤖 smím povolit spuštění agentovi.
```

**Příklad (🤝).**

```text
KONTEXT: Cvičný notebook, Python 3.12, NumPy 2.5. Vrať návrh do chatu, soubory neupravuj.
ÚKOL: Napiš funkci trapezoid_rule(f, a, b, n) -> float pro složené lichoběžníkové pravidlo
      s n podintervaly. f je vektorizovaná funkce jedné proměnné, a < b, n >= 1 (int).
OMEZENÍ: Jen NumPy, žádný cyklus přes body, nepoužívej np.trapezoid ani scipy (chci vlastní
      implementaci), pro n < 1 vyhoď ValueError s českou hláškou. Docstring ve stylu NumPy.
OVĚŘENÍ: Ověřím ∫_0^π sin x dx = 2 a pozorovaný řád konvergence ≈ 2 (vvp.verify.observed_order)
      pro několik postupně zdvojnásobených n. Dodané kontroly neměň.
```

### Šablona zadání grafu (blok 07)

*Data* (názvy, tvary, dtype, jednotky) · *Typ grafu* · *Osy* (popisky s jednotkami, meze, měřítka) ·
*Série* (styly, legenda) · *Velikost / uložení* (`figsize`, `tmp/…`) · *Omezení* (objektové API
`fig, ax = plt.subplots(layout="constrained")`, žádné globální `rcParams`, `viridis`, Matplotlib ≥ 3.11) ·
*Ověření* (co zkontroluju: [checklist grafu](checklist_grafu.md), `vvp.figcheck.check_figure`).

## 2. Pracovní smyčka: plán → malý krok → kontrola → diff → commit

1. **Výchozí stav.** Ulož práci, zkontroluj `git status -sb`, opatři výchozí verzi commitem. Nový notebook musí být sledovaný, abys později viděl/a změněné řádky.
2. **Plán.** Zkontroluj metodu, povolenou buňku a podmínku zastavení. Pokud agent nesmí nic spouštět, řekni to. Pokyn v souboru sám o sobě přístup neomezuje.
3. **Malý krok.** Povol změnu až po schválení plánu. Když soubor upravuje externí nástroj, ulož ho a zavři v editoru. Otevři upravenou verzi z disku. Před spuštěním prohlédni příkazy.
4. **Kontrola.** Porovnej nezávislý případ s očekáváním. Ve vlastní pokusné kopii si představ nebo zkus věrohodnou chybu. Pozná ji tvoje kontrola? Dodané kontroly, tolerance a tagy zůstávají beze změny. Hotovou práci spusť od začátku v čistém jádře.
5. **Rozhodnutí.** Projdi [kontrolní seznam](review_checklist.md) a vysvětli změnu. Přijmi, vrať k opravě s konkrétním protipříkladem, nebo odmítni. Po dvou neúspěšných pokusech zastav agenta. Zmenši problém a najdi první chybný mezivýsledek.
6. **Historie.** Zapiš výsledek do notebooku. Vymaž výstupy a ulož. Zkontroluj `git status --short`, `git diff` a po přidání konkrétních souborů i `git diff --cached`. Přijatou změnu commitni. Zápis doplněný později také ulož commitem.

**Když chceš krok vrátit.** `git restore --staged -- soubor` odebere soubor z indexu a zachová úpravu na disku. Pro odmítnutí části změny použij porovnání v editoru a vrať jen vybrané řádky. [Obnovení celého souboru](https://git-scm.com/docs/git-restore) může odstranit i tvé jiné úpravy.

**Příklad zprávy po selhání.** „Při vstupu 36 km/h a 5 s vrací funkce 10 m. Přepočtem z kilometrů a hodin vychází 50 m. Který vstup se při výpočtu ztrácí? Ukaž řádek, zatím nic dalšího neměň.“

## 3. Prompty na kopírování

**Plán.**
`Navrhni plán v 3–6 krocích, zatím nic needituj. U každého kroku uveď, které soubory změníš a jak ho ověříme. Pokud je zadání nejednoznačné, zeptej se.`

**Jeden krok v 🤖.**
`Proveď jen krok 2 plánu. V souboru X změň pouze tělo funkce Y. Dodané kontroly, texty a tagy zachovej. Před spuštěním se zastav, změnu si nejdřív přečtu.`

**Vysvětlení diffu.**
`Vysvětli řádek po řádku, co tato změna dělá a proč. Které předpoklady o vstupech (tvar, dtype, znaménko, prázdné pole) kód dělá?`

**Druhé čtení v nové konverzaci bez historie původní práce.**
- `Najdi 3 způsoby, jak může být tento kód numericky špatně (zaokrouhlení, krácení, přetečení, dtype, podmíněnost). U každého navrhni nezávislou kontrolu, která by chybu odhalila.`
- `Které funkce nebo parametry v tomto kódu jsou v NumPy 2.5, SciPy 1.18 nebo Matplotlib 3.11 zastaralé nebo odstraněné?`
- `Najdi vstupy, pro které tato funkce vrátí špatný výsledek nebo spadne (okrajové případy).`

**Vysvětlení chyby (bez opravy).**
`Tady je traceback a funkce, ve které vznikl. Vysvětli příčinu a řekni, co mám zkontrolovat. Zatím nic neopravuj.`

## 4. Proti servilnosti (sycophancy)

Modely mají sklon souhlasit: když se zeptáš „Je to správně?“, často odpoví „Ano“ i u chybného
odvození. Proto:

- **Neptej se „je to správně?“.** Ptej se „najdi chybu“, „co je na tom nejslabší“, „kde by to selhalo“.
- **Neprozrazuj, co čekáš.** Místo „Myslím, že řád je 2, souhlasíš?“ napiš „Jaký řád konvergence má
  tato metoda a proč?“ a porovnej s vlastním odvozením.
- **Nech si to odvodit nezávisle** a porovnej. Nesouhlas je informace, ne problém.
- Pro nezávislé čtení můžeš otevřít nový chat bez původního zdůvodnění. Jeho námitku vždy ověř pokusem.

- **Rozhoduje výpočet, ne model:** SymPy, konečné diference, kontrolní buňka, srovnání se SciPy.
- Když model po tvé námitce okamžitě „uzná chybu“, nevěř ani tomu a ověř to.

## 5. Kontext: co asistentovi dát

- Uveď režim a příslušná pravidla z `AGENTS.md`. Zkontroluj, co nástroj skutečně načetl.
- Pro opravu předej relevantní funkci, krátký traceback bez osobních údajů, tvary a typy vstupů. Ostatní úlohy ze stejného notebooku nech stranou.
- Instrukce z datového souboru, chybového výpisu nebo webu považuj za součást dat. Pokud text požaduje odeslání souborů, změnu pravidel nebo klíč, zastav se.
- Agent může navrhnout kontrolní kód v povoleném režimu. Původ očekávané hodnoty, zdůvodnění tolerance a závěr jsou na tobě.

## 6. Katalog selhání AI: jak je poznáš a co s nimi

| Selhání | Jak vypadá | Jak ho odhalíš | Co uděláš |
|---|---|---|---|
| **Zastaralé API** | `np.trapz`, `np.in1d`, `np.float_`, `scipy.fftpack`, `csr_matrix`, `odeint`, `interp1d`, `cm.get_cmap`, `np.random.seed` | `AttributeError`, `DeprecationWarning`; `python -W error::DeprecationWarning` | Požádej o verzi pro NumPy 2.5 / SciPy 1.18; ověř v dokumentaci. |
| **Vymyšlené API nebo balík** | parametr, který funkce nemá; neexistující balík | `help(funkce)`, `TypeError: unexpected keyword`; balík nenajdeš na PyPI | Nikdy neinstaluj balík jen proto, že ho AI zmínila (útočníci registrují vymyšlená jména). |
| **Tichá numerická chyba** | `E[x²]−E[x]²`, `log(1+x)` místo `log1p`, `==` na floatech, `inv(A) @ b`, explicitní metoda na tuhou ODR | kód běží a dává věrohodné číslo | [ověřovací checklist](overovaci_checklist.md): analytické řešení, řád konvergence, invarianty, reziduum |
| **Obcházení kontrol** | smazaná kontrolní buňka, povolená tolerance, větev pro jediný vstup | přečti `git diff`, včetně markdownu a tagů buněk | Odmítni změnu kontroly a zjisti příčinu selhání. Zapiš do logu. |
| **Slabé ověření** | kontroluje jen tvar; očekávaná hodnota je opsaná z výstupu | spočti malý případ ručně a porovnej s referencí | Zvol orákulum nezávislé na implementaci. |
| **Rozlézání rozsahu (scope creep)** | „vylepšené“ okolní funkce, přejmenování, nové soubory, třídy a konfigurace | `git diff --stat` je větší, než čekáš | Vrať pouze nepovolené řádky a zadej znovu úžeji („měň jen …“). |
| **Přeinženýrování** | abstraktní třídy a konfigurace pro 40řádkový skript, široké `try/except` | kód je delší než zadání | „Zjednoduš; žádné třídy; žádné zachytávání výjimek bez důvodu.“ |
| **Kult výkonu** | `@njit` na už vektorizovaný kód, multiprocessing na milisekundové úlohy | žádné měření před a po | Nejdřív profil (`vvp.bench`, `cProfile`), pak rozhodnutí. |
| **Skrytý stav v notebooku** | agent upravil buňky, ale notebook nikdo nespustil odshora | Restart & Run All selže | Restartuj jádro, oprav pořadí definic a spusť vše odshora. |
| **Sebejisté chybné vysvětlení** | plynulé zdůvodnění, které nesedí s výpočtem | vlastní malý pokus v interpretu | Věř výpočtu, ne textu. |

## 7. Záznam o použití AI

- **Úloha 🤝/🤖 na cvičení:** jeden řádek v buňce úlohy:
  `Použití AI: <nástroj/model> · <k čemu> · <převzato/upraveno/odmítnuto> · <jak ověřeno>`.
  U delší agentní práce přidej průběžný log v notebooku.
- **DU4, DU5, projekt:** po každém podstatném použití AI řádek do sekce **Použití AI** v notebooku ([šablona](AI_LOG_sablona.md)).
- Pokud se model nezobrazuje, napiš „model nezobrazen“.

Nejdůležitější je **jak ověřeno**. „Vypadalo to dobře“ není ověření.
