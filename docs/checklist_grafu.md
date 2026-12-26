# Checklist grafu

Použij ho při tvorbě grafu, při review grafu od asistenta (→ 07 §3) i před odevzdáním DU a projektu.
Strukturu grafu umí zčásti zkontrolovat i `vvp.figcheck.check_figure` (→ 07 §1). Správnost dat
ale za tebe nezkontroluje.

## Kód

- [ ] Objektové API: `fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")`, dál jen `ax.…`
  (žádné `plt.plot`, `plt.xlabel`, které pracují s globálním stavem).
- [ ] Žádné globální změny stylu (`plt.rcParams.update`, `plt.style.use` mimo `with plt.rc_context(...)`).
- [ ] Aktuální API: `matplotlib.colormaps["viridis"]` (ne `cm.get_cmap`), `layout="constrained"`
  (ne `tight_layout`), `projection="3d"` (ne `Axes3D`).
- [ ] Skript ukládá obrázek do `tmp/` přes `fig.savefig(...)`. Soubor otevři a zkontroluj i bez běžícího Pythonu.
- [ ] Ukládání do `tmp/` (`fig.savefig(TMP / "graf.pdf")`), PNG s `dpi=200`, vektorově PDF/SVG.
- [ ] V cyklu, který vytváří mnoho grafů, `plt.close(fig)`.

## Osy a popisky

- [ ] Obě osy mají popisek **s jednotkou**, pokud jde o fyzikální veličinu: `"čas t [s]"`, `"chyba [-]"`.
- [ ] Nadpis jen když něco přidává (v článku je popisek pod obrázkem).
- [ ] Legenda, je-li v grafu víc než jedna série; popisky sérií jsou srozumitelné (ne `data1`).
- [ ] Měřítko odpovídá datům: log osa jen pro kladná data a je to na první pohled vidět.
  Konvergenční graf: log-log, chyba vs. h (nebo n), referenční přímky `C·h^p` s popiskem řádu.
- [ ] Meze os jsou poctivé: sloupcový graf začíná od nuly; osa není useknutá tak, aby zveličila rozdíl.
- [ ] Geometrie (kružnice, mřížka, vektorové pole) má `ax.set_aspect("equal")`.
- [ ] Čitelné písmo a čáry i po zmenšení do dokumentu.

## Data a typ grafu

- [ ] Typ grafu sedí k otázce: průběh → čára; měření → body (s chybovými úsečkami `errorbar`,
  pokud znáš nejistotu); rozdělení → histogram (`density=True` při srovnání s hustotou);
  pole na mřížce → `pcolormesh`/`imshow`/`contourf` s barevnou škálou.
- [ ] Značky (`marker`) jen pro diskrétní data; spojitá funkce je čára s dost body.
- [ ] Měřená data a model jsou vizuálně odlišené (body vs. čára).
- [ ] Při velkém počtu bodů nevzniká „černá skvrna“ (`s=`, `alpha=`, případně histogram 2D).

## Barvy

- [ ] Sekvenční data: `viridis` nebo `cividis`. Data se znaménkem kolem nuly: divergentní
  `RdBu_r` s `TwoSlopeNorm(vcenter=0)`. Kategorie: `tab10`. **Nikdy `jet`.**
- [ ] Barevná škála má `fig.colorbar(..., label="… [jednotka]")`.
- [ ] `imshow` má `origin="lower"` a `extent=(x0, x1, y0, y1)`, jinak je obraz převrácený a osy
  ukazují indexy místo souřadnic.
- [ ] Série nejsou odlišené jen barvou (barvoslepost, černobílý tisk): přidej styl čáry nebo značku.

## Poctivost

- [ ] Graf ukazuje to, co tvrdí text, a z dat z posledního běhu (spusť skript znovu).
- [ ] Nic podstatného není schované mimo osy, za legendou ani v příliš hrubé mřížce.
- [ ] Kdyby si graf přečetl někdo bez tvého komentáře, pochopí, co je na osách a co porovnáváš?
