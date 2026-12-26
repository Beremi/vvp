# Projekt: numerická studie v Pythonu

**Režim 🤖 agentní práce; obhajoba 🚫 bez AI.** Projekt má 50 bodů a počítá s přibližně 10 hodinami práce.
Zadává se v bloku 10. Vyber si [téma z nabídky](temata_navrh_1rocnik.md), které stojí na matematice prvního ročníku.

Cílem je odpovědět na otázku zadavatele a doložit, proč svému výsledku věříš.
**Agent smí napsat veškerý kód.** Ty stanovíš otázku a model, určíš očekávaný výsledek kontrol, posoudíš změny a odpovíš zadavateli. Dokážeš vysvětlit i upravit každý převzatý kus výpočtu. Placenou službu ani použití AI nevyžadujeme.

## 1. Co odevzdáš

Ve složce `projekt/` svého soukromého repozitáře máš tři předlohy.

| Soubor | Obsah |
|---|---|
| [main.py](main.py) | Model, vlastní algoritmus, knihovní reference, vstupní parametry, grafy a tabulky |
| [check.py](check.py) | Samostatné kontroly podle tématu, včetně očekávání odvozeného mimo výpočet |
| [zapis.md](zapis.md) | Otázka, model, přesné příkazy, výsledky, dvě rozhodnutí, závěr a Použití AI |

Vstupní data a jejich zdroj patří do `data/`. Delší funkce smíš vyčlenit do `helper.py`. Chybějící předlohy doplníš z kořene `vvp-DU`.

```bash
mkdir -p projekt
for file in main.py check.py zapis.md; do
    test -e "projekt/$file" || cp "kurz/projekt/$file" projekt/
done
cd projekt
python main.py --help
python check.py
python main.py --output-dir tmp
```

Nápověda funguje hned. Další dva příkazy skončí na `NotImplementedError`, dokud nedoplníš výpočet a kontroly. Navrhni parametry podle tématu. Výchozí `python main.py` má vytvořit výstupy do `tmp/`. Import funkcí v `check.py` nesmí spouštět tvorbu grafů. Kontrola musí fungovat i před prvním výpočtem bez uložených výsledků.

Nejdřív rozhodni, co se bude ověřovat. Připrav kontroly podle tématu, projdi je a ulož. Agent smí na základě tvé specifikace napsat i jejich kód. Při další práci na výpočtu už do nich nezasahuje.

## 2. Co má projekt obsahovat

1. **Problém a model.** Vlastními slovy napiš otázku zadavatele, vstupy, jednotky,
   předpoklady modelu a rozsah, ve kterém má odpověď smysl. U dat uveď zdroj.
2. **Vlastní výpočet.** V `main.py` musí být algoritmus požadovaný tématem oddělený od knihovní reference. U převzatého kódu uveď původ a důvod přijetí. Piš krátké pojmenované funkce; pomocný `.py` je volitelný.
3. **Srovnání s knihovnou.** Použij referenční funkci z tématu. Srovnávej stejné vstupy a stejný model;
   u numerické reference nastav a zdůvodni přesnost.
4. **Kontroly v `check.py`.** Použij známý výsledek, vlastnost nebo invariant a srovnání s referencí
   podle tématu. Krátká kontrolní funkce může mít několik asercí a českou zprávu.
   Očekávané hodnoty neodvozuj z výstupu svého kódu. Tolerance zdůvodni; když je smysluplné zjemňovat krok,
   ukaž, jak se mění chyba. Pomůže [ověřovací checklist](../docs/overovaci_checklist.md).
5. **Grafy a odpověď zadavateli.** Téma uvádí tři výstupy: obrázek situace nebo řešení,
   graf či tabulku ověření a odpověď s číslem, jednotkou a doporučením. Uveď i omezení závěru.
6. **Dvě rozhodnutí.** Zapiš, mezi čím ses rozhodoval/a, co ukázal výpočet a proč jsi zvolil/a danou možnost.
   U jednoho rozhodnutí napiš a commitni předpověď **před výpočtem**, potom ji porovnej s výsledkem.
7. **Použití AI.** Průběžný krátký log podle [šablony](../docs/AI_LOG_sablona.md) přímo v `zapis.md`,
   na konci stručně co ses naučil/a. Při práci bez AI napiš „Nepoužil/a jsem AI.“

## 3. Práce s agentem

### Před výpočtem

Vyber jedno rozhodnutí, na němž závisí odpověď zadavateli. V první části `zapis.md` zachyť následující údaje.

- co dostane funkce, v jakých jednotkách a pro jaké hodnoty má fungovat,
- co vrátí a jak přesný výsledek stačí pro závěr,
- jeden malý případ s očekáváním odvozeným nezávisle na implementaci,
- věrohodnou chybu, kterou by samotná shoda na tomto příkladu neodhalila.

Předpověď k tomuto rozhodnutí commitni před příslušným výpočtem. Po dokončení uveď v `zapis.md` odkaz na tento commit nebo jeho krátký identifikátor. Nevzniká další milník.

### Jeden krok od zadání k rozhodnutí

1. Ulož výchozí stav. Dej agentovi kontext, úkol, omezení a ověření. Nech si vyložit plán bez editací. Sám/sama rozhodni, jestli řeší správnou matematickou otázku.
2. Vymez jednu funkci ve skriptu. Před spuštěním si prohlédni změny. Zakázané jsou zásahy do zadání, dodaných kontrol, tolerancí a do tvé předpovědi.
3. Proveď vlastní zkoušku na vstupu, který agent při návrhu neviděl. Porovnej očekávání, výsledek a chybu s tolerancí. V pokusné kopii můžeš ověřit, že tvoje zkouška odhalí předpokládanou chybu. Neměň kvůli tomu kontroly.
4. Výsledek přijmi, upřesni zadání, nebo návrh odmítni. Po dvou neúspěšných pokusech agenta zastav, zmenši příklad a najdi první odlišný mezivýsledek. Nesouhlasí-li samotná specifikace, prober ji s vyučujícím.
5. Zapiš rozhodnutí do `zapis.md`. Spusť `python check.py` a `python main.py` a projdi `git status --short`, `git diff` a po přidání souborů i `git diff --cached`. Přijatou změnu commitni. [Tahák](../docs/ai_tahak.md) obsahuje příklady i bezpečné vracení změn.

### Předání bez historie chatu

Představ si, že tvůj projekt otevírá někdo jiný. V části **Dvě rozhodnutí** ukaž na konkrétní vstup, rozhodující funkci, kontrolu a mez platnosti závěru. Uveď jednu změnu zadání, při které by se odpověď musela přepočítat. Při práci bez AI popiš stejným způsobem své rozhodnutí o vlastní variantě. Stačí několik vět, přepis chatu neodevzdávej.

## 4. Milníky a konzultace

| Kdy | Co má být ve složce `projekt/` |
|---|---|
| Konec bloku 10 | zvolené téma a otázka zadavatele; odkaz na repozitář v LMS |
| Neděle 11. týdne – M1 | problém, model, jednotky, plán a kritérium přijetí s nezávislou zkouškou |
| Neděle 12. týdne – M2 | první výpočet, srovnání s knihovnou, výsledek kontroly, první graf a dosavadní záznam |
| Před obhajobou | hotový projekt a vše pushnuté před termínem v LMS |

Vyučující dá k milníkům krátkou zpětnou vazbu. Na konzultaci si připrav jednu konkrétní otázku,
příslušnou funkci a výsledek kontroly. Vlastní téma si nech schválit nejpozději v M1.
Pro obhajobu v týdnu 13 odevzdej hotový projekt do neděle 12. týdne a zapiš se v LMS.
Ostatní odevzdávají ve zkouškovém před zvoleným termínem podle LMS.

## 5. Hodnocení (50 bodů)

| Část | Body |
|---|---|
| Zadání a model | 10 |
| Ověření výsledků | 15 |
| Odpověď zadavateli a vizualizace | 10 |
| Přehlednost a reprodukovatelnost výpočtu | 5 |
| Ústní obhajoba (bez AI) | 10 |

Podrobnosti jsou v [rubrice](rubrika.md). Výkonová rozšíření jsou nepovinná.
Projekt má být přehledný výpočet s podloženým závěrem; větší množství kódu samo body nepřidává.

## 6. Ústní obhajoba (8 minut, bez AI)

Chat je zavřený a doplňování kódu vypnuté. Otevřený máš svůj projekt a dokumentaci knihoven.

1. **Ověření (1 min).** Ukaž předpověď a skutečný výsledek. Odkud pochází očekávání? Jaká chyba by kontrolou prošla?
2. **Čtení (3 min).** Vyučující vybere krátký výpočet. Proveď jím jeden vstup, vysvětli účinek řádků, jednotky, tvary a jednu numerickou volbu.
3. **Živá změna (3 min).** Dostaneš nový vstup nebo drobnou změnu parametru, podmínky či výrazu. Předpověz účinek, uprav výpočet, opakuj příkazy z `zapis.md` a vysvětli shodu nebo rozpor. Kontroly zůstanou beze změny.
4. **Převzetí (1 min).** Ukaž, proč jsi přijal/a nebo odmítl/a jednu konkrétní změnu. Při práci bez AI posuď vlastní variantu.

Obhajobou prokazuješ, že dokážeš svůj výpočet vysvětlit, drobně upravit a posoudit výsledek. O obhájení rozhodne vyučující podle předvedené práce. Pokud nedokážeš převzatý kód vysvětlit nebo upravit, mohou se snížit i body za související část. Překvapivý výsledek vysvětli pomocí konkrétního vstupu a kontroly.

## 7. Odevzdání a kontrola

Hodnotí se poslední commit pushnutý před termínem. Vyučující skripty spustí v čistém prostředí.

- [ ] `python check.py` i `python main.py` doběhnou v kontejneru bez chyby.
- [ ] Projekt obsahuje model, vlastní výpočet, referenci, výsledky ověření, tři výstupy a dvě rozhodnutí.
- [ ] Jedna předpověď je v git historii před příslušným výpočtem.
- [ ] Jednotky, zdroje dat a omezení modelu jsou popsané; cesty jsou relativní, výstupy jdou do `tmp/`.
- [ ] Sekce Použití AI je vyplněná v `zapis.md`.
- [ ] Vše je commitnuté a pushnuté, vyučující má přístup do soukromého repozitáře.
