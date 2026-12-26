# Projekt: 20 témat navázaných na 1. ročník

*Všechna témata stojí na látce prvních dvou semestrů programu Výpočetní a aplikovaná matematika – LA, ZMA, MA1, ZF, UPR (C), NLA1, MA2, Algoritmy I a tohoto kurzu (bloky B01–B09). Nepotřebuješ teorii ODR, statistiku, Fourierovu analýzu ani parciální diferenciální rovnice; co je navíc, zadání vysvětlí v jedné až dvou větách. Režim AI: 🤖 agentní práce podle [zadani.md](zadani.md), obhajoba 🚫 bez AI. Pravidla, odevzdání a hodnocení: [zadani.md](zadani.md), [rubrika.md](rubrika.md).*

## Jak si vybrat

- **Všechna témata jsou srovnatelně náročná: ≈ 8–10 hodin** plánované práce, včetně přehledných skriptů, kontrol, grafů a krátkého AI logu v `zapis.md`. Náročnost se liší skladbou, ne objemem (osy **M** matematika, **A** algoritmus, **I** objem implementace, **N** numerická záludnost, každá 1–3; součet 5–6).
- **Každé zadání má stejnou kostru:** *Problém* (situace z praxe a otázka zadavatele) · *Co uděláš* – 1. model a data, 2. **jeden** vlastní výpočet, 3. srovnání s jednou knihovní funkcí, 4. **krátké kontroly v `check.py`** aspoň dvou typů podle tématu, 5. **dvě rozhodnutí**, u jednoho zapíšeš (a commitneš) předpověď **před** výpočtem · jedno nepovinné rozšíření (body navíc za něj nejsou) · **tři výstupy k prezentaci**: obrázek situace nebo řešení, graf či tabulka ověření a odpověď zadavateli s číslem a doporučením.
- **Vyber si podle oblasti, která tě baví, a podle předmětu, který ti šel** – tabulky níže a řádek *Navazuje na* v každém zadání.
- **Co dostaneš:** kde zadání píše „dostaneš“, připraví vyučující soubor nebo pomocnou funkci (data MS 2024 v tématu 01, data NOAA v tématu 15, generátory a obaly v tématech 01, 02, 05, 08, 10, 12, 13, 16, 17 a 20). Ostatní data vyrobíš v kódu podle zadání nebo jsou v ukázkových datech Matplotlibu.
- **Agent může napsat celý kód.** Vlastním výpočtem rozumíme implementaci algoritmu z tématu vedle knihovní reference. Ty získáš body za model, ověření, rozhodnutí a odpověď zadavateli. Při obhajobě bez AI dokážeš převzatý výpočet vysvětlit, drobně změnit a zkontrolovat.

## Přehled témat

| Č. | Název | Oblast z praxe | Předměty | Vlastní výpočet | ≈ h |
|---|---|---|---|---|---|
| 01 | Žebříček, když nehraje každý s každým | sport, hodnocení | LA, NLA1, UPR | mocninná metoda (PageRank) | 9–10 |
| 02 | Pryč se skvrnou | restaurování fotografií | LA, NLA1, UPR | Jacobiho průměrování sousedů | 9–10 |
| 03 | Kam postavit sklad | logistika | ZMA, LA, MA1, MA2 | opakované vážené těžiště | 9–10 |
| 04 | Jak tlustý je strom? | lesnictví, laserové skenování | ZMA, LA, NLA1 | fit kružnice nejmenšími čtverci + Monte Carlo | 9–10 |
| 05 | Kolik tuhosti vzala koroze? | stavební mechanika | MA2, MA1, ZF | 2D součet přes čtverečky | 9–10 |
| 06 | Posudek dronové show | bezpečnost, letectví | ZMA, LA, ZF, ALG I | nejmenší vzdálenost všech dvojic (vrchol paraboly) | 9–10 |
| 07 | Jak dlouho visí družice Molnija vysoko? | kosmické lety | ZMA, MA1 | Newtonova metoda | 8–10 |
| 08 | Přímý volný kop přes zeď | sport, balistika | ZF, MA1 | RK4 a okno úhlů | 9–10 |
| 09 | Rozkmitá se ten dům? | stavebnictví, otřesy | LA, ZF, MA1 | RK4 buzeného kmitání | 9–10 |
| 10 | Dostane každý tranzistor svůj volt? | elektronika | LA, NLA1, UPR | Gaussova–Seidelova metoda | 9–10 |
| 11 | Sinus pro řídicí jednotku motoru | vestavné systémy | MA1, ZMA, UPR | Taylor + Horner + redukce argumentu | 9–10 |
| 12 | Proč jsou koule tečkované? | počítačová grafika | ZMA, LA, UPR | průsečíky paprsků a stíny | 9–10 |
| 13 | Vrtačka plošných spojů | výroba, CNC | ALG I, ZF | nejbližší soused + úplné prohledávání | 8–10 |
| 14 | Lesní požár | ochrana lesa | UPR, ALG I | simulace šíření + Monte Carlo | 8–10 |
| 15 | Keelingova křivka | klima, žurnalistika | LA, NLA1, MA1 | nejmenší čtverce + bisekce | 9–10 |
| 16 | Jak dlouhé je pobřeží? | kartografie | MA1, ZMA, UPR, NLA1 | krokování pravítkem | 9–10 |
| 17 | Kudy k rozhledně | turistika | MA1, MA2, ZMA | Riemannův součet času chůze | 8–10 |
| 18 | Jak vysoké stožáry | energetika | MA1, ZF | bisekce | 8–10 |
| 19 | Vodovod na chatu | hydraulika, stavba | MA1, ZF, UPR | Colebrookova iterace | 8–10 |
| 20 | Přečte čtečka menší čárový kód? | e-commerce, signály | UPR, ZMA | vyhlazení a dekódování signálu | 9–10 |

### Kde ti který předmět pomůže

| Předmět | Témata |
|---|---|
| LA | 01, 02, 03, 04, 06, 09, 10, 12, 15 |
| NLA1 | 01 (mocninná metoda), 02 (Jacobi), 04, 15, 16 (nejmenší čtverce), 10 (Gauss–Seidel) |
| MA1 | 03, 05, 07, 08, 09, 11, 15, 16, 17, 18, 19 |
| MA2 | 03 (vrstevnice), 05 (dvojný integrál, Fubini), 17 (gradient, směrová derivace) |
| ZMA | 03, 04, 06, 07, 11, 12, 16, 17, 20 |
| ZF | 05, 06, 08, 09, 13, 18, 19 |
| ALG I | 06 (konvexní obal), 13 (TSP, složitost), 14 (průchod grafem) |
| UPR (pole, rekurze, plovoucí čárka) | 01, 02, 10, 11, 12, 14, 16, 19, 20 |

---

## 01. Žebříček, když nehraje každý s každým: PageRank pro hokejové MS i okresní ligy
*Navazuje na:* LA (matice, vlastní čísla a vektory), NLA1 (mocninná metoda), UPR (soubory, cykly); VVP B04–B06 (NumPy, `np.linalg.eig`, Matplotlib), B07 (`default_rng`) · *Odhad:* M 2 · A 1 · I 2 · N 1 (Σ 6) · ≈ 9–10 h

### Problém
Na MS v hokeji 2024 hrálo 16 týmů ve dvou skupinách po osmi a týmy z různých skupin se potkaly až ve vyřazovací části (celkem 64 zápasů). Body ve skupině neřeknou, jestli je třetí tým skupiny A lepší než druhý tým skupiny B – stejný problém má každá okresní soutěž hraná po divizích. PageRank je „hlasování“: každý zápas je hlas poraženého pro vítěze. Matice $P$ ($n \times n$): $P_{ij}$ = součet vah proher týmu $j$ s týmem $i$ dělený součtem vah všech proher týmu $j$; sloupec neporaženého týmu vyplň hodnotami $1/n$, takže součet každého sloupce je 1. Žebříček $x$ ($x_i > 0$, $\sum x_i = 1$) splňuje $x = Gx$, $G = d\,P + \tfrac{1-d}{n}\mathbf 1\mathbf 1^\top$, $d \in (0, 1)$ – je to **vlastní vektor matice $G$ k vlastnímu číslu 1** a najdeš ho **mocninnou metodou** z NLA1 (opakuj $x \leftarrow Gx$).

### Co uděláš
1. **Model a data:** **dostaneš** CSV 64 zápasů MS 2024 (`winner, loser, decision`, kde `decision` je `REG`/`OT`/`SO`); `load_results(path)` → indexy týmů a váhy podle tvého pravidla; `transition_matrix(loser, winner, weight, n)` → hustá $P$ (smyčka přes zápasy, pak normování sloupců). **Dostaneš** i generátor ligy `simulate_league(n_div, per_div, k_inter, rng)` se skrytou silou týmů (v divizi hraje každý s každým doma i venku, k tomu `k_inter` náhodných zápasů mezi divizemi), u níž správné pořadí znáš.
2. **Vlastní výpočet:** `pagerank(P, d=0.85, tol=1e-10, max_iter=10_000) -> (x, history)` – start $x = \tfrac1n\mathbf 1$, opakuj $x \leftarrow d\,Px + \tfrac{1-d}{n}\mathbf 1$ (totéž co $Gx$, protože $\sum x_i = 1$), skonči, jakmile $\lVert x_{k+1} - x_k\rVert_1 <$ `tol`; historie změn; `RuntimeError` při nekonvergenci, `ValueError` pro $d \notin (0, 1)$.
3. **Srovnání s knihovnou:** `np.linalg.eig(G)` – vlastní vektor k vlastnímu číslu nejbližšímu 1, normovaný na součet 1.
4. **Kontroly v `check.py`:** *přesný případ:* tým, který jednou porazil každého z $n-1$ ostatních (jiné zápasy nejsou), má $x_A = \frac{1 + (n-1)d}{n + (n-1)d}$; *vlastnost:* součty sloupců $P$ jsou 1, $x > 0$, $\sum x_i = 1$; *reference:* shoda s `eig` na MS i na simulované lize s tolerancí $d\cdot$`tol`$/(1-d)$ (dodaná mez chyby mocninné metody).
5. **Rozhodni a zdůvodni:** (a) váha výhry v prodloužení a na nájezdy (1, nebo méně?) – ukaž, jak změní pořadí MS 2024, a rozhodni, kterým částem pořadí věřit; (b) liga 4 divize × 8 týmů, $d = 0{,}85$, `k_inter` ∈ {0, 20, 300}, 10 sezón: podíl správně seřazených dvojic týmů (pořadí souhlasí se skrytou silou 1, shoda hodnot ½, obráceně 0) pro procento výher a pro PageRank. **Předem zapiš**, kdy PageRank porazí procento výher, a vysvětli, proč při `k_inter = 0` ze samotných výsledků nelze určit, která divize je silnější.

*Rozšíření (nepovinné):* volba $d$ – kvalita pořadí a počet iterací pro $d \in \{0{,}5;\ 0{,}85;\ 0{,}95\}$.

### Výstupy k prezentaci
- sloupcový graf PageRanku 16 týmů MS 2024 pro dvě volby vah, seřazený podle konečného pořadí turnaje, se zvýrazněnými změnami pořadí;
- semilog graf $\lVert x_{k+1} - x_k\rVert_1$ vs. iterace (MS 2024, $d = 0{,}85$) s referenční přímkou $d^k$ a tabulka rozdílů proti `eig`;
- odpověď pořadateli soutěže: graf podílu správně seřazených dvojic vs. `k_inter` (procento výher, PageRank) a doporučení, kdy PageRanku věřit a jakou váhu dát prodloužení.

---

## 02. Pryč se skvrnou: kdy stačí opravit fotku průměrováním sousedů
*Navazuje na:* LA (soustavy lineárních rovnic), NLA1 (Jacobiho metoda), UPR (2D pole, cykly); VVP B04–B06 (NumPy, řezy, `np.linalg.solve`, Matplotlib) · *Odhad:* M 1 · A 1 · I 2 · N 2 (Σ 6) · ≈ 9–10 h

### Problém
Staré papírové fotky mají po naskenování skvrny. Nejjednodušší oprava pixely v masce poškození zahodí a doplní je tak, aby **každý doplněný pixel byl průměrem svých čtyř sousedů** (nahoře, dole, vlevo, vpravo); nepoškozené pixely kolem masky zůstanou. Je to soustava lineárních rovnic $4u_p - \sum_{q \sim p} u_q = 0$ pro neznámé pixely $p$ (známí sousedé jdou na pravou stranu) a počítá se **Jacobiho metodou** z NLA1: opakuj „každý doplněný pixel := průměr jeho sousedů z předchozího kroku“, dokud se hodnoty mění o víc než `tol`. Otázka: **kdy oprava funguje, kdy viditelně zničí obraz a jak dlouho trvá.** Data: portrét `grace_hopper.jpg` (600 × 512 px, RGB) z ukázkových dat Matplotlibu (`matplotlib.cbook.get_sample_data`); poškození vyrobíš v kódu, originál tedy znáš.

### Co uděláš
1. **Model a data:** obrázek jako `float` 0–255 (na `uint8` až pro zobrazení); `spot_mask(shape, center, r)` – kruhová skvrna $(i - i_0)^2 + (j - j_0)^2 \le r^2$ přes broadcasting, dotyk s okrajem obrázku → `ValueError`. Místa skvrn (řádek, sloupec): modré pozadí (150, 440), hrana límce (400, 205), stužky vyznamenání (527, 360).
2. **Vlastní výpočet:** `inpaint(image, mask, tol=0.01, max_iter=100_000) -> (u, n_iter, history)` – opakované průměrování **vektorizovaně přes řezy pole** (bez smyčky přes pixely, maska společná pro tři kanály), start = průměr známých pixelů sousedících s maskou, stop když největší změna v kroku < `tol`; `RuntimeError` při nekonvergenci. Experimenty počítej na výřezu kolem skvrny.
3. **Srovnání s knihovnou:** **dostaneš** `solve_system(image, mask)`, která soustavu sestaví (hustá matice do ≈ 1000 neznámých, tj. $r \le 16$) a vyřeší `np.linalg.solve`; porovnej s ní `inpaint`.
4. **Kontroly v `check.py`:** *přesný případ:* funkce $a + bx + cy$ se v kruhové díře doplní přesně (s `tol = 1e-10` na $10^{-6}$); *vlastnost:* známé pixely se nezmění a doplněné hodnoty leží mezi minimem a maximem známých pixelů sousedících se skvrnou; *reference:* `inpaint` s malým `tol` vs. `solve_system`.
5. **Rozhodni a zdůvodni:** (a) `tol` hlídá změnu v jednom kroku, ne chybu: **předem zapiš**, zda pro skvrnu $r = 16$ na pozadí stačí `tol = 0.5`, aby se `inpaint` lišil od `solve_system` o méně než 0,5 úrovně jasu; pak změř chybu pro několik `tol` a $r = 4, 8, 16$, zvol `tol` a vysvětli, proč větší skvrna potřebuje menší `tol`; (b) mez metody: skvrny $r \in \{4, 8, 16\}$ na pozadí, límci a stužkách – změř průměr absolutních rozdílů proti originálu uvnitř masky přes všechny kanály a stanov kritérium přijatelné opravy.

*Rozšíření (nepovinné):* přepisování na místě (Gaussova–Seidelova metoda) a srovnání počtu iterací s Jacobiho metodou.

### Výstupy k prezentaci
- trojice originál – poškozený – opravený portrét a zvětšený detail oprav na třech místech;
- semilog graf největší změny a skutečné chyby proti `solve_system` vs. iterace pro $r = 4, 8, 16$ s vyznačeným zvoleným `tol`;
- odpověď restaurátorovi: graf průměrné chyby vs. $r$ pro pozadí, límec a stužky s vyznačeným kritériem a doporučení, kdy opravu průměrováním použít.

---

## 03. Kam postavit sklad: opakované vážené těžiště
*Navazuje na:* ZMA (analytická geometrie), LA (vektory, norma), MA1 (geometrická řada), MA2 (vrstevnice, minimum funkce dvou proměnných); VVP B04–B06 (NumPy, broadcasting, Matplotlib), B07–B08 (`default_rng`, `scipy.optimize`) · *Odhad:* M 1 · A 1 · I 2 · N 2 (Σ 6) · ≈ 9–10 h

### Problém
Distribuční firma zásobuje 200 prodejen v okrese 60 × 40 km; prodejna $i$ v bodě $a_i$ (km) dostává $w_i$ dodávek týdně a každá dodávka je samostatná cesta tam a zpět. Firma vybírá z pěti pozemků P1 (25, 15), P2 (35, 22), P3 (20, 30), P4 (45, 10), P5 (30, 5) a chce vědět, který je nejlevnější a kolik by ušetřila v nejlepším možném místě. S objížďkovým koeficientem 1,3 a cenou 35 Kč/km stojí doprava $C(x) = 2 \cdot 1{,}3 \cdot 35 \cdot f(x)$ Kč týdně, $f(x) = \sum_i w_i\,\lVert x - a_i\rVert$. Pro součet *druhých mocnin* vzdáleností by optimem bylo vážené těžiště; pro součet vzdáleností vzorec není, ale funguje **opakované vážené těžiště** (Weiszfeldův algoritmus): $x_{k+1} = \sum_i c_i a_i \big/ \sum_i c_i$, $c_i = w_i / \lVert x_k - a_i\rVert$ – blízké prodejny táhnou silněji a náklady se krokem nikdy nezvýší. Data: `default_rng(42)`, prodejny rovnoměrně v obdélníku, váhy celá čísla 1–10 (`rng.integers(1, 11)`).

### Co uděláš
1. **Model a data:** generátor scénáře; `cost(x, a, w)` vektorizovaně i pro mnoho bodů $x$ najednou – mapa nákladů na mřížce přes broadcasting.
2. **Vlastní výpočet:** `weiszfeld(a, w, x0, tol=1e-3, max_iter=10_000) -> (x, history, status)` – stop, když krok $\lVert x_{k+1} - x_k\rVert <$ `tol` (km); trefí-li iterace přímo prodejnu (vzdálenost $< 10^{-12}$ km), skončí se stavem `singularity` (optimum nepotvrzuje); stav `max_iter` při nekonvergenci.
3. **Srovnání s knihovnou:** `scipy.optimize.minimize(cost, x0, args=(a, w), method="Nelder-Mead")` (nepotřebuje derivace) a minimum mapy nákladů (`np.argmin`) jako hrubá kontrola.
4. **Kontroly v `check.py`:** *přesný případ:* prodejny se stejnými vahami na přímce v 0, 1, 5, 6, 20 km → optimum v mediánu; *vlastnost:* $f$ v iteracích neroste a vynásobení všech vah kladným číslem optimum nezmění; *reference:* shoda polohy a nákladů s Nelder–Mead na scénáři (zdůvodni toleranci).
5. **Rozhodni a zdůvodni:** (a) tolerance: na příkladu $(0,0), (4,0), (0,3), (5,5)$ s vahami $(2{,}5;\ 1;\ 1;\ 1)$, kde je optimum přesně v $(0,0)$, **předem zapiš**, jak daleko od optima skončíš při „krok < 1 m“; pak změř. Zmenšuje-li se krok každou iterací zhruba $q$-krát, zbývá do optima asi krok $\cdot\, q/(1-q)$ (geometrická řada) – vysvětli tím výsledek a navrhni lepší kritérium zastavení; (b) který pozemek doporučit: náklady pěti pozemků v Kč/týden proti optimu a stabilita pořadí – 50× náhodně změň váhy o ±20 % (`rng.uniform(0.8, 1.2)`).

*Rozšíření (nepovinné):* dva sklady – střídej přiřazení prodejen k bližšímu skladu a Weiszfelda.

### Výstupy k prezentaci
- mapa okresu: prodejny (velikost podle váhy), vrstevnice nákladů, pět pozemků, trajektorie algoritmu, optimum a mrak optim z citlivostního experimentu;
- semilog graf délky kroku a skutečné vzdálenosti od přesného optima $(0, 0)$ vs. iterace pro příklad s převažující prodejnou, s předpovědí a odhadem krok $\cdot\, q/(1-q)$;
- odpověď firmě: tabulka pozemků (náklady v Kč/týden, rozdíl od optima, pořadí a jeho stabilita při ±20 % vah) a doporučený pozemek.

---

## 04. Jak tlustý je strom? Kružnice z laserového skeneru
*Navazuje na:* ZMA (kružnice), LA (soustavy rovnic), NLA1 (nejmenší čtverce); VVP B04–B06 (NumPy, `np.linalg.lstsq`, Matplotlib), B07–B08 (`default_rng`, `scipy.optimize`) · *Odhad:* M 1 · A 1 · I 2 · N 2 (Σ 6) · ≈ 9–10 h

### Problém
Při inventarizaci lesa se měří výčetní tloušťka – průměr kmene ve výšce 1,3 m; chyba 1 cm u 30cm kmene je asi 7 % plochy průřezu. Laserový skener vrátí z vodorovného řezu kmenem stovku bodů se šumem několika milimetrů (kůra), ale jen z přivrácené strany: z jednoho stanoviště je použitelný oblouk asi 90–150°. Souřadnice jsou v S-JTSK v metrech ($Y \approx 470\,000$, $X \approx 1\,100\,000$). Lesník se ptá: **stačí na průměr s přesností 1 cm jedno stanoviště, nebo musí skenovat ze tří?** Rovnici kružnice $(x - x_c)^2 + (y - y_c)^2 = R^2$ lze přepsat na $2x_c\,x + 2y_c\,y + c = x^2 + y^2$ s $c = R^2 - x_c^2 - y_c^2$ – to je **lineární rovnice pro neznámé $(x_c, y_c, c)$**, každý bod dá jednu a přeurčenou soustavu vyřeší **metodou nejmenších čtverců** (NLA1) `np.linalg.lstsq` (algebraický fit). Ten ale nemíří přímo na skutečné vzdálenosti bodů od kružnice – zda a jak to vadí, zjistíš simulací (Monte Carlo).

### Co uděláš
1. **Model a data:** `scan_slice(R, center, n_stations, arc_deg, N, sigma, rng)` – 1 nebo 3 stanoviště po 120°, každé vidí oblouk `arc_deg` s rovnoměrně náhodnými úhly, $N$ bodů na stanoviště, šum `rng.normal(0, sigma)` zvlášť v $x$ i $y$, střed v S-JTSK.
2. **Vlastní výpočet:** `fit_circle(x, y) -> (xc, yc, R)` – algebraický fit přes `lstsq` **po odečtení těžiště** bodů (střed pak posuň zpět; $N < 3$ nebo body na přímce → `ValueError`); `monte_carlo(fit, n_rep, rng, **scenario)` – opakovaná simulace řezu → chyby průměru $e_j = 2\hat R_j - 2R$, jejich průměr, směrodatnou odchylku (`np.std`) a podíl opakování s $|e_j| \le 1$ cm.
3. **Srovnání s knihovnou:** geometrický fit (minimalizuje skutečné vzdálenosti bodů od kružnice), také na centrovaných bodech a se startem z tvého fitu: `scipy.optimize.least_squares(lambda p: np.hypot(x - p[0], y - p[1]) - p[2], p0).x`.
4. **Kontroly v `check.py`:** *přesný případ:* body přesně na kružnici (plný obvod i oblouk 90°, střed v S-JTSK) → oba fity vrátí střed i poloměr s chybou pod $10^{-9}$ m; *vlastnost:* posun a otočení dat posune a otočí střed, poloměr se nezmění; *vlastnost:* neplatná data vyvolají `ValueError`.
5. **Rozhodni a zdůvodni:** (a) který fit používat: **předem zapiš**, zda algebraický fit na oblouku z jednoho stanoviště průměr spíš zvětší, nebo zmenší, a jak to bude záviset na šumu a délce oblouku; pak změř průměrnou chybu obou fitů pro oblouky 90°, 120°, 150° při $\sigma = 5$ mm a rozhodni, kdy algebraický fit stačí; (b) kolik stanovišť: pro $R = 0{,}15$ m, $N = 100$ bodů na stanoviště, oblouk 120°, $\sigma \in \{2, 5, 10\}$ mm, 1 a 3 stanoviště, oba fity a 300 opakování urči nejlevnější postup, při němž je $|e| \le 1$ cm aspoň v 95 % opakování.

*Rozšíření (nepovinné):* jednou spusť fit bez odečtení těžiště (oblouk 90° v S-JTSK) a vysvětli, co se stalo (`np.linalg.cond`).

### Výstupy k prezentaci
- řez kmenem: body z jednoho a ze tří stanovišť, skutečná kružnice, algebraický a geometrický fit;
- graf průměrné chyby průměru vs. délka oblouku (oba fity, 1 a 3 stanoviště, $\sigma = 5$ mm) s pásmem ±1 cm a předpovědí;
- odpověď lesníkovi: rozhodovací tabulka stanoviště × $\sigma$ × fit → podíl opakování v toleranci 1 cm a doporučení.

---

## 05. Kolik tuhosti vzala koroze? Moment setrvačnosti průřezu součtem čtverečků
*Navazuje na:* MA2 (dvojný integrál, Fubiniova věta), MA1 (Riemannův integrál), ZF (těžiště; ohyb jako daný vzorec); VVP B04–B06 (NumPy, logická maska, Matplotlib), B08 (`quad`, pozorovaný řád) · *Odhad:* M 1 · A 1 · I 2 · N 2 (Σ 6) · ≈ 9–10 h

### Problém
Dílna chce doprostřed starého ocelového nosníku IPE 200 (prostě uložený, rozpětí $L = 6$ m) zavěsit kladkostroj s břemenem 1 t ($F = 9{,}81$ kN). Průhyb od břemene je $w = FL^3/(48\,E\,I)$, $E = 210$ GPa (vzorec ber jako daný; vlastní tíhu a dynamiku neuvažujeme), a nesmí překročit $L/500 = 12$ mm. Rozhoduje moment setrvačnosti průřezu – **dvojný integrál** (MA2) $I = \iint (z - z_T)^2\,\mathrm{d}A$ k vodorovné ose těžištěm $z_T = \iint z\,\mathrm dA / A$. Průřez bez zaoblení ($H = 200$, $b = 100$, stojina $t_w = 5{,}6$, pásnice $t_f = 8{,}5$ mm; zaoblení zanedbáme – bezpečná strana) má $I_0 = bH^3/12 - (b - t_w)(H - 2t_f)^3/12$; spočti, kolik procent tuhosti smí ztratit. Horní pásnice je ale rozežraná překrývajícími se půlkruhovými důlky, na které tabulkový vzorec nepoužijeme; nejhorší řez bereme po celé délce (bezpečná strana) a malou nesouměrnost průřezu zanedbáváme.

### Co uděláš
1. **Model a data (mm):** $y \in [-50, 50]$, $z \in [-100, 100]$; `inside(Y, Z, pits)` vrací logickou masku průřezu (pásnice a stojina jako obdélníky, minus kruhy důlků se středy $(y_i, 100)$ – smyčka přes důlky, maska přes celou mřížku). Důlky: $K \in \{10, 30, 60\}$, nejprve $r_i$ rovnoměrně z $[1, 4]$, pak $y_i$ rovnoměrně z $[-50 + r_i,\ 50 - r_i]$, `default_rng(seed)`, 5 semínek na každé $K$.
2. **Vlastní výpočet:** `section(inside_fn, delta, offset=(0, 0)) -> (A, z_T, I)` pro libovolnou masku `inside_fn(Y, Z)` – **středové pravidlo ve 2D**: mřížka čtverečků strany $\Delta$, započítej ty, jejichž střed leží v průřezu: $A \approx \sum \Delta^2$, $z_T \approx \sum z_c \Delta^2 / A$, $I \approx \sum z_c^2 \Delta^2 - A z_T^2$; vektorizovaně (`meshgrid`, maska), `offset` posune mřížku; k tomu `deflection(I)`.
3. **Srovnání s knihovnou:** **dostaneš** `strip_reference(pits)` pro nepřekrývající se důlky – Fubiniova věta: vnitřní integrál přes $y$ je šířka průřezu $b(z)$ ve výšce $z$, takže $A = \int b\,\mathrm{d}z$, $\int z\,b\,\mathrm{d}z$ a $\int z^2 b\,\mathrm{d}z$ jsou obyčejné integrály spočtené `scipy.integrate.quad`; vysvětli, proč to platí, a porovnej s ní `section`.
4. **Kontroly v `check.py`:** *přesný případ:* obdélník 100 × 200 mm na mřížce, jejíž čáry padnou na jeho hrany, dá přesně $bH^3/12 - bH\Delta^2/12$ (odvoď ručně, proč středové pravidlo u $z^2$ chybuje právě o tolik); *vlastnost:* další důlek nezvětší $A$ ani $I$; *reference:* tři nepřekrývající se důlky ($r = 2, 3, 4$ v $y = -30, 0, 30$) – mřížka vs. `quad`.
5. **Rozhodni a zdůvodni:** (a) krok $\Delta$: **před výpočtem** zapiš, jak podle tebe klesá chyba s $\Delta$; pak na referenci se třemi důlky změř rms relativní chybu $I$ (odmocnina z průměru čtverců relativních chyb) přes 10 náhodných posunů mřížky pro $\Delta = 1;\ 0{,}5;\ 0{,}25;\ 0{,}125$, urči pozorovaný řád a zvol $\Delta$ tak, aby chyba $I$ byla řádově pod rezervou i pod rozdíly mezi semínky; (b) jak z 5 náhodných řezů na jedno $K$ udělat závěr pro dílnu (nejhorší řez, nebo průměr?) – rozhodni podle rozpětí výsledků.

*Rozšíření (nepovinné):* Monte Carlo s $N$ náhodnými body místo mřížky a srovnání chyby při stejném počtu vyhodnocení masky.

### Výstupy k prezentaci
- obrázek poškozeného průřezu (maska, detail horní pásnice) s těžištěm nového a poškozeného nosníku;
- log-log graf rms chyby $I$ vs. $\Delta$ s fitovaným sklonem a tabulka „mřížka vs. `quad`“ pro tři důlky;
- odpověď dílně: tabulka pro $K = 10, 30, 60$ (rozpětí přes semínka) – ztráta $I$ v %, průhyb proti 12 mm – a doporučení, zda kladkostroj zavěsit a při jakém poškození už ne.

---

## 06. Posudek dronové show: hlídač srážek a geofence
*Navazuje na:* ZMA (analytická geometrie, vrchol paraboly), LA (skalární součin), ZF (rovnoměrný přímočarý pohyb), ALG I (konvexní obal, nejbližší dvojice hrubou silou); VVP B05–B06 (broadcasting, Matplotlib), SciPy jako nástroj (`pdist`, `ConvexHull`) · *Odhad:* M 1 · A 2 · I 2 · N 1 (Σ 6) · ≈ 9–10 h

### Problém
Firma chystá světelnou show s $n = 1000$ drony a úřad i pilot chtějí posudek. Drony začínají v mřížce 40 × 25 s krokem 3 m (body $(3i, 3j)$) a za 20 s se rovnoměrně přímočaře přesunou do téže mřížky otočené o 90° kolem jejího středu $\mathbf c = (58{,}5;\ 36)$ – otáčej přesně záměnou souřadnic $(x, y) \mapsto (c_x - (y - c_y),\ c_y + (x - c_x))$, ne přes `sin`/`cos` (zaokrouhlení by rozbilo řazení níže). Choreograf navrhl dvě přiřazení: **A** – každý dron letí na otočenou polohu své vlastní pozice; **B** – $k$-tý dron v pořadí podle $(y, x)$ výchozí mřížky letí na $k$-tou pozici v pořadí podle $(y, x)$ cílové mřížky. Pilot chce vědět, jak blízko se kdy dva drony dostanou (varování pod 1,5 m, stačí půdorys); úřad chce **geofence** – konvexní obal všech poloh (ALG I) rozšířený o pás $b = 20$ m s plochou $A + P\,b + \pi b^2$ ($A$, $P$ plocha a obvod obalu; vzorec ber jako daný). Která varianta je bezpečná a co když drony znají svou polohu jen s chybou?

### Co uděláš
1. **Model a data:** výchozí a cílové polohy obou variant, `make_show(start, end, seconds=20, fps=10) -> ndarray (T, n, 2)` (lineární interpolace).
2. **Vlastní výpočet:** `min_distance_continuous(start, end) -> (d_min, i, j, s)` – pro dvojici dronů s relativní polohou $\mathbf p$ na začátku a relativním posunem $\mathbf q$ za celý přelet je čtverec vzdálenosti $|\mathbf p + s\,\mathbf q|^2$, $s \in [0, 1]$, kvadratická funkce $s$ s minimem ve vrcholu paraboly $s^* = -\mathbf p\cdot\mathbf q / |\mathbf q|^2$ oříznutém na $[0, 1]$; pro $\mathbf q = \mathbf 0$ (dvojice letí souběžně) je vzdálenost konstantní. Spočti to **broadcastingem najednou pro všechny dvojice** (diagonálu vyřaď).
3. **Srovnání s knihovnou:** časová osa nejmenší vzdálenosti po snímcích přes `scipy.spatial.distance.pdist(P).min()`; geofence z `scipy.spatial.ConvexHull(body)` (ve 2D je `.volume` plocha a `.area` obvod).
4. **Kontroly v `check.py`:** *přesný případ:* varianta A je v každém okamžiku zmenšená otočená mřížka – nejmenší vzdálenost v čase $s$ odvoď ručně – a obal výchozí mřížky (obdélník) má plochu a obvod spočtené ručně; *vlastnost:* spojité minimum ≤ minimum přes snímky a dvojice s $\mathbf q = \mathbf 0$ nespadne do dělení nulou; *reference:* spojité minimum vs. `pdist` na velmi jemných snímcích.
5. **Rozhodni a zdůvodni:** (a) jak často musí hlídač kontrolovat? **Před výpočtem** zapiš, jak moc se u varianty B liší minimum přes snímky od spojitého minima pro 0,5 / 1 / 2 / 10 kontrol za sekundu, pak porovnej a zvol frekvenci; (b) chyba polohy: každý dron je od plánované polohy nejvýš $\varepsilon$ daleko (RTK 5 cm, běžná GPS 2 m), takže dva drony mohou být o $2\varepsilon$ blíž než v plánu – je zvolená varianta bezpečná pro obě $\varepsilon$ a jaký nejmenší krok mřížky by s GPS potřebovala?

*Rozšíření (nepovinné):* vlastní konvexní obal (Andrewův monotónní řetězec) proti `ConvexHull`.

### Výstupy k prezentaci
- půdorys show (stopy dronů obou variant) s konvexním obalem všech poloh;
- časová osa nejmenší vzdálenosti pro A a B s prahem 1,5 m a vyznačeným spojitým minimem;
- odpověď pilotovi a úřadu: doporučená varianta, tabulka bezpečnosti pro $\varepsilon = 0$ / 5 cm / 2 m, frekvence kontroly, potřebný krok mřížky a plocha geofence.

---

## 07. Jak dlouho visí družice Molnija vysoko? Keplerova rovnice Newtonovou metodou
*Navazuje na:* ZMA (elipsa), MA1 (derivace, tečna, věta o střední hodnotě); VVP B05–B06 (NumPy, Matplotlib), B08 (`root_scalar`) · *Odhad:* M 2 · A 1 · I 1 · N 1 (Σ 5) · ≈ 8–10 h

### Problém
Komunikační družice na dráze typu Molnija obletí Zemi za $T = 43\,082$ s po protáhlé elipse s výstředností $e = 0{,}74$ (perigeum ≈ 528 km, apogeum ≈ 39 840 km nad povrchem). Operátor chce vědět, kolik hodin za oběh je družice výš než 20 000 km, a tabulku polohy po minutách, v níž numerická chyba řešiče způsobí nejvýš 1 m. Model ber jako daný: Země je v ohnisku elipsy (počátku), velká poloosa $a = (\mu T^2/4\pi^2)^{1/3}$ ($\mu = 398\,600{,}4418$ km³/s², $R_\oplus = 6378{,}137$ km) a poloha v čase $t$ od průletu perigeem je $x = a(\cos E - e)$, $y = a\sqrt{1-e^2}\sin E$, $r = a(1 - e\cos E)$, kde parametr $E$ splňuje **Keplerovu rovnici** $F(E) = E - e\sin E - M = 0$, $M = 2\pi t/T$ (radiány, km, s). Pro každé $t$ ji řešíš **Newtonovou metodou** $E_{k+1} = E_k - F(E_k)/F'(E_k)$ (tečna z MA1).

### Co uděláš
1. **Model a data:** konstanty s jednotkami, `position(t, T, e, mu) -> (x, y, r)`; $e \notin [0, 1)$ → `ValueError`, nekonvergence řešiče → `RuntimeError`.
2. **Vlastní výpočet:** `solve_kepler(M, e, E0="M", tol=1e-12, maxiter=100, history=False) -> (E, n_iter, ok)` – Newtonova metoda pro jedno $M$, `ok` říká, zda konvergovala; s `history=True` vrátí navíc pole všech iterací $E_k$. Zastav, když $|F(E)| \le (1 - e)\cdot$`tol`: protože $F'(E) \ge 1 - e$, plyne z věty o střední hodnotě $|E - E^*| \le$ `tol`. Start $E_0 = M$ nebo $E_0 = \pi$; pro pole časů stačí smyčka.
3. **Srovnání s knihovnou:** `scipy.optimize.root_scalar(..., method="brentq", bracket=[0, 2*np.pi], xtol=1e-14)` na 2000 náhodných $M$.
4. **Kontroly v `check.py`:** *přesný případ:* zvol $E$, spočti $M = E - e\sin E$ a ověř návrat; pro $e = 0$ vyjde $E = M$; *vlastnost:* na $[0, \pi]$ platí $M \le E \le M + e$; *reference:* rozdíl proti `brentq` je pod `tol`.
5. **Rozhodni a zdůvodni:** (a) start: **předem zapiš**, který start bude potřebovat víc iterací a zda některý může selhat; pak změř největší `n_iter` a počet nezkonvergovaných případů na $10^5$ hodnotách $M \in [0, 2\pi]$ pro Molniji a pro kometu ($e = 0{,}99$) a doporuč start; (b) tolerance: poloha se při změně $E$ o $\delta E$ posune nejvýš o $a\,|\delta E|$ – jakou `tol` zvolíš pro 1 m a kolik iterací ušetří proti `tol = 1e-12`?

*Rozšíření (nepovinné):* prostá iterace $E_{k+1} = M + e\sin E_k$ a srovnání její rychlosti konvergence s Newtonovou metodou.

### Výstupy k prezentaci
- dráha Molniji s body po 1 h a graf výšky $r - R_\oplus$ během 24 h s vyznačenou dobou nad 20 000 km;
- semilog graf chyby $|E_k - E^*|$ Newtonovy metody pro $M = 1$ ($E^*$ z `brentq`, `xtol=1e-15`) s komentářem, proč se počet platných číslic zhruba zdvojuje, a tabulka iterací pro oba starty a obě výstřednosti;
- odpověď operátorovi: doba nad 20 000 km v hodinách – přesně z $E_h$, kde $\cos E_h = (1 - r_h/a)/e$, $r_h = R_\oplus + 20\,000$ km, a pro kontrolu navzorkováním polohy po 60 s (proč se vzorkování může splést až o dva kroky?) – a doporučená `tol` a start řešiče.

---

## 08. Přímý volný kop přes zeď: pomáhá odpor vzduchu střelci?
*Navazuje na:* ZF (Newtonovy zákony, šikmý vrh), MA1 (derivace, Taylor → řád metody); VVP B06 (Matplotlib), B08 (vlastní RK4, `solve_ivp`, pozorovaný řád) · *Odhad:* M 1 · A 1 · I 2 · N 2 (Σ 6) · ≈ 9–10 h

### Problém
Přímý volný kop 20 m před brankou, přímo proti jejímu středu: zeď stojí 9,15 m od míče a s výskokem sahá do 2,1 m, spodní hrana břevna je ve 2,44 m. Trenér se ptá: jakou rychlostí a pod jakým úhlem kopnout, aby míč přeletěl zeď a prošel pod břevnem, a jak přesně musí hráč úhel trefit? Míč $m = 0{,}43$ kg, $R = 0{,}11$ m, vzduch $\rho = 1{,}2$ kg/m³, $g = 9{,}81$ m/s². Model (svislá rovina, bez rotace, zeď a branka jako svislice): $\dot x = v_x$, $\dot y = v_y$, $\dot v_x = -k|\mathbf v|v_x$, $\dot v_y = -g - k|\mathbf v|v_y$, $k = \rho C_d \pi R^2/(2m)$, start $x = 0$, $y = R$, $\mathbf v_0 = v_0(\cos\theta, \sin\theta)$. Kop projde, když střed míče má v $x = 9{,}15$ m výšku $\ge 2{,}1 + R$ a v $x = 20$ m výšku v $[R,\ 2{,}44 - R]$. $C_d$ přesně neznáme, proto tři scénáře $C_d \in \{0;\ 0{,}25;\ 0{,}45\}$. Bez odporu je dráha parabola, s odporem už vzorec nemáš.

### Co uděláš
1. **Model a data:** pravá strana `rhs(state, k)` pro stav $(x, y, v_x, v_y)$, konstanty s jednotkami, úhly v API ve stupních.
2. **Vlastní výpočet:** vlastní **RK4 s pevným krokem** $h$: `rk4_step(state, k, h)`; **dostaneš** obal `shoot(step_fn, v0, theta, k, h) -> (y_wall, y_goal, t_goal)`, který tvým krokem integruje, dokud míč nepřejde $x = 20$ m nebo nespadne pod $y = R$, a výšku ve svislici dopočte lineární interpolací mezi dvěma kroky (nedosažená svislice = `nan`). Napiš `window_width(v0, k, h)` – šířku okna úhlů (rozdíl největšího a nejmenšího úhlu, který projde, na úhlech $5°$–$45°$ po 0,1°) – a spočti ji pro rychlosti 16–30 m/s po 0,25 m/s.
3. **Srovnání s knihovnou:** `solve_ivp` (DOP853, `rtol=atol=1e-11`) s terminální událostí `x - 20` na několika kopech: rozdíl výšky na brankové čáře.
4. **Kontroly v `check.py`:** *přesný případ:* bez odporu $y(x) = R + x\tan\theta - \frac{g x^2}{2v_0^2\cos^2\theta}$ proti `shoot` pro $v_0 = 20$ m/s, $\theta = 20°$; *řád konvergence:* stav v pevném čase $t = 1$ s pro $C_d = 0{,}25$ a $h = 0{,}1 … 0{,}0125$ – sklon 4 v log-log (proč bez odporu nic nevidíš?); *reference:* `solve_ivp`.
5. **Rozhodni a zdůvodni:** (a) krok $h$ pro přesnost 1 cm na brankové čáře z naměřených chyb proti `solve_ivp` (výška na čáře konverguje pomaleji než stav v pevném čase, protože lineární interpolace má podle Taylora chybu úměrnou $h^2$); (b) „nejlepší kop“ = nejrychlejší, jehož okno úhlů je aspoň 2° (rezerva ±1°): **před výpočtem** zapiš, zda s odporem vzduchu hráč kopne tvrději, nebo slaběji, a zda bude míč u branky dřív, nebo později; pak porovnej pro všechny tři $C_d$ – který závěr nezávisí na neznámém $C_d$?

*Rozšíření (nepovinné):* mapa výsledku kopu (projde / zeď / břevno / nedoletí) v rovině $(\theta, v_0)$ pro tři $C_d$.

### Výstupy k prezentaci
- dráhy několika kopů se zdí a brankou v měřítku, bez odporu a s odporem;
- log-log graf chyby vs. $h$ (stav v $t = 1$ s a výška na brankové čáře) s referenčními sklony;
- odpověď trenérovi: graf šířky okna úhlů vs. $v_0$ pro tři $C_d$ s čarou 2° a tabulka nejlepšího kopu (rychlost, úhel, okno, doba letu) s doporučením.

---

## 09. Rozkmitá se ten dům? Vlastní frekvence desetipatrové budovy
*Navazuje na:* LA (vlastní čísla a vektory symetrických matic), ZF (Newtonův zákon, Hookova síla), MA1 (derivace); VVP B06 (`eigh`), B08 (vlastní RK4) · *Odhad:* M 2 · A 1 · I 2 · N 1 (Σ 6) · ≈ 9–10 h

### Problém
Statik posuzuje desetipatrovou budovu v Karviné, kde důlní otřesy rozkmitávají základy vodorovně v pásmu **2–8 Hz** (pásmo je zadané pro úlohu, není to norma a výsledek není posudek). Model „smykový rám“ (SI): patro $i$ je hmotný bod $m_i = 320$ t, sloupy mezi patry $i-1$ a $i$ působí silou $k_i\,(x_i - x_{i-1})$, $k_i = 565{,}5$ MN/m, základ je pevný ($x_0 = 0$), střecha volná. Newtonův zákon pro posunutí pater dá $M\ddot{\mathbf x} + K\mathbf x = -M\mathbf 1\,a_g(t)$, $M = \mathrm{diag}(m_i)$, $K$ tridiagonální ($K_{ii} = k_i + k_{i+1}$, $K_{i,i+1} = K_{i+1,i} = -k_{i+1}$, $k_{11} = 0$). Volné kmity $\mathbf x = \boldsymbol\varphi\cos\omega t$ vedou na $K\boldsymbol\varphi = \omega^2 M\boldsymbol\varphi$, $f = \omega/2\pi$; `scipy.linalg.eigh(K, M)` to řeší přímo (pro diagonální $M$ totéž jako vlastní čísla symetrické matice $M^{-1/2}KM^{-1/2}$). Majitel se ptá: které vlastní frekvence padnou do pásma, jak velké kmity střechy při nich hrozí a jak to změní nádrž na střeše (+150 t) nebo levnější, méně tuhé sloupy v horních patrech?

### Co uděláš
1. **Model a data:** `stiffness_mass(m, k) -> (K, M)` pro libovolná kladná $m_i, k_i$ (jinak `ValueError`); scénáře S1 rovnoměrná budova, S2 $k_i$ lineárně od $1{,}0\,k$ (1. podlaží) do $0{,}6\,k$ (10.), S3 = S1 + 150 t na střeše.
2. **Vlastní výpočet:** `roof_amplitude(m, k, f, dt, T=50, alpha=0.25, a0=0.5, history=False)` – vlastním RK4 integruj od klidu rovnici $\ddot{\mathbf x} = -\alpha\dot{\mathbf x} - M^{-1}K\mathbf x - a_0\sin(2\pi f t)\,\mathbf 1$ (útlum úměrný rychlosti, $\alpha$ v s⁻¹, $a_0$ v m/s²) a vrať amplitudu střechy v ustáleném stavu, max $|x_{10}|$ za posledních 10 s (s `history=True` vrátí navíc pole časů a průběh $x_{10}(t)$); spočti ji pro vlastní frekvence uvnitř pásma ve všech třech scénářích. Frekvence a tvary kmitů dá `scipy.linalg.eigh(K, M)`.
3. **Srovnání s knihovnou:** `scipy.integrate.solve_ivp` (`rtol=1e-9`) na téže rovnici pro jedno buzení – shoda amplitudy střechy s tvým RK4.
4. **Kontroly v `check.py`:** *přesný případ:* rovnoměrná budova má $\omega_r = 2\sqrt{k/m}\,\sin\frac{(2r-1)\pi}{2(2n+1)}$ – porovnej s `eigh`; *vlastnost:* RK4 bez útlumu a buzení, start z tvaru kmitu $\boldsymbol\varphi_r$, se po periodě $1/f_r$ vrátí do počátečního stavu; *vlastnost:* přidaná hmota žádnou frekvenci nezvýší.
5. **Rozhodni a zdůvodni:** (a) nádrž, nebo měkčí sloupy? **Před výpočtem** S2 a S3 zapiš, kterým směrem se frekvence posunou a zda některý mód překročí hranici pásma; pak porovnej frekvence a amplitudy střechy a rozhodni, kterou úpravu majiteli nedoporučíš; (b) krok $\Delta t$: zvol ho tak, aby se amplituda střechy při zmenšení kroku na polovinu změnila o méně než 0,1 mm, a vysvětli, proč musí být krok malý vůči periodě nejvyšší vlastní frekvence (i když ji nebudíš).

*Rozšíření (nepovinné):* délka simulace – z toho, že volné kmity slábnou jako $e^{-\alpha t/2}$, odhadni, kdy přechodový děj klesne pod 1 %, a ukaž, o kolik se splete $T = 15$ s.

### Výstupy k prezentaci
- schéma budovy s prvními třemi tvary kmitů;
- průběh $x_{10}(t)$ při buzení na 2. vlastní frekvenci a o 5 % vedle (náběh rezonance, odeznění přechodového děje), s křivkou `solve_ivp` pro rezonanční případ a rozdílem amplitud;
- odpověď majiteli: tabulka $f_1$–$f_6$ a amplitud střechy pro S1–S3 s vyznačením, co padá do pásma, a doporučení s amplitudou střechy v mm.

---

## 10. Dostane každý tranzistor svůj volt? Úbytek napětí v napájecí síti čipu
*Navazuje na:* LA (soustavy lineárních rovnic), NLA1 (Gaussova–Seidelova metoda), UPR (pole, cykly); VVP B04–B06 (NumPy, `np.linalg.solve`); Ohmův a Kirchhoffův zákon vysvětluje zadání · *Odhad:* M 1 · A 1 · I 2 · N 2 (Σ 6) · ≈ 9–10 h

### Problém
Napájení čipu 2 × 2 mm je mřížka měděných vodičů, zjednodušeně **21 × 21 uzlů**; sousední uzly spojuje úsek s odporem $R_0 = 0{,}5\ \Omega$. Napětí $V_{dd} = 1{,}0$ V přivádějí kontaktní plošky (pady): uzel s padem má napětí přesně 1 V. Každý uzel odebírá 1 mA, výpočetní jádro (řádky 6–9, sloupce 11–14, indexy od 0) navíc 10 mA na uzel. Pro pokles $d_i = V_{dd} - v_i$ dá Ohmův zákon (proud úsekem je $(v_i - v_j)/R_{ij}$) a Kirchhoffův zákon (co do uzlu přiteče, to se v něm odebere) v každém uzlu bez padu rovnici $\sum_j (d_i - d_j)/R_{ij} = \ell_i$ (součet přes sousedy $j$, $\ell_i$ odběr), v uzlu s padem $d_i = 0$. Návrhové pravidlo: $1{,}2\,d_{\max} \le 50$ mV (20 % rezerva na nepřesnost modelu). Návrhář porovnává čtyři rozmístění padů: po obvodu každý 10. uzel (8 padů) nebo každý 5. (16 padů), pravidelná síť uzlů s oběma indexy dělitelnými 10 (9 padů) nebo 5 (25 padů). Které rozmístění splní pravidlo s nejmenším počtem padů a kde je nejhorší místo?

### Co uděláš
1. **Model a data:** síť jako seznam spojení `(i, j, R)` – **dostaneš** generátor mřížky a rozmístění padů; tvé funkce musí fungovat pro libovolný seznam spojení. `assemble(n_nodes, edges, pads) -> (G, free)` sestaví matici smyčkou přes spojení (každé přičte $1/R$ na dvě místa diagonály a odečte na dvě mimo ni) a vrátí její část pro uzly bez padu `free`.
2. **Vlastní výpočet:** Gaussova–Seidelova metoda `relax(edges, load, pads, tol, maxiter) -> (d, n_rounds)`: každý uzel bez padu nahraď váženým průměrem sousedů plus členem odběru, $d_i \leftarrow \big(\ell_i + \sum_j d_j/R_{ij}\big) / \sum_j 1/R_{ij}$, nové hodnoty používej hned a opakuj, dokud největší změna za kolo není menší než `tol` (`RuntimeError` po `maxiter` kolech).
3. **Srovnání s knihovnou:** `np.linalg.solve` na zúžené soustavě (≈ 430 neznámých, hustá matice stačí).
4. **Kontroly v `check.py`:** *přesný případ:* řetízek uzlů 0–1–2–3 s padem v uzlu 0 a odběrem $I$ v uzlech 1–3 – poklesy spočti ručně; *vlastnost:* součet proudů tekoucích z padů = součet odběrů uzlů bez padu; *reference:* `relax` vs. `solve` na nejhorším rozmístění, tolerance testu odvozená z `tol`.
5. **Rozhodni a zdůvodni:** (a) `tol` relaxace pro přesnost poklesu 0,01 mV (největší absolutní chyba): **předem zapiš**, zda stačí `tol` = 0,01 mV; pak změř skutečnou chybu vůči `solve` pro několik `tol` a vysvětli rozdíl mezi „malou změnou“ a „malou chybou“; (b) rozmístění padů: odhadni, kde bude nejhorší místo a které rozmístění vyhraje, pak porovnej s výpočtem a doporuč.

*Rozšíření (nepovinné):* výpadek úseku – postupně odeber každý ze 40 úseků, které se dotýkají jádra, a zjisti, zda pravidlo platí i po nejhorším výpadku.

### Výstupy k prezentaci
- mapy poklesu pro čtyři rozmístění padů se stejnou barevnou škálou a vyznačenými pady;
- log-log graf skutečné chyby relaxace a počtu kol vs. `tol` s čarou požadované přesnosti;
- odpověď návrháři: tabulka největšího poklesu a jeho polohy pro čtyři rozmístění proti pravidlu a doporučené rozmístění.

---

## 11. Sinus pro řídicí jednotku motoru: co nejméně násobení se zaručenou přesností
*Navazuje na:* MA1 (Taylorův polynom se zbytkem), ZMA (polynomy), UPR (cena operací, plovoucí čárka); VVP B03 (aserce, orákula), B04–B06 (NumPy, Matplotlib) · *Odhad:* M 1 · A 1 · I 2 · N 2 (Σ 6) · ≈ 9–10 h

### Problém
Firmware levné řídicí jednotky elektromotoru počítá z úhlu rotoru $x$ (radiány, $|x| \le 10^4$, úhel se mezi resety načítá) hodnotu $\sin x$. Knihovna `math` tam není, jen sčítání, násobení, zaokrouhlení na celé číslo a uložené konstanty; **cena = počet násobení na jedno vyhodnocení v horší větvi**. Funkce má dva kroky: **redukce argumentu** $k = \mathrm{round}(x\cdot\frac2\pi)$, $r = x - k\cdot\frac\pi2$, $|r| \le \frac\pi4$, podle $k \bmod 4$ vrátí $\sin r$, $\cos r$, $-\sin r$, $-\cos r$; a **Taylorův polynom** v 0 vyhodnocený Hornerovým schématem v proměnné $s = r^2$ (např. $1 - \frac s2 + \frac{s^2}{24} = 1 + s\,(-\frac12 + s\cdot\frac1{24})$, tedy od nejvyššího koeficientu $p \leftarrow p\cdot s + c_j$). Zákazník A (24bitový výstup) chce absolutní chybu $\le 10^{-7}$, zákazník B $\le 10^{-12}$; vše ve float64, referencí je `np.sin`. Chybu aproximace pro **všechna** $r$ zaručí v přesné aritmetice Lagrangeův zbytek $|f(r) - T_n(r)| \le |r|^{n+1}/(n+1)!$ (derivace $\sin$ a $\cos$ jsou v absolutní hodnotě $\le 1$); zaokrouhlování ve float64 ověříš jen měřením. Jaký nejmenší stupeň stačí, kolik násobení stojí a platí požadavek v celém rozsahu $x$?

### Co uděláš
1. **Model a data:** `reduce(x) -> (k, r)` pro pole podle vzorce výše; Taylorovy koeficienty $\pm 1/j!$ pro $\sin$ (lichý polynom) a $\cos$ (sudý); `mult_count(n_sin, n_cos)` – počet násobení v horší větvi včetně redukce.
2. **Vlastní výpočet:** `eval_sin(r, n)`, `eval_cos(r, n)` – Horner v $r^2$; `certified_degree(h, tol, func)` – nejmenší stupeň, jehož zbytek na $[-h, h]$ zaručí `tol`; vektorizované `my_sin(x, tol)`.
3. **Srovnání s knihovnou:** `np.sin` na husté síti $r \in [-\frac\pi4, \frac\pi4]$ (chyba jádra) a na celé funkci pro náhodná $|x| \le 10^4$.
4. **Kontroly v `check.py`:** *přesný případ:* `my_sin(0)` je přesně 0 (`np.testing.assert_array_equal`) a počet násobení pro zvolené stupně spočtený ručně; *vlastnost:* lichost `my_sin(-x)` = `-my_sin(x)` přes `np.testing.assert_array_equal` (zdůvodni, proč tu smí platit přesná rovnost hodnot) a změřená chyba jádra leží pod odhadem zbytku; *reference:* `my_sin` vs. `np.sin` pro $|x| \le 100$ s tolerancí odvozenou z požadavku.
5. **Rozhodni a zdůvodni:** (a) **před měřením** předpověz ze zbytku stupně jader pro A a B a pak je porovnej se změřenými; o kolik stupňů ušetříš, když využiješ, že $\sin$ má nulové sudé a $\cos$ nulové liché koeficienty ($T_{2m+1} = T_{2m+2}$ pro sinus, $T_{2m} = T_{2m+1}$ pro kosinus, takže smíš použít zbytek o řád vyšší)? (b) platnost v celém rozsahu: z grafu chyby vs. $|x|$ urči, zda a odkud zhruba přestává platit požadavek B (konstanta $\frac\pi2$ i součin $k\cdot\frac\pi2$ se ve float64 zaokrouhlí, chyba řádově $10^{-16}|x|$), a rozhodni, co zákazníkovi B nabídneš (doložené nesplnění je platný výsledek).

*Rozšíření (nepovinné):* jediné jádro $\sin$ na $[-\frac\pi2, \frac\pi2]$ ($k = \mathrm{round}(x/\pi)$) a srovnání stupně a počtu násobení se dvěma jádry.

### Výstupy k prezentaci
- průběh chyby jádra $T_n(r) - \sin r$ na $[-\frac\pi4, \frac\pi4]$ pro stupně zvolené pro A a B s mezí ze zbytku;
- log-log graf chyby `my_sin` vs. $|x|$ pro jádra A a B s obálkou $10^{-16}|x|$ a čarami tolerancí;
- odpověď zákazníkům: tabulka tolerance → předpovězené a změřené stupně jader a počet násobení včetně redukce, doporučení pro A a B (včetně rozsahu $|x|$, kde B platí).

---

## 12. Proč jsou koule tečkované? Ray tracing kulečníkového stolu se stíny
*Navazuje na:* ZMA (kvadratická rovnice, přímka, rovina, koule, kuželosečky), LA (skalární a vektorový součin), UPR (plovoucí čárka); VVP B04–B06 (broadcasting, Matplotlib) · *Odhad:* M 1 · A 1 · I 2 · N 2 (Σ 6) · ≈ 9–10 h

### Problém
Aplikace pro trénink kulečníku vykresluje náhled stolu metodou *ray tracing*: pro každý pixel vyšle z kamery paprsek $\mathbf p(t) = \mathbf o + t\,\mathbf d$ ($|\mathbf d| = 1$, $t > 0$) a hledá nejbližší průsečík. Na stole (rovina $z = 0$) leží tři koule o poloměru $R = 28{,}6$ mm se středy $(0, 0, R)$, $(90, 40, R)$, $(-70, 60, R)$ mm; bodové světlo visí ve výšce $H = 1{,}5$ m nad stolem přímo nad první koulí (počítej v metrech). Dosazení paprsku do $|\mathbf p - \mathbf c|^2 = R^2$ dá $t^2 + 2bt + c_0 = 0$, $b = \mathbf d\cdot(\mathbf o - \mathbf c)$, $c_0 = |\mathbf o - \mathbf c|^2 - R^2$; rovina dá $t = -o_z/d_z$. Normála koule v bodě zásahu je $(\mathbf p - \mathbf c)/R$, normála stolu $(0, 0, 1)$; jas je $a + (1 - a)\max(0, \mathbf n\cdot\boldsymbol\ell)$ ($\boldsymbol\ell$ jednotkový směr ke světlu, $a = 0{,}15$), a když *stínový paprsek* z bodu ke světlu protne kouli v $t_\min < t <$ vzdálenost ke světlu, zůstane jen $a$. Vývojář hlásí, že osvětlené koule jsou posety černými tečkami („shadow acne“), a trenér chce vědět, jak velký je stín koule na stole.

### Co uděláš
1. **Model a data:** **dostaneš** šablonu s kamerou (pole směrů paprsků `(300, 300, 3)` z bodu $\mathbf e = (0; -0{,}6; 0{,}4)$ m), funkcí `nearest_hit`, která z tvých průsečíků vybere nejbližší objekt a vrátí bod a normálu, a funkcí, která z nich a z příznaku stínu složí obrázek; scéna je seznam koulí + rovina.
2. **Vlastní výpočet:** `hit_sphere(o, d, c, R, t_min) -> t` vektorizovaně přes paprsky (nejmenší kořen $> t_\min$, jinak `inf`), `hit_plane` a `in_shadow(p, light, t_min)` – stínový paprsek; `shadow_area(h)` – plocha stínu **jen první koule** na čtverci stolu $[-50, 50]^2$ mm: středy buněk mřížky s krokem $h$, z nichž je světlo zakryté (`in_shadow`), krát $h^2$.
3. **Srovnání s knihovnou:** `np.roots([1, 2*b, c0])` (vrací oba kořeny, při minutí komplexní) pro vzorek 100 paprsků vs. `hit_sphere`.
4. **Kontroly v `check.py`:** *přesný případ:* paprsek z $(-D, 0, R)$ ve směru osy $x$ zasáhne první kouli v $t = D - R$; *přesný případ:* stín koule pod světlem přímo nad ní je kruh o poloměru $\rho = HR/\sqrt{(H - R)^2 - R^2}$ (řez tečného kužele rovinou stolu) – `shadow_area` s jemným $h$ proti $\pi\rho^2$; *vlastnost:* body zásahu leží na kouli ($\big||\mathbf p - \mathbf c| - R\big| \lesssim 10^{-14}$ m).
5. **Rozhodni a zdůvodni:** (a) $t_\min$ stínových paprsků: tečky měř na scéně jen s první koulí, kde žádný osvětlený pixel koule ($\mathbf n\cdot\boldsymbol\ell > 0$) ve stínu být nemá. **Před výpočtem** zapiš, zda při $t_\min = 0$ tečky čekáš a proč (bod zásahu je spočten se zaokrouhlením, leží o kousek nad nebo pod povrchem), a odhadni řád $t_\min$, který je odstraní; pak změř podíl teček vs. $t_\min$ a zopakuj pro scénu zadanou v milimetrech; (b) krok $h$, aby plocha stínu měla chybu pod 1 %: předpověz z hrubého odhadu „chybné buňky jsou jen u okraje, chyba $\lesssim$ obvod $\cdot\,h/2$“, pak změř skutečnou chybu vs. $h$ a vysvětli rozdíl.

*Rozšíření (nepovinné):* měkké stíny – světlo jako malý kotouč, Monte Carlo přes body světla, plocha polostínu.

### Výstupy k prezentaci
- náhled scény se třemi koulemi s tečkami ($t_\min = 0$) a po opravě;
- graf podílu tečkovaných pixelů vs. $t_\min$ (scéna v m a v mm) a log-log chyba plochy stínu vs. $h$ s hrubým odhadem;
- odpověď vývojáři a trenérovi: plocha stínu v cm², doporučené $t_\min$ vztažené k velikosti scény a proč.

---

## 13. Vrtačka plošných spojů: v jakém pořadí vrtat díry
*Navazuje na:* ALG I (TSP, úplné prohledávání, permutace, složitost), ZF (rovnoměrný pohyb); VVP B05–B07 (broadcasting, Matplotlib, kontroly) · *Odhad:* M 1 · A 2 · I 2 · N 1 (Σ 6) · ≈ 8–10 h

### Problém
Dílna vyrábí sérii 200 desek plošných spojů 160 × 100 mm, každá má 268 děr; vrtání díry trvá 1 s bez ohledu na pořadí, přejezdy mezi dírami ale na pořadí závisí. Idealizovaná CNC vrtačka (bez zrychlování) pohání osy x a y dvěma motory **současně** rychlostmi $v_x = v_y = 25$ mm/s, takže přejezd trvá $t_{ij} = \max(|\Delta x|/v_x,\ |\Delta y|/v_y)$. Hledáš uzavřenou trasu z výchozí polohy $(0, 0)$ přes všechny díry a zpět s nejmenším součtem časů – problém obchodního cestujícího z ALG I, který přesně umíš úplným prohledáváním jen pro ≈ 10 bodů. Dnes stroj vrtá v pořadí z exportního souboru (po součástkách); mistr se ptá, kolik ušetří pravidlo „jeď vždy k nejbližší nevrtané díře“ a jestli se vyplatí něco lepšího.

### Co uděláš
1. **Model a data:** **dostaneš** generátor desek `make_board(seed)` (díry v pořadí „jako v souboru“, bod 0 je $(0, 0)$, celkem 269 bodů); napiš `travel_times(xy, vx, vy) -> T` – matici časů broadcastingem.
2. **Vlastní výpočet:** trasa = permutace `0..n-1` začínající nulou; `tour_time(T, tour)`, `nearest_neighbour(T, start)` (při shodě nejmenší index), `best_nearest_neighbour(T)` – nejbližší soused ze všech $n$ startů, nejlepší cyklus pootočený tak, aby začínal nulou; `brute_force(T)` přes `itertools.permutations(range(1, n))` pro $n \le 10$ (kolik je permutací a jak roste čas s $n$?).
3. **Srovnání s knihovnou:** matice časů = `scipy.spatial.distance.cdist(xy / [vx, vy], xy / [vx, vy], "chebyshev")` (vysvětli, proč to platí).
4. **Kontroly v `check.py`:** *přesný případ:* mřížka 2 × 4 bodů s roztečí 1 a $v_x = v_y = 1$ – optimum spočti ručně a porovnej s `brute_force`; *vlastnost:* žádná heuristika nedá kratší trasu než `brute_force` a obrácená trasa má stejný čas (náhodné malé instance); *reference:* vlastní matice = `cdist` (relativně $10^{-12}$).
5. **Rozhodni a zdůvodni:** (a) heuristika: **předem zapiš** (a commitni), o kolik procent bude nejbližší soused z bodu 0 v průměru horší než optimum a kolik z toho dohoní zkoušení všech startů; pak změř na 100 instancích s 9 body rovnoměrně náhodně ve čtverci 100 × 100 mm průměrnou a nejhorší pozorovanou ztrátu a kolikrát metoda trefí optimum (shoda na relativní $10^{-9}$) a vyber heuristiku pro desky; (b) mez přesného řešení: z počtu permutací $(n-1)!$ a změřeného času pro $n = 8, 9, 10$ urči největší $n$, které úplné prohledávání stihne do 1 minuty, a vysvětli mistrovi, proč pro 269 bodů přesné optimum nedostane.

*Rozšíření (nepovinné):* 2-opt (prohazuj dvě hrany trasy, dokud se zkracuje) a jeho zisk proti nejlepšímu startu.

### Výstupy k prezentaci
- deska s dírami a trasou ve třech panelech (pořadí ze souboru / nejbližší soused / nejlepší start) s časy přejezdů v titulcích;
- histogram ztráty proti optimu pro 100 instancí s 9 body (obě heuristiky) s vyznačenou předpovědí;
- odpověď mistrovi: tabulka 10 desek (`seed` 0–9; pořadí ze souboru / nejbližší soused / nejlepší start – čas přejezdů na desku a na sérii 200 desek, podíl z celkového času včetně vrtání, úspora v hodinách, čas výpočtu trasy) a doporučená metoda.

---

## 14. Lesní požár: kdy oheň projde celým lesem
*Navazuje na:* UPR (2D pole, cykly), ALG I (průchod grafem); VVP B05 (masky, řezy, `default_rng`), B06–B07 (Matplotlib, kontroly) · *Odhad:* M 1 · A 2 · I 2 · N 1 (Σ 6) · ≈ 8–10 h

### Problém
Lesník plánuje výsadbu 400 × 400 m se stromy v rastru 2 m, tj. mřížku $L \times L$ s $L = 200$; po probírce zůstane každé políčko stromem s pravděpodobností $p$ (hustota), jinak je prázdné. Zjednodušený model požáru: v kroku 0 hoří všechny stromy v levém sloupci (požár od silnice); v každém dalším kroku chytnou dosud nehořící stromy, které sousedí (vlevo, vpravo, nahoře, dole) s hořícím stromem, a hořící stromy dohoří – každý strom vzplane nejvýš jednou (je to průchod grafem po vrstvách, jak ho znáš z ALG I). Kroky jsou kroky modelu, ne minuty. Lesníka zajímá, jak často oheň dojde až k pravému okraji a jakou nejvyšší hustotu by model ještě připustil.

### Co uděláš
1. **Model a data:** `forest(L, p, rng)` = `rng.random((L, L)) < p`; pro všechny hodnoty $p$ použij **jedno** pole náhodných čísel $U$ (`U < p`) – vzniknou vnořené lesy (strom lesa pro menší $p$ je i v lese pro větší $p$).
2. **Vlastní výpočet:** `burn(forest)` – simulace krok za krokem maskami NumPy: sousedy hořících políček získáš posunutím booleovského pole o jedno políčko řezy (ne `np.roll` – proč?); vrací mřížku kroků vzplanutí (−1 = neshořelo), z ní `crosses` (shořel strom v pravém sloupci). `crossing_frequency(L, ps, n_forests, rng)` – Monte Carlo: pro každý les (pole $U$) projdi všechny hodnoty $p$.
3. **Srovnání s knihovnou:** `scipy.ndimage.label(forest)` očísluje souvislé skupiny stromů (sousedé přes hranu, 0 = bez stromu); shořet musí přesně stromy ze skupin s nenulovou značkou, které mají strom v levém sloupci.
4. **Kontroly v `check.py`:** *přesný případ:* v plném lese vzplane strom ve sloupci $j$ přesně v kroku $j$ a pro $p = 0$ nehoří nic; *vlastnost:* na vnořených lesech průchod s rostoucím $p$ nikdy nezmizí; *reference:* shoda s `ndimage.label` na náhodných lesech.
5. **Rozhodni a zdůvodni:** (a) „bezpečná“ hustota v modelu: nejvyšší $p$ z mřížky 0,50; 0,51; …; 0,65, při kterém oheň projde nejvýš ≈ 1 lesem z 20 (cílová četnost 5 %), pro $L = 50, 100, 200$ – **předem zapiš** (a commitni), jak se odpověď změní s velikostí lesa, pak vysvětli shodu či rozpor; (b) spolehlivost: pevný rozpočet 200 lesů pro každé ze tří semínek – porovnej tři odhady „bezpečné“ hustoty, uveď jejich rozpětí a rozhodni, jakou hodnotu a s jakou výhradou lesníkovi sdělíš.

*Rozšíření (nepovinné):* výčet všech $2^9$ lesů 3 × 3 (`itertools.product`) jako přesná hodnota četnosti při $p = 1/2$ a test Monte Carlo proti ní.

### Výstupy k prezentaci
- tři lesy $L = 200$ (pod, u a nad prudkou změnou četnosti, kterou najdeš) obarvené krokem vzplanutí;
- graf četnosti průchodu vs. $p$ pro tři velikosti lesa (tři semínka jako tři čáry) s vyznačenou hranicí 5 %;
- odpověď lesníkovi: tabulka „bezpečné“ hustoty pro tři $L$ (předpověď, tři odhady, sdělená hodnota) a výhrady modelu (proč to není hotové lesnické doporučení).

---

## 15. Keelingova křivka: kdy CO₂ překročí 450 ppm?
*Navazuje na:* LA (skalární součin, ortogonalita), NLA1 (nejmenší čtverce), MA1 (derivace polynomu); VVP B06 (`np.linalg.lstsq`, `cond`), B08 (bisekce, `brentq`) · *Odhad:* M 2 · A 1 · I 2 · N 1 (Σ 6) · ≈ 9–10 h

### Problém
Observatoř Mauna Loa měří koncentraci CO₂ od roku 1958 (březen 1958: 315,7 ppm, květen 2026: 432,3 ppm). Novinářka chce titulek „CO₂ překročí 450 ppm v roce …“ a ptá se: jak rychle CO₂ roste *dnes* (ppm/rok), jak velký je roční výkyv a kdy 450 ppm poprvé překročí (a) měsíční hodnota podle modelu se sezónním výkyvem, (b) samotný trend. Model $c(t) = \sum_{k=0}^{p} a_k\tau^k + \sum_{j=1}^{2}\big(b_j\cos 2\pi jt + d_j\sin 2\pi jt\big)$, kde $t$ je čas v letech a $\tau = t - 2000$, je lineární v neznámých, takže vznikne přeurčená soustava $A\mathbf x \approx \mathbf c$ ($p + 5$ neznámých, stovky rovnic) pro metodu nejmenších čtverců. Odpověď je podmíněná („pokud bude trend pokračovat jako dosud…“) a rozumné modely se v ní liší – poctivě to podat je součást úlohy.

### Co uděláš
1. **Model a data:** **dostaneš** CSV NOAA `co2_mm_mlo.csv` (měsíce 1958-03 až 2026-09); `load_co2(path)` (řádky s `#` přeskoč; sloupce *decimal date* a *average*); `design_matrix(t, p)` se sloupci $\tau^0, \dots, \tau^p, \cos 2\pi t, \sin 2\pi t, \cos 4\pi t, \sin 4\pi t$ a `fit(t, c, p)` přes `np.linalg.lstsq`. Proč $\tau = t - 2000$ a ne $t$? Porovnej `np.linalg.cond` obou matic.
2. **Vlastní výpočet:** `trend_rate(x, t, p)` – derivace polynomiální části vzorcem; `seasonal_swing(x, p)` – rozdíl maxima a minima sezónní části během roku; `trend_crossing(x, p, level)` – **vlastní bisekce** na intervalu 2026–2060 (ověř, že tam trend roste) s přesností $10^{-6}$ roku; `first_month_above(x, p, level)` – první střed měsíce od roku 2026, kdy model se sezónností dosáhne `level` (vyhodnoť model na měsíční mřížce do roku 2060), jinak `None`.
3. **Srovnání s knihovnou:** `scipy.optimize.brentq` pro průsečík trendu s 450 ppm.
4. **Kontroly v `check.py`:** *přesný případ:* syntetická data $370 + 1{,}9\tau + 0{,}013\tau^2 - \cos 2\pi t + 2{,}7\sin 2\pi t + 0{,}7\cos 4\pi t - 0{,}5\sin 4\pi t$ bez šumu na skutečné časové mřížce → fit vrátí koeficienty s relativní chybou $< 10^{-10}$; *vlastnost:* reziduum $\mathbf r = \mathbf c - A\mathbf x$ je kolmé na sloupce, $\|A^\top\mathbf r\| \le 10^{-10}\,\|A\|_2\,\|\mathbf r\|$ (na skutečných datech); *reference:* vlastní bisekce = `brentq` (na $10^{-6}$ roku).
5. **Rozhodni a zdůvodni:** (a) stupeň $p \in \{1, 2, 3\}$: fituj data 1958–2015 a porovnej chybu předpovědi na 2016–2026, $\text{RMS} = \sqrt{\tfrac1m\sum_i (c_i - \hat c_i)^2}$ v ppm; **předem zapiš** (a commitni), který model vyhraje, a vysvětli, proč nevybírat podle reziduí na fitovaných datech; vybraný model pak přefituj na všechna data; (b) titulek: rozpětí obou dat překročení přes modely $p \in \{2, 3\}$ – jaký titulek obhájíš a jakou výhradu k němu připíšeš?

*Rozšíření (nepovinné):* citlivost dat překročení na začátek použitých dat (1958 / 1980 / 2000).

### Výstupy k prezentaci
- graf dat 1958–2026 s vybraným modelem a předpovědí do roku 2040, čarou 450 ppm a oběma daty překročení;
- tabulka $p$ → RMS na 2016–2026 s předpovědí a graf reziduí vybraného modelu v čase;
- odpověď novinářce: dnešní rychlost růstu, roční výkyv, obě data překročení s rozpětím přes modely a navržený titulek.

---

## 16. Jak dlouhé je pobřeží? Paradox pobřeží
*Navazuje na:* MA1 (limita, logaritmus), ZMA (kružnice a úsečka), UPR (rekurze), NLA1 (nejmenší čtverce); VVP B05–B07 (NumPy, log-log grafy, kontroly), B08 (`curve_fit`) · *Odhad:* M 2 · A 2 · I 1 · N 1 (Σ 6) · ≈ 9–10 h

### Problém
L. F. Richardson si všiml, že španělská a portugalská encyklopedie uváděly délku společné hranice 987 km a 1214 km – rozdíl nemusí být chyba. Měříš-li křivku „pravítkem“ délky $s$ (kružítkem kráčíš po křivce), naměřená délka $L(s)$ s klesajícím $s$ zpravidla roste; u pobřeží v jistém rozsahu měřítek zhruba jako $L(s) \approx C\,s^{1-D}$. Exponent $D$ ber jako **efektivní exponent ve zvoleném rozsahu měřítek** (tzv. fraktální dimenze); pro hladkou křivku $D = 1$ a $L(s)$ má limitu. Agentura pro životní prostředí chce zveřejnit „délku pobřeží“ oblasti Georgiina průlivu u Vancouveru a ptá se: jaké číslo, při jakém měřítku a co o něm musí říct. Data: výšková mapa z Matplotlibu (`topobathy.npz`, 91 × 120 bodů, krok ≈ 2,4 km), pobřeží je vrstevnice 0 m. Metodu ověříš na **Kochově křivce**: skládá se ze 4 kopií sebe sama zmenšených 3×, takže $3^D = 4$.

### Co uděláš
1. **Model a data:** **dostaneš** loader `load_coastline(step=1)` (vrstevnice 0 m s každým `step`-tým bodem mapy, v km; seznam lomených čar, hlavní pobřeží = nejdelší kus) a funkci `circle_segment(c, s, a, b)`, která vrátí bod úsečky $ab$ ve vzdálenosti $s$ od bodu $c$ (kvadratická rovnice s ošetřením zaokrouhlení). Napiš `koch(level)` – rekurzivně: každou úsečku nahraď čtyřmi o třetinové délce, prostřední dvě tvoří stříšku (otočení o 60°).
2. **Vlastní výpočet:** `divider_walk(P, s)` → počet kroků $N$, délka $L = Ns + |\text{poslední bod} - \text{konec}|$ a body kroků: z aktuálního bodu jdi po vrcholech k prvnímu, který je ve vzdálenosti $\ge s$; nový bod leží na úsečce, která k němu vede (leží-li aktuální bod na téže úsečce, začni od něj), přesně ve vzdálenosti $s$ (`circle_segment`); pokračuj od nového bodu. `fit_dimension(s, L)` – sklon přímky $\log L$ vs. $\log s$ přes `np.linalg.lstsq`, $D = 1 - \text{sklon}$.
3. **Srovnání s knihovnou:** `scipy.optimize.curve_fit` mocninného zákona $L = C s^{1-D}$ přímo v $(s, L)$ proti tvému fitu přímky v log-log – vysvětli, proč se odhady $D$ trochu liší.
4. **Kontroly v `check.py`:** *přesný případ:* Kochova křivka úrovně 7 a pravítko $3^{-j}$, $j = 0, \dots, 6$ → $N = 4^j$ a $L = (4/3)^j$ (porovnání vzdálenosti s $s$ potřebuje relativní toleranci – proč?); *vlastnost:* $N$ se nezmění při otočení, posunutí a zvětšení křivky spolu s $s$; *vlastnost:* $L(s)$ nikdy nepřesáhne délku lomené čáry.
5. **Rozhodni a zdůvodni:** (a) rozsah pravítek pro fit $D$ (např. mezi 2,5 a 80 km): pod několika kroky mřížky je vrstevnice jen lomená čára, nad zlomkem velikosti oblasti je kroků málo – ukaž, jak $D$ závisí na zvoleném rozsahu, a vyber ho; závěr „mocninný zákon tu spolehlivě nevidím“ je platný, pokud ho doložíš; (b) **předem zapiš** (a commitni), jak se $L(5\text{ km})$ a $D$ změní pro poloviční rozlišení mapy (`step=2`), pak to změř a vysvětli (změní se i nejdelší kus – proč?); rozhodni, jaké číslo agentuře doporučíš (délka *při uvedeném* měřítku a rozlišení).

*Rozšíření (nepovinné):* počítání krabiček (počet čtverců strany $h$, které křivka zasáhne) jako druhý odhad $D$.

### Výstupy k prezentaci
- mapa s pobřežím a polygony kroků pravítka pro $s = 5, 20, 80$ km s naměřenými délkami v legendě;
- Richardsonův graf $\log L$ vs. $\log s$ (Koch, pobřeží v plném a polovičním rozlišení) s fitovanými sklony a vyznačeným rozsahem fitu;
- odpověď agentuře: tabulka délky pobřeží pro několik měřítek a obě rozlišení, odhad $D$ a doporučené číslo s formulací.

---

## 17. Kudy k rozhledně: který návrh turistické trasy je nejrychlejší
*Navazuje na:* MA1 (Riemannův integrál), MA2 (vrstevnice, gradient a směrová derivace), ZMA (parametrizace úsečky); VVP B05–B06 (NumPy, `contour`), B07 (orákula, řád konvergence), B08 (`quad`) · *Odhad:* M 2 · A 1 · I 2 · N 1 (Σ 6) · ≈ 8–10 h

### Problém
Turistický spolek vybírá ze tří návrhů trasy od parkoviště A = (0; 2000) m k rozhledně B = (5200; 2000) m a chce na rozcestník napsat čas chůze tam i zpět. Terén je dán vzorcem $z(x,y) = 400 + \sum_{k=1}^{3} h_k \exp\!\big(-\frac{(x-x_k)^2}{2a_k^2} - \frac{(y-y_k)^2}{2b_k^2}\big)$ m se členy $(x_k, y_k, h_k, a_k, b_k)$ = hřbet (2500, 1800, 280, 400, 1400), sedlo ve hřbetu (2500, 3200, −120, 400, 350) a kopec s rozhlednou (5200, 2000, 250, 600, 600), vše v metrech. Návrhy jsou lomené čáry: **přímá** A→B, **sedlem** přes bod (2500; 3200) a **jižní obchvat** přes (2500; −1200). Rychlost chůze popisuje Toblerova funkce $W(s) = 6\,e^{-3{,}5\,|s + 0{,}05|}$ km/h, kde $s$ je sklon ve směru chůze; čas v hodinách je $T = \int_0^{\ell} \frac{\mathrm dl}{1000\,W(s(l))}$, kde $l$ je **vodorovná** vzdálenost podél trasy v metrech. Protože $W(s) \ne W(-s)$, liší se čas tam a zpět.

### Co uděláš
1. **Model a data:** **dostaneš** vektorizované funkce `terrain(x, y)` a `grad_terrain(x, y)`; trasy jako pole vrcholů, vrstevnicová mapa s trasami.
2. **Vlastní výpočet:** `walk_time(terrain, vertices, step) -> (cas_h, delka_m, stoupani_m, klesani_m)` (terén je parametr, aby šel v kontrolách nahradit rovinou): každou úsečku rozděl na stejné kroky vodorovné délky ≤ `step`, sklon kroku = rozdíl výšek jeho konců / délka kroku, čas = součet délka/(1000 W) – vektorizovaně, bez smyčky přes kroky.
3. **Srovnání s knihovnou:** `scipy.integrate.quad` na každé úsečce $\mathbf a + l\,\mathbf u$ ($|\mathbf u| = 1$) s přesným sklonem $s(l) = \nabla z(\mathbf a + l\,\mathbf u)\cdot\mathbf u$ (směrová derivace z MA2).
4. **Kontroly v `check.py`:** *přesný případ:* nakloněná rovina $z = 0{,}1x$, 400 m po spádnici – čas nahoru a dolů spočti ručně z $W(\pm 0{,}1)$; *vlastnost:* obrácená trasa prohodí stoupání a klesání a čas je vždy aspoň délka/(6 km/h); *reference:* shoda s `quad` s tolerancí odvozenou z vlastního grafu konvergence.
5. **Rozhodni a zdůvodni:** (a) kterou trasu doporučit: **předem zapiš** (a commitni), která trasa bude nejrychlejší nahoru, zda totéž platí dolů a o kolik minut se liší čas tam a zpět; pak porovnej, vysvětli a rozhodni – zjisti i největší sklon každé trasy a zda doporučit trasu se sklony nad 30 % (Toblerova funkce byla odvozena z chůze po běžných sklonech); (b) délka kroku tak, aby chyba času byla spolehlivě pod 1 min – z log-log grafu rozdílu od `quad` vs. `step` (jaký sklon vidíš a proč je průběh mírně neklidný?), ne zkoušením.

*Rozšíření (nepovinné):* čtvrtá trasa přes hřbet v bodě (2500; $y_w$) a hledání nejlepšího $y_w$ na mřížce.

### Výstupy k prezentaci
- vrstevnicová mapa s A, B a třemi trasami;
- log-log graf rozdílu vlastního součtu od `quad` vs. `step` s referenční směrnicí a zvoleným krokem;
- odpověď spolku: tabulka tras (délka, stoupání a klesání, čas A→B a B→A), navržený text rozcestníku (zaokrouhlení, rezerva) a doporučená trasa.

---

## 18. Jak vysoké stožáry: prověšení vedení přes svah
*Navazuje na:* MA1 (hyperbolické funkce a jejich inverze, délka křivky), ZF (tíha, rovnováha sil); VVP B07 (orákula), B08 (bisekce, `root_scalar`, `quad`) · *Odhad:* M 2 · A 1 · I 2 · N 1 (Σ 6) · ≈ 8–10 h

### Problém
Distributor vede vodič přes rovnoměrný svah: pata stožáru A je v (0; 0), pata B v (300; 30) m, oba stožáry mají výšku $h_p$ a závěsy jsou v (0; $h_p$) a (300; 30 + $h_p$) – rozpětí $D = 300$ m, převýšení $H = 30$ m. Vodič má délkovou hmotnost $\rho = 1{,}2$ kg/m ($g = 9{,}81$ m/s²) a **nezatíženou** délku $L_0 = 302{,}5$ m při 10 °C; teplem se prodlužuje, $L = L_0\,(1 + 1{,}9\cdot10^{-5}\,(T - 10))$. Požadavek: v celém rozsahu −20 až +80 °C je vodič všude aspoň **7 m nad terénem**; vyber nejnižší stožáry z variant 18, 20, 22, 25 m a uveď tahy na stožárech. Model dostáváš hotový (neodvozuješ): visící lano má tvar **řetězovky** $y = a\cosh\frac{x - x_0}{a} + c$ (počátek v závěsu A), parametr $a$ (m) je kořen rovnice $2a\sinh\frac{D}{2a} = \sqrt{L^2 - H^2}$, dále $x_0 = D/2 - a\,\mathrm{artanh}(H/L)$ (`np.arctanh`), $c$ plyne z $y(0) = 0$ a tah v bodě $x$ je $T(x) = \rho g a \cosh\frac{x - x_0}{a}$.

### Co uděláš
1. **Model a data:** délka při teplotě, výška vodiče nad terénem $h(x) = h_p + y(x) - 0{,}1x$; nejnižší místo nad svahem najdi z podmínky $h'(x) = 0$ (MA1) a ověř na jemné mřížce v $x$; tahy $T_A = T(0)$, $T_B = T(D)$; teploty −20 až 80 °C po 5 °C (zdůvodni, proč pro celý rozsah stačí: delší lano visí níž).
2. **Vlastní výpočet:** `bisect(f, lo, hi, tol) -> (koren, pocet_kroku)` a `catenary(D, H, L) -> (a, x0, c)`; zdůvodni počáteční interval (znaménko levá minus pravá strana pro malé $a$ a pro $a \to \infty$; proč musí být $L$ delší než spojnice závěsů); toleranci bisekce nastav tak, aby se nejmenší výška po jejím zpřísnění nezměnila o víc než 1 cm.
3. **Srovnání s knihovnou:** `scipy.optimize.root_scalar(method="brentq")` – shoda $a$ a počet vyhodnocení funkce proti bisekci.
4. **Kontroly v `check.py`:** *přesný případ:* stejné výšky závěsů ($H = 0$): zvol $a = 500$ m, spočti $L = 2a\sinh(150/a)$ a ověř, že bisekce vrátí $a$ v rámci tolerance a průhyb uprostřed je $a(\cosh(150/a) - 1)$; *vlastnost:* křivka prochází oběma závěsy a délka oblouku $\int_0^D \cosh\frac{x - x_0}{a}\,\mathrm dx$ spočtená `quad` je rovna $L$; *reference:* bisekce = `brentq` pro několik délek $L$.
5. **Rozhodni a zdůvodni:** (a) výška stožárů: **předem zapiš** (a commitni), při které teplotě a ve kterém místě rozpětí (uprostřed? v nejnižším bodě vodiče?) bude vodič nejníž nad svahem; pak ověř, vysvětli a vyber nejnižší vyhovující variantu; (b) rezerva: vodič se tahem ještě natáhne, $T/(EA)$ je poměrné prodloužení, $EA = 3\cdot10^7$ N. Udělej jeden přepočet (řetězovka pro $L$ → $\bar T = (T_A + T_B)/2$ → $L' = L\,(1 + \bar T/EA)$ → řetězovka pro $L'$) a rozhodni, zda volbu stožárů změní.

*Rozšíření (nepovinné):* opakuj pružný přepočet, dokud se $L'$ mění (pevný bod), a porovnej s jedním přepočtem.

### Výstupy k prezentaci
- profil svahu se stožáry a vodičem při −20, 10 a 80 °C s vyznačeným místem nejmenší výšky;
- graf nejmenší výšky nad terénem vs. teplota pro čtyři varianty stožárů (bez pružnosti a s přepočtem) s čarou 7 m;
- odpověď distributorovi: doporučená výška stožárů s rezervou v metrech a tahy $T_A$, $T_B$ při −20 a 80 °C.

---

## 19. Vodovod na chatu: která trubka vydrží i horší den?
*Navazuje na:* MA1 (logaritmus, mocninné závislosti), ZF (tlak; hydrostatický tlak $\rho g h$ je dán jako model), UPR (cykly, podmínky); VVP B07 (orákula), B08 (`brentq`) · *Odhad:* M 2 · A 1 · I 2 · N 1 (Σ 6) · ≈ 8–10 h

### Problém
Chata stojí 350 m od obecního vodovodu a 12 m nad ním. V napojení je přetlak 3,0 bar a na chatě chceš i při průtoku $Q = 0{,}5$ l/s (voda 10 °C) aspoň 1,5 bar; tvarovky zanedbáš, takže na tření zbývá $1{,}5\text{ bar} - \rho g\cdot 12\text{ m}$ ($\rho = 1000$ kg/m³, $g = 9{,}81$ m/s²). Kterou PE trubku koupit (vnitřní průměr 20,4 / 26,2 / 32,6 / 40,8 / 51,4 mm, drsnost $\varepsilon = 0{,}007$ mm) – a vydrží i nepříznivý den: zalévání zvýší průtok na 0,65 l/s, voda má 5 °C a trasa vyjde o 10 % delší? Viskozita $\nu = 1{,}52 / 1{,}31\cdot10^{-6}$ m²/s při 5 / 10 °C. Ztráta třením je $\Delta p = f\,\frac{L}{D}\,\frac{\rho v^2}{2}$, $v = \frac{4Q}{\pi D^2}$, $\mathrm{Re} = vD/\nu$; pro $\mathrm{Re} < 2300$ je $f = 64/\mathrm{Re}$, jinak $x = 1/\sqrt f$ splňuje Colebrookovu rovnici $x = -2\log_{10}\!\big(\frac{\varepsilon}{3{,}7D} + \frac{2{,}51\,x}{\mathrm{Re}}\big)$ (ostrý skok v 2300 je zjednodušení).

### Co uděláš
1. **Model a data:** `pressure_drop(Q, D, L, eps, nu)` v Pa a tlak na chatě pro celý katalog; nejmenší spojitý průměr $D^*$ s povolenou ztrátou najdi `scipy.optimize.brentq`; zanesení starší trubky modeluj jen větší drsností $\varepsilon = 0{,}15$ mm (idealizace – průřez se nemění).
2. **Vlastní výpočet:** `friction_factor(Re, rel_rough, tol, maxiter)` – Colebrookovu rovnici řeš opakovaným dosazováním od $x = 7$, dokud se $x$ relativně mění víc než o `tol`; po `maxiter` krocích `RuntimeError`, neplatné vstupy `ValueError`; `tol` zvol a ukaž, že její vliv na tlak na chatě je zanedbatelný.
3. **Srovnání s knihovnou:** `scipy.optimize.brentq` – kořen Colebrookovy rovnice v $x$ proti tvé iteraci pro Re od $4\cdot10^3$ do $10^7$ a $\varepsilon/D$ od 0 do 0,01.
4. **Kontroly v `check.py`:** *přesný případ:* laminární režim (např. $Q = 0{,}01$ l/s) splní $\Delta p = 128\rho\nu LQ/(\pi D^4)$; *vlastnost:* $f$ se nezmění, když $Q$ i $\nu$ vynásobíš stejným číslem (záleží jen na Re), a $\Delta p(2L) = 2\Delta p(L)$; *reference:* iterace proti `brentq` na mřížce Re × $\varepsilon/D$.
5. **Rozhodni a zdůvodni:** (a) co hlídat: **předem zapiš** (a commitni), kterým faktorem nepříznivého dne (+30 % průtoku, 5 °C, +10 % délky, zanesení) ztráta při 40,8 mm vzroste nejvíc a o kolik procent (vodítko: $\Delta p$ roste zhruba jako $Q^2 L$) a zda 40,8 mm vydrží všechny najednou; pak měň vždy jeden vstup, potom všechny, vysvětli rozdíl a rozhodni, co chataři poradit (který faktor může sám ovlivnit); (b) 40,8, nebo 51,4 mm – rozhodni s vyčíslenou rezervou v barech pro nominální den, nepříznivý den a zanesenou trubku.

*Rozšíření (nepovinné):* elasticity $e_i = \partial\ln\Delta p/\partial\ln x_i$ centrální diferencí s kontrolou $e_Q + e_\nu = 2$.

### Výstupy k prezentaci
- graf $\Delta p(D)$ s povolenou ztrátou, katalogovými průměry a $D^*$ pro nominální a nepříznivý den;
- tabulka citlivosti (jednotlivé faktory a jejich kombinace: ztráta, tlak na chatě) pro 40,8 a 51,4 mm s předpovědí;
- odpověď chataři: doporučená trubka s rezervou v barech a zdůvodněním.

---

## 20. Přečte čtečka menší čárový kód? Rozmazání, šum a vyhlazování
*Navazuje na:* UPR (pole, cykly, řetězce), ZMA (zbytek po dělení); VVP B05–B06 (NumPy, Matplotlib), B07 (orákula, `default_rng`) · *Odhad:* M 1 · A 2 · I 2 · N 1 (Σ 6) · ≈ 9–10 h

### Problém
E-shop tiskne na štítky kód **EAN-8** a chce ho zmenšit. Kód má 67 modulů (tmavý = 1): okraj 101, čtyři číslice po 7 modulech, střed 01010, čtyři číslice, okraj 101; z obou stran je světlá zóna aspoň 7 modulů; osmá číslice je kontrolní ($3d_1 + d_2 + 3d_3 + d_4 + 3d_5 + d_6 + 3d_7 + d_8$ je dělitelné 10). Ruční čtečka snímá odrazivost (0 černá, 1 bílá) po 0,05 mm; rozmazání znamená, že každý vzorek je vážený průměr okolí s vahami podle Gaussovy křivky šířky $\sigma_b = 0{,}12$ mm, a k tomu přičte náhodný šum velikosti $\sigma_n = 0{,}1$. Jakou šířku modulu tisknout: 0,264 mm (nejmenší podle normy GS1), nebo 0,33 mm (jmenovitá)? Požadavek: aspoň 99 % kódů přečteno správně napoprvé; chybné čtení (jiný kód, než byl vytištěn) nesmí v experimentu nastat a kontrolní číslice ho má dělat vzácným.

### Co uděláš
1. **Model a data:** **dostaneš** `ean8_bits(d7)` (kód → 67 bitů), `decode_bits(bits) -> str | None` (bity → číslice s kontrolou okrajů, středu a kontrolní číslice) a simulátor čtení `scan(bits, module_mm, sigma_b, sigma_n, rng)`; náhodné kódy z `default_rng`.
2. **Vlastní výpočet:** `moving_average(signal, w)` (liché okno, výstup stejně dlouhý, na krajích ponech původní hodnoty) a `read_bits(signal, w) -> bits | None`: vyhlaď, práh = (min + max)/2, první a poslední tmavý vzorek ohraničí 67 modulů (rozmazání je posune o zlomek modulu – posuď, jak moc to vadí), odečti hodnotu ve středu každého modulu. Pro každé nastavení 1000 náhodných kódů a tři semínka; počítej zvlášť **správná čtení, odmítnutí a chybná čtení**.
3. **Srovnání s knihovnou:** vlastní průměr proti `np.convolve(signal, np.ones(w)/w, mode="same")` – uvnitř signálu shoda na zaokrouhlení.
4. **Kontroly v `check.py`:** *přesný případ:* ostrý signál bez šumu a bez rozmazání se přečte vždy (každá číslice na každé pozici); *vlastnost:* klouzavý průměr nezmění konstantní signál a ostrý signál s jedním převráceným modulem čtení odmítne (`None`); *reference:* shoda s `np.convolve`.
5. **Rozhodni a zdůvodni:** (a) okno $w \in \{1, 3, 5, 7\}$: **předem zapiš** (a commitni), které okno bude nejlepší vzhledem k šířce modulu ve vzorcích (0,33 mm = 6,6 vzorku) a proč příliš široké okno zničí úzké pruhy; pak změř správná čtení vs. $w$ a zvol okno na prvních třech semínkách; (b) šířka modulu pro e-shop s rezervou: zvolené okno ověř na nových semínkách, které jsi předtím nepoužil, a rozhodni, zda je rozdíl mezi 0,264 a 0,33 mm stabilní.

*Rozšíření (nepovinné):* klouzavý medián místo průměru a srovnání úspěšnosti.

### Výstupy k prezentaci
- ostrý / rozmazaný a zašuměný / vyhlazený signál s prahem a odečtenými moduly;
- tabulka nebo graf: správná čtení, odmítnutí a chybná čtení vs. $w$ pro 0,264 a 0,33 mm (tři semínka);
- odpověď e-shopu: doporučená šířka modulu a okno s podílem správných čtení na nových semínkách a zdůvodněním.
