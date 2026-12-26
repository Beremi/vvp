# Co musí umět člověk, když celý program napíše agent?

**Rozhodnutí pro VVP, LS 2026/27.** V projektu může agent napsat 100 % kódu. Student určuje, co se počítá, volí nezávislou zkoušku a ručí za interpretaci. Bez pomoci má přečíst krátký cizí výpočet, najít chybu, předpovědět důsledek malé úpravy a ověřit ho. Dlouhé programy z paměti ani znalost všech parametrů knihoven nezkoušíme.

## Jak jsme k tomu dospěli

**Proč vůbec ještě něco psát ručně?** Pokud bude agent umět dodat libovolnou implementaci, procvičování dlouhého zápisu zabere čas, který se dá využít k formulaci problému a hledání protipříkladů. Samotné čtení hotové odpovědi ale dovoluje splést si znalost výsledku s porozuměním. Při změně jedné podmínky musí student předem říct, které vstupy půjdou jinou větví. Hned po spuštění se dá jeho vysvětlení prověřit. Proto zachováváme krátké vlastní zásahy s dokumentací a nestanovujeme procento ručně psaného kódu.

Při přípravě se Astra a Fable přely o okamžik první delegace. Fable hájila čas na vlastní krátké implementace před samostatným zadáváním. Kdo nesledoval, jak se mění stav cyklu, snadno přehlédne chybějící poslední krok. Astra namítla, že čekáním do sedmého bloku ztratíme šest příležitostí k bezpečnému odmítnutí špatného návrhu. I dokonale naprogramovaný výpočet může přesně odpovídat špatně položené otázce.

Po druhém kole jsme se shodli, že **v každém bloku přijde nejdřív krátký vlastní úsudek, potom ohraničená změna**. Fable v prvních třech blocích doporučovala pracovat s připraveným návrhem kvůli času a dostupnosti. V kurzu proto takový návrh vždy je. Živou práci v označené úloze 🤖 umožňujeme už v 01. Od 02 si studenti zkusí i 🤝, kdy dostanou návrh v chatu a sami ho vloží. V bloku 07 přibývá samostatné zadání celého výstupu, v 10 převzetí cizího výpočtu.

U prvních tří DU zůstává tutor a původní režimy platí i při práci doma. Student doplňuje podstatné části algoritmu do kostry a prověřuje návrh změny. U DU4–5 může asistent dodat veškerý kód po specifikaci.

Fable navrhovala živou opravu jako samostatnou podmínku úspěchu. V tomto návrhu je součástí stávající obhajoby. Student může nahlédnout do dokumentace. Když výsledek překvapí, může prokázat porozumění i přesným vysvětlením rozporu. Zachováváme pět DU po 10 bodech, projekt za 50 bodů a podmínku 51 bodů a obhájeného projektu.

Tato volba obstojí i se silnějším agentem. Pokud správně vyřeší všechny zadané příklady, dejte studentovi nový požadavek, například jiné jednotky. Pokud agent chybí, dejte stejnou otázku nad připravenou verzí. V obou případech sledujte rozhodnutí a jeho důvod.

## Co pozorovat

| Dovednost | Student zvládne bez AI | Co smí přenechat v 🤖 |
|---|---|---|
| Čtení | U funkce o 5–20 řádcích sleduje jeden vstup, větev, stav, jednotky a návratovou hodnotu. U pole určí tvar, typ a co sdílí paměť. | První návrh, zápis rozhraní a rutinní části. |
| Změna | Najde řádek podle tracebacku nebo protipříkladu. Změní podmínku, parametr, osu nebo výraz, obvykle 1–5 řádků. | Rozsáhlejší přepis, kreslení, vektorizaci a návrhy optimalizací. |
| Ověření | Předem určí očekávání, jeho zdroj, toleranci a případ, který rozliší dvě možné implementace. | Mechanický zápis kontroly podle vlastní specifikace. |
| Převzetí | Projde změny, umí je odmítnout, výpočet zopakuje a řekne, pro které vstupy závěr neplatí. | Vysvětlení API nebo alternativu, kterou znovu prověří. |

Délky jsou vodítko při výběru ukázky. Zvlášť u MKP zkoušejte účinek parametrů, vstupy, výstupy a meze modelu. Odvození řešiče ani vnitřnosti knihovny sem nepatří.

## Přechod od výkladu k práci

Notebook otevřete k vysvětlení pojmu a ukázce. Při přechodu na úlohy ukažte vedle sebe `README.md`, upravovaný skript a terminál ve stejné složce. Student před spuštěním pojmenuje vstup, očekávaný výsledek a chybu, kterou by tímto vstupem odhalil. Nechte ho jednou změnit argument příkazu bez editace zdrojového kódu.

V první dílně nechte dvojici ukázat rozdíl mezi výsledkem `python distance.py 36 5` a tím, co dokládá `python check.py`. U hotové práce má druhý člověk umět zopakovat běh podle `zapis.md` bez chatu a bez uložených výstupů.

## Režie cvičení

- **01** · 0–5 otázka „Kolik metrů ujede za pět sekund?“, 5–20 editor a terminál, 20–55 Git včetně větve a konfliktu, 55–65 pauza, 65–80 pravidla a připojení, 80–110 Python a kontrola, 110–170 úlohy s dílnou, 170–180 ukázka přijaté změny z historie. Další ukázky v §3 jsou zásoba pro rychlejší skupinu. Pokud se přihlášení do pěti minut nepodaří, otevřete připravenou variantu.
- **02–06** · Během výkladu nahlas projděte jeden malý vstup. V hodině na úlohy využijte označenou úlohu 🤖 místo dosavadní implementace téže funkce. Nechte studenty na papíře připravit různé hraniční případy a až po úpravě je vzájemně vyměnit. Prvních pět minut patří vlastnímu úsudku.
- **07–09** · U grafu, události a řídké matice předejte jen požadovaný výsledek a meze. Student sám vybere druhou kontrolu. U grafu ukažte zkreslení, které automatická kontrola nepozná. U DU4 dejte vybrat jinou délku kyvadla, u DU5 jinou polohu impulzu.
- **10–12** · V 10 projděte cizí diff po částech, rozlište chybu metody a chybu implementace. V 11 požadujte stejné vstupy a přesnost před měřením. V 12 se ptejte, co lze slíbit zadavateli po zjemnění sítě. Nepovinná rozšíření nabídněte až po kontrole základního výsledku.

V 02–12 počítejte s 5 + 50 + 10 (pauza) + 45 + 60 + 10 minutami. V závěrečných deseti minutách každý předá sousedovi jediný výsledek, jeden nový vstup a podmínku, kdy by závěr změnil. Při práci ve dvojici se role po prvním návrhu vymění. DU i projekt obhajuje každý sám.

## Jak poznat převzetí

Při pětiminutové obhajobě DU věnujte minutu sledování vstupu, minutu předpovědi nového případu, dvě minuty změně a běhu a minutu vysvětlení rozdílu. Pro projekt použijte [osmiminutový postup](../projekt/zadani.md) a [rubriku](../projekt/rubrika.md).

- „Testy vyšly“ → „Která chyba by jimi prošla? Jak malý vstup ji odhalí?“
- „Dva postupy souhlasí“ → „Kde oba používají stejný předpoklad? Co je nezávisle zadáno?“
- „Zrychlilo se to“ → „Která práce se přestala měřit? Změnil se i výsledek?“
- „Kód napsal agent“ → „Co bys odmítl/a, i kdyby všechna čísla souhlasila? Ukaž to v diffu.“

Příklad pro sjednocení hodnocení. Výpočet dráhy projde pro jednu sekundu i při vynechaném čase. Student, který pouze spustí ukázku, doložil jen běh. Student, který předem odvodí vzdálenost pro jiný čas, najde chybějící člen, zkontroluje rozměr a zopakuje pokus po úpravě, doložil převzetí. Obojí se vejde do dosavadních bodů za ověření a obhajobu. Nepřidělujte body podle modelu, ceny, délky chatu ani počtu ručně napsaných řádků.

## Jedna změna pro každé téma

Pro tříminutovou živou změnu vyberte **jeden** řádek podle [tématu projektu](../projekt/temata_navrh_1rocnik.md). Požádejte o předpověď, teprve poté o běh na malé kopii vstupu. Čísla obměňte. Stačí volání studentovy existující funkce, bez úpravy původních kontrol. Pokud výpočet trvá dlouho, použijte několik bodů, jediný krok nebo jednu dvojici. Tabulka slouží i k nácviku ve dvojici.

| Téma | Změna v kopii | Otázka k rozhodnutí |
|---|---|---|
| 01 · Žebříček | Na stejných zápasech nastav tlumení `d` na nulu. | Která část vzorce ještě závisí na výsledcích zápasů? |
| 02 · Fotografie | V zakryté oblasti změň jediný startovní pixel. | Co se může změnit po jednom kroku a co po dosažení stejné přesnosti? |
| 03 · Sklad | Vynásob všechny váhy třemi. | Jak od sebe odlišíš změnu polohy skladu a změnu ceny? |
| 04 · Kmen | Přičti ke všem souřadnicím stejný vektor. | Jak poznáš, že se po výpočtu zapomnělo na posun zpět? |
| 05 · Koroze | Obdélník bez koroze posuň vzhůru o celou buňku, stále uvnitř mřížky. | Který údaj prozradí záměnu osy procházející těžištěm za pevnou osu? |
| 06 · Drony | Dvěma dronům zadej opačné konce téže úsečky tak, aby si vyměnily místa. | Co by tvrdila kontrola pouhých krajních snímků? |
| 07 · Družice | Na stejném úhlu vyzkoušej nulovou výstřednost. | Co zůstane z rovnice a čím zkontroluješ výstup řešiče? |
| 08 · Volný kop | Vypni odpor a změň krok výpočtu. | Proč záleží na tom, zda měříš stav v daném čase, nebo výšku nad zdí? |
| 09 · Kmitání | Zdvojnásob amplitudu buzení při startu z klidu. | Který předpoklad modelu dovoluje odhadnout novou amplitudu střechy? |
| 10 · Tranzistory | V malém řetízku vynuluj odběr v jediném uzlu. | Ve kterých dalších uzlech bys hledal/a změnu napětí? |
| 11 · Sinus | Přidej ke vstupnímu úhlu v radiánech jednu otáčku. | Kde se v kódu rozhoduje o znaménku a jakou odchylku připustíš? |
| 12 · Stíny | U paprsku se dvěma kladnými průsečíky posuň dolní mez mezi ně. | Jak poznáš, že funkce vybrala správný kořen? |
| 13 · Vrtačka | Tři otvory zvol tak, aby z prvního byly oba další stejně časově daleko. | Odhalí samotný celkový čas nedodržení pravidla pro shodu? |
| 14 · Požár | V plném lese vyprázdni jeden vnitřní sloupec odshora dolů. | Co bys viděl/a při nechtěném propojení okrajů? |
| 15 · CO₂ | V syntetických datech přičti ke všem měřením stejnou konstantu. | Jak rozlišíš posun úrovně, změnu tempa a změnu sezónního rozpětí? |
| 16 · Pobřeží | Vezmi rovnou úsečku a pravítko o něco delší než polovina její délky. | Který mezivýsledek ukáže, zda se započítal poslední zbytek? |
| 17 · Trasa | Na jednom stoupajícím úseku obrať pořadí bodů. | Co se stane s délkou, stoupáním a časem? |
| 18 · Vedení | Zvol závěsy ve stejné výšce a délku větší než rozpětí. | Jakou symetrii má mít vodič a co z ní lze vyvodit o vzdálenosti od terénu? |
| 19 · Vodovod | Změň jen délku potrubí při stejném průměru a průtoku. | Jak od sebe odlišíš chování součinitele tření a tlakové ztráty? |
| 20 · Čárový kód | Vyzkoušej okno šířky jedna na signálu s výraznými krajními vzorky. | Co zkontroluješ ve filtrovaném signálu, i když se kód přečetl? |
