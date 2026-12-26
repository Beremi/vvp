# Projekt: rubrika (50 bodů)

Hodnotí se [projekt](zadani.md), poslední commit pushnutý před termínem a ústní obhajoba.
Hodnocení provádí vyučující bez AI. Rozsah odpovídá přibližně 10 hodinám práce.

| Kritérium | Body | Co se hodnotí |
|---|---|---|
| **Zadání a model** | **10** | srozumitelná otázka zadavatele (3), vstupy a jednotky (3), předpoklady a meze modelu (4) |
| **Ověření výsledků** | **15** | nezávislé očekávání, zdůvodněná tolerance a rozlišující případ (6), správné srovnání s knihovnou (4), vyhodnocení přesnosti a dvou rozhodnutí, u jednoho předpověď před výpočtem (5) |
| **Odpověď zadavateli a vizualizace** | **10** | odpověď s číslem, jednotkou a doporučením (5), čitelné grafy a tabulky s popisky a závěrem (5) |
| **Přehlednost a reprodukovatelnost výpočtu** | **5** | `python check.py` a `python main.py` v prostředí kurzu a relativní cesty (2), přehledné funkce a vysvětlení (2), úplný záznam Použití AI (1) |
| **Ústní obhajoba (bez AI)** | **10** | vysvětlení vybraného kódu a numerických voleb (4), malá úprava (3), předpověď a interpretace účinku (2), zdůvodnění přijetí či odmítnutí návrhu, i vlastního (1) |

U každé položky získáš plné body za správný, doložený a srozumitelný výsledek.
Částečně splněná položka dostane poměrnou část bodů; chybějící nebo věcně chybná položka nulu.
Podíl ručně napsaných řádků, cena nástroje ani počet dotazů se nebodují. Celý kód může dodat agent. Záznam bez použití AI je rovnocenný.

**Příklad pro 6 bodů za nezávislé kontroly** · 2 b za známý výsledek nebo vlastnost a vysvětlení nezávislosti, 2 b za smysluplnou toleranci a naměřenou odchylku, 2 b za případ odlišující věrohodnou chybnou variantu a interpretaci. Samotná shoda dvou funkcí přepsaných ze stejného vzorce jejich předpoklad neprověří.

**Obhajoba** probíhá [osm minut bez AI](zadani.md#6-ústní-obhajoba-8-minut-bez-ai). U úpravy se hodnotí volba místa zásahu, provedení a opakované spuštění. U předpovědi se hodnotí zdůvodnění i vysvětlení případného rozporu. Dokumentace je povolená.

Konkrétní algoritmus, kontroly a výstupy určuje [zvolené téma](temata_navrh_1rocnik.md).

- Samotné „kontrola prošla“ nestačí. Vysvětli původ očekávané hodnoty a proč je nezávislá na tvém kódu.
- Nepřebírej očekávané výsledky z výstupu svého programu. Dodané kontroly a tolerance neměň.
- Chybějící Použití AI znamená ztrátu příslušného bodu; nepřiznané použití se řeší podle [pravidel AI](../docs/pravidla_AI.md).
- Když při obhajobě vlastní výpočet nevysvětlíš nebo neupravíš, mohou se snížit i body za související část.
- Rozšíření a měření výkonu jsou dobrovolná; nenahrazují chybějící ověření ani odpověď zadavateli.

Celé hodnocení kurzu: DU nejvýš 50 bodů + projekt 50 bodů. K absolvování potřebuješ
aspoň 51 bodů celkem a obhájený projekt.
