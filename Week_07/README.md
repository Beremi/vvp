# 07 · Úlohy: grafy a zadání grafu agentovi

**Úlohy 1–5, ≈ 45 min.** Výklad najdeš v `kurz/Week_07/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_07 || cp -r kurz/Week_07 cviceni/
cd cviceni/Week_07
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [oscillation.py](oscillation.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🚫 Sinus na míru

[u01.py](u01.py) · `python u01.py`

Základní úloha bloku: doplňování kódu vypni, chat zavři. Vykresli $y = \sin t$ na intervalu $t \in [-2\pi, 2\pi]$ do obrázku `fig_sin` s osami `ax_sin`:

- červená čára tloušťky 3, obrázek 10 × 5 palců,
- osa x „čas t [s]“, osa y „výchylka y [m]“, titulek „Harmonický kmit“,
- značky na ose x v násobcích $\pi/2$ s popisky v mathtextu ($-2\pi, -\tfrac{3\pi}{2}, \dots, 2\pi$) přes `ax.set_xticks(ticks, labels=...)`,
- ulož do `tmp/graf.pdf` bez bílých okrajů.

Kontrola ověří popisky, barvu, tloušťku, velikost, značky a soubor.

## 2. 🤝 Lissajousovy obrazce

[u02.py](u02.py) · `python u02.py`

Pro $t \in [0, 2\pi]$ vykresli mřížku 3 × 3 podgrafů (`fig_liss`, `axes_liss`): v podgrafu na řádku $i$ a ve sloupci $j$ ($i, j = 1, 2, 3$) křivku $x = \sin(i t)$, $y = \sin(j t)$. Osy sdílej, nastav stejné měřítko obou os, společné popisky (`fig.supxlabel`, `fig.supylabel`) a titulek obrázku.

Necháš-li kód napsat asistenta (jedno kolo), zadej ho podle šablony (→ 07 §3.1): do *Omezení* patří jména `fig_liss`, `axes_liss`, OO API a `layout="constrained"`, do *Ověření* kontrola na konci skriptu. Kontrola ověří 9 os se stejným měřítkem a to, že na diagonále je $x = y$. Do `zapis.md` odpověz: proč jsou na diagonále úsečky a jaká křivka je v podgrafu (1, 2)?

*Tvoje odpověď:*

Použití AI: …

## 3. 🤝 Histogram s hustotou

[u03.py](u03.py) · `python u03.py`

Vygeneruj $10^4$ hodnot z normálního rozdělení $N(\mu = 2;\ \sigma = 0{,}5)$ (`rng.normal`) a vykresli je histogramem s `bins=50` a `density=True` (`fig_hist`, `ax_hist`). Přes něj nakresli **jednu** čáru s analytickou hustotou $\frac{1}{\sigma\sqrt{2\pi}} e^{-(x-\mu)^2/(2\sigma^2)}$.

S asistentem stačí jedno kolo inline chatu; jména proměnných, `bins=50` a `density=True` napiš do *Omezení*. Kontrola ověří jednu čáru, 50 sloupců a plochu histogramu 1. Do `zapis.md` odpověz: co se stane pro `bins=5` a pro `bins=500`?

Vzorec hustoty je zadaný; nemusíš ho odvozovat. Parametry `mu` a `sigma` určují střed a šířku zvonovité křivky. Cílem je zobrazení dat a kontrola plochy histogramu.

*Tvoje odpověď:*

Použití AI: …

## 4. 🤖 Graf jako měřitelný výstup

**Úprava** [oscillation.py](oscillation.py) · **ověření** `python check.py`

Po doplnění spusť například `python oscillation.py`.

Nakresli tlumený kmit $x(t) = e^{-0{,}3t}\cos(4t)$ [m] pro $t \in [0, 10]$ s, jeho obálku $\pm e^{-0{,}3t}$ (čárkovaně) a **vyznač průchody nulou** (značky). Postup ve dvou krocích s případnou opravou

1. Do `zapis.md` napiš zadání podle šablony (Data · Typ · Osy · Série · Uložení · Omezení · Ověření). V *Ověření* uveď, s čím porovnáš časy průchodů nulou.
2. Vyžádej plán a po kontrole nech agenta upravit jen tělo funkce `plot_oscillation`. Nejvýš **dvě kola úprav**, druhé jen s konkrétní výtkou („průchody nulou počítej analyticky, ne nejbližším vzorkem“), ne „oprav to“.
3. Prohlédni kód a spusť ho. Obrázek ulož do `fig_osc`, časy průchodů nulou do pole `t_zero` (seřazené, přesnost aspoň $10^{-3}$ s – nejbližší vzorek mřížky nestačí).
4. Do `zapis.md` napiš **review** podle `docs/checklist_grafu.md`: co bylo dobře, co špatně, co jsi opravil/a.

Kontrola ověří popisky s jednotkami, legendu, počet čar a časy průchodů nulou proti $\cos 4t = 0$.

**Rozsah a vlastní zkouška.** Agent může vytvořit celou funkci pro graf. Zkontroluj výpočet i samotný obrázek. Změň pouze hustotu časové mřížky v kopii výpočtu. Jak se liší vjem z čáry a přesnost značek?

<details><summary>Varianta bez agenta · návrh k recenzi</summary>

Návrh označí jako nulu první vzorek po změně znaménka na mřížce po 0,1 s. Porovnej nejistotu takového času s požadavkem. Graf sestav podle ukázek v §3 hlavního notebooku.

</details>

**Moje zadání grafu:**

- Data: …
- Typ: …
- Osy: …
- Série: …
- Uložení: …
- Omezení: …
- Ověření: …

**Moje review vygenerovaného kódu** (co bylo dobře / špatně / co jsem opravil/a a proč):

…

**Po změně.** Která chyba by prošla kontrolou popisků a počtu čar? Uveď skutečnou odchylku jednoho času v sekundách.

Moje pozorování … · rozhodnutí a důvod …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a a jak jsem to ověřil/a …

## 5. 🚫 Tři pasti

[u05.py](u05.py) · `python u05.py`

Při prvním spuštění se před `NotImplementedError` uloží původní obrázek. V editoru otevři `tmp/u05_zadani.png` a posuď ho ještě před opravou.

Tento kód napsal asistent na zadání „vykresli pole $f(x, y) = y\,e^{-x^2}$ na $[-2, 2] \times [0, 3]$ přes `imshow` vedle `pcolormesh`, k tomu křivku $x^2$ s legendou a barevnou mapu viridis vezmi z `matplotlib.cm`“. Běží (výjimku z posledního řádku kód jen vypíše) a jinak vypadá správně. Bez AI najdi tři chyby (a), (b), (c), oprav je a do `zapis.md` ke každé napiš jednu větu proč.

Opravený obrázek ulož do `fig_fixed` (osy `ax2_fixed` pro `imshow`, `ax3_fixed` pro křivku) a barevnou mapu do `cmap`. Kontrola ověří `origin`, popisek v mathtextu a typ barevné mapy.

*Proč (a), (b), (c):*

## Navíc (doma)

### 6. 🤝 Porovnej dva prompty

Pošli zadání z úlohy 4 v **novém chatu znovu, ale bez řádku *Omezení***. Bez chatu posuď verzi s nejbližším vzorkem a tu s analytickými časy. Do tabulky zapiš rozdíly. Co lze z jediného srovnání tvrdit o vlivu zadání? Co zůstává nejisté?

| kritérium | se zadáním z úlohy 4 | bez *Omezení* |
|---|---|---|
| popisky os s jednotkami | | |
| poctivé osy (rozsah, měřítko) | | |
| barvy / barevná mapa | | |
| zastaralé API (`plt.*` stav, `tight_layout`, `get_cmap`) | | |
| průchody nulou správně | | |
| délka a čitelnost kódu | | |

*Závěr:*

Použití AI: …

### 7. 🤝 Zavádějící graf

[u07.py](u07.py) · `python u07.py`

Při prvním spuštění se před `NotImplementedError` uloží původní obrázek. V editoru otevři `tmp/u07_zadani.png` a posuď ho ještě před opravou.

Graf v `tmp/u07_zadani.png` ukazuje úspěšnost dvou metod a tvrdí, že B je „mnohem lepší“. Nakresli poctivou verzi (`fig_honest`, `ax_honest`): osa y od nuly, popisek s jednotkou, hodnoty nad sloupci (`ax.bar_label`). Jednou větou napiš, kdy je useknutá osa v pořádku.

*Kdy je useknutá osa v pořádku:*

Použití AI: …

### 8. 🤝 Chybové úsečky a pás nejistoty

[u08.py](u08.py) · `python u08.py`

„Naměř“ 15 bodů $y = 2x + 1 + \varepsilon$, $x \in [0, 5]$, $\varepsilon \sim N(0;\ 0{,}5^2)$ (generátor `np.random.default_rng(42)`). Vykresli je jako `errorbar` (úsečky ±0,5), proložení přímkou (`np.polynomial.Polynomial.fit`, stupeň 1) a pás `fill_between` ± směrodatná odchylka reziduí kolem přímky (`fig_err`, `ax_err`). Kontrola ověří errorbar, pás a sklon přímky.

Použití AI: …

### 9. 🤝 Dvojí osa y

[u09.py](u09.py) · `python u09.py`

Do jednoho obrázku (`fig_twin`) vykresli $\sin x$ (levá osa) a $100^{\sin x}$ (pravá osa přes `ax.twinx()`, **logaritmické** měřítko) pro $x \in [0, 4\pi]$. Popisek každé osy y obarvi stejně jako její křivku (`set_ylabel(..., color=...)`, `tick_params(axis="y", colors=...)`). Návod je v `07x_doplnek_grafy.ipynb`.

Použití AI: …

### 10. 🤝 Spirograf

[u10.py](u10.py) · `python u10.py`

Hypotrochoida s poloměrem pevné kružnice $R$, pohyblivé kružnice $r$ a vzdáleností pera $d$:

$$x(\theta) = (R - r)\cos\theta + d\cos\!\Big(\frac{R - r}{r}\,\theta\Big), \qquad y(\theta) = (R - r)\sin\theta - d\sin\!\Big(\frac{R - r}{r}\,\theta\Big).$$

Napiš `closure_angle(R, r)` (nejmenší kladné $\theta$, po kterém se křivka uzavře) a `spirograph(R, r, d, n=4000)` (pole `x, y` pro $\theta \in [0, \theta_\text{max}]$). Vykresli $(10, 3, 1)$ a $(7, 2, 5)$ vedle sebe (`fig_spiro`) se stejným měřítkem os. Do `zapis.md` odvoď $\theta_\text{max}$: oba úhly $\theta$ i $\frac{R-r}{r}\theta$ musí být zároveň násobky $2\pi$.

Použití AI: …

## Výzva

### 11. 🤝 Animace spirografu

[u11.py](u11.py) · `python u11.py`

Použij `from u10 import closure_angle, spirograph` z předchozí úlohy. Animuj kreslení spirografu $(7, 2, 5)$: `FuncAnimation` se 100 snímky, v každém se prodlouží nakreslená část křivky a posune se pohyblivá kružnice. Použij uložení `anim.to_jshtml()` do `tmp/spiro.html` a otevři soubor v prohlížeči (návod v `07x_doplnek_grafy.ipynb`). Celý skript má běžet pod 15 s (malý obrázek, `blit=True`).

Použití AI: …

## Co dál

- **DU3** odevzdáváš v neděli 8. týdne; jeho grafy používají `imshow(origin="lower", extent=...)` z dnešního bloku.
- Blok 8 zadá **DU4** (kyvadlo): fit naměřených kmitů a tvůj konvergenční graf z hlavního notebooku (→ 07 §1).
