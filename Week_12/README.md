# 12 · Úlohy: gmsh a FEniCSx

**Úlohy 1–5, přibližně 50 min.** Výklad najdeš v `kurz/Week_12/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_12 || cp -r kurz/Week_12 cviceni/
cd cviceni/Week_12
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [temperature.py](temperature.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🚫 Předpověď před výpočtem

[u01.py](u01.py) · `python u01.py`

Bez spuštění kódu doplň slovník `predictions`:
- `l2_ratio`: když $E(h)=C h^2$, jaký je poměr $E(h)/E(h/2)$?
- `water_dofs_change`: změní se počet neznámých, když na stejné síti změníš jen teplotu vody (`True` nebo `False`)?
- `water_shift`: o kolik °C se posune teplotní pole, když zvýšíš teplotu vody z 20 na 25 °C při stejném příkonu?

Pak spusť kontrolu a vysvětli každou odpověď vlastní větou.

<details><summary>Vysvětlení po kontrole</summary>

Poloviční krok při kvadratické závislosti chyby dává čtvrtinovou chybu, tedy poměr 4. Počet neznámých určuje síť a prostor funkcí, nikoli teplota vody. Zvýšení teploty vody o 5 °C zde posune celé pole o 5 °C, jak jsi ověřil/a ve výkladu.

</details>

## 2. 🧑‍🏫 Nejdřív ověř geometrii

[u02.py](u02.py) · `python u02.py`

Doplň `geometry_measures(data)`: vrať slovník s plochou desky (`area`, m²), délkou čipu (`chip`, m) a obvody obou kanálů (`left`, `right`, m). Použij integrály konstanty 1 přes `dx` a označené hranice `ds`, stejně jako ve výkladu (→ 12 §2). Nevkládej do funkce analytické hodnoty.

Kontrola porovná výsledek s rozměry zadání. Malý rozdíl u kruhů připouští, protože jejich hranice je v síti složená z úseček. Vysvětli, proč obvod kanálu není přesně obvodem kružnice. AI smíš požádat o vysvětlení připraveného zápisu integrálů, kód doplň sám/sama.

Použití AI: …

## 3. 🤖 Teplota, nebo oteplení

**Úprava** [temperature.py](temperature.py) · **ověření** `python check.py`

Po doplnění spusť například `python temperature.py`.

Na připravené síti `plate` vypočti `full` pro původní příkon a `half` pro poloviční `q_chip`. Použij `deska.solve_plate`; do `half_rise` ulož oteplení při polovičním příkonu, tedy teplotní pole minus teplota vody. Nakresli toto pole pomocí `deska.plot_temperature(ax, half)`.

**Specifikace pro asistenta:** Kontext: připravená síť a funkce z `deska.py`. Úkol: dvě volání řešiče, výpočet oteplení a obrázek. Omezení: neupravuj modul ani kontrolu. Ověření: nejdřív sám/sama předpověz, jak se při polovičním příkonu změní oteplení; kontrola porovná celé pole s touto závislostí.

**Rozsah a vlastní zkouška.** Omez změnu na funkci `solve_temperatures(plate)` s voláním řešiče a obrázkem. Nejdřív nakresli, co čekáš přímo na chladicím kanálu a co na čipu. Rozhodni, od jaké teploty počítáš změnu. Modul `deska.py` a výchozí parametry zůstávají nedotčené.

<details><summary>Varianta bez agenta · návrh k recenzi</summary>

Návrh půlí přímo všechny teploty v °C. Porovnej důsledek s předepsanou teplotou vody. Výpočet proveď podle ukázky volání řešiče ve výkladu.

</details>

**Před změnou** · vstup a očekávání včetně důvodu … · povolený zásah … · co bude důvodem k odmítnutí …

**Po změně.** Jaký závěr platí pro tento lineární model? Uveď předpoklad, při jehož změně bys ho musel/a ověřit znovu.

Moje pozorování … · rozhodnutí a důvod …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a a jak jsem to ověřil/a …

## 4. 🤝 Porovnej výsledek se známou funkcí

[u04.py](u04.py) · `python u04.py`

`deska.solve_square(n)` řeší sinusovou úlohu z hlavního notebooku (→ 12 §5) a vrací vypočtenou a přesnou funkci. `deska.l2_error(uh, exact)` vrátí chybu za celou plochu.

Doplň `square_study(ns)`, která vrátí pole kroků `h = 1/n`, pole chyb a pozorovaný řád z posledních dvou chyb: `log2(předposlední / poslední)`. Použij `ns = [8, 16, 32]`, tedy postupně půlený krok, a vypiš tabulku.

**Specifikace pro asistenta:** Kontext: dvě připravené funkce. Úkol: zavolej je pro každou síť a vyhodnoť chyby. Omezení: neměň řešič ani přesnou funkci. Ověření: ručně zderivuj známé sinusové řešení a ověř zdroj; porovnej poměry chyb při půlení kroku.

Použití AI: …

## 5. 🤝 Jakou síť zvolíš pro teplotu?

[u05.py](u05.py) · `python u05.py`

Porovnej cílové velikosti `h = 2e-3, 1e-3, 5e-4` v metrech. Pro každou zavolej `deska.plate_mesh(h)` a `deska.solve_plate(data)`. Do `results` ulož řádky `(počet neznámých, maximum teploty)` a nakresli maximum proti počtu neznámých.

Do odpovědi zadavateli napiš, kterou síť bys použil/a pro odhad maxima a co porovnání ještě neověřuje. Rozliš vliv sítě a předpoklady modelu.

**Specifikace pro asistenta:** Kontext: funkce `deska.py`. Úkol: tabulka a jeden graf pro tři sítě. Omezení: nepřepisuj modul ani kontrolu. Ověření: zkontroluj teplotu vody na kanálech a porovnej tabulku s hlavním notebookem; malá změna maxima sama není přesnou mezí chyby.

**Odpověď zadavateli:** …

Použití AI: …

## Navíc (doma)

### 6. 🤝 Síť pro tepelný tok

[u06.py](u06.py) · `python u06.py`

Funkce `deska.heat_flux(uh, data, tag)` vrací teplo odvedené hranicí dané značky na metr hloubky. Pro kanály se značkami 2 a 3 sečti oba příspěvky a vyděl je příkonem `source_power`. V ideálním modelu má odejít všechen příkon; při výpočtu z přibližného teplotního pole může vyjít jiný podíl.

Porovnej sítě `(h, h_hole)`: `(2e-3, None)`, `(1e-3, None)`, `(1e-3, 1.25e-4)`. Poslední síť má menší trojúhelníky hlavně u kanálů; tuto možnost už připravuje modul, nemusíš ji programovat. Do `flux_results` ulož řádky `(počet neznámých, maximum teploty, odvedený podíl příkonu)`.

**Specifikace pro asistenta:** Kontext: připravené funkce pro síť, teplotu a tok. Úkol: tabulka pro tři sítě. Omezení: neupravuj modul. Ověření: ručně zkontroluj příkon jako hustotu toku krát délku čipu a porovnej odvedený podíl při zjemnění. Úlohu zvládneš i stejnou smyčkou jako v úloze 5.

**Co ukázalo porovnání teploty a toku:** …

Použití AI: …

## Výzva

### 7. 🚫 Co odpovíš zadavateli?

Zadavatel vidí barevný obrázek a říká: „Dva výpočty daly skoro stejné maximum, takže skutečná deska bude mít určitě tuto teplotu.“ Napiš krátkou odpověď:
- co porovnání sítí podporuje;
- které předpoklady modelu bys ještě potřeboval/a ověřit v reálném zařízení;
- proč bys přesnost odvodu tepla kanály ověřoval/a zvlášť.

Opři se o výsledky výpočtů. Barevný obrázek ani úspěšné spuštění nejsou samy o sobě kontrolou správnosti.

## Co dál

Pokračuj v `projekt/zapis.md` a připrav si vysvětlení zvolené metody, nezávislého ověření a omezení výsledku pro obhajobu projektu ve 13. týdnu nebo ve zkouškovém.
Nepovinně porovnej zápis stejné úlohy v `12x_doplnek_firedrake.ipynb`.
