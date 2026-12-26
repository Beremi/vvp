# Projekt · <název>

**🤖 Agent smí napsat celý kód. Obhajoba probíhá bez AI.** Pracuj v terminálu kontejneru. Vlastní jméno a neveřejná data agentovi nepředávej.

Téma … · otázka zadavatele jednou větou … · stav (M1 / M2 / odevzdání) …

## Jak výpočet zopakovat

Ze složky `projekt/` v kontejneru kurzu. Doplň skutečné parametry, případné vstupní soubory a cestu ke každému grafu.

```bash
python main.py --help
python check.py
python main.py --output-dir tmp
```

## 1. Problém a model

Jaká je otázka zadavatele? Jaké máš vstupy, jednotky, předpoklady a zdroje dat? Kde model přestává platit?

### M1 · Podle čeho přijmu výsledek?

| Co rozhodnu předem | Moje volba a důvod |
|---|---|
| Platný vstup, rozsah, jednotky a tvar | … |
| Výstup, jednotka a požadovaná přesnost | … |
| Malý případ a očekávání odvozené bez programu | … |
| Věrohodná chyba a příklad, na kterém se pozná | … |
| Povolený rozsah úpravy a co musí zůstat stejné | … |

**Předpověď k prvnímu rozhodnutí** · Když změním …, očekávám …, protože …

Tuto předpověď ulož commitem před výpočtem. Jeho identifikátor doplň později v oddílu 5.

## 2. Vlastní výpočet

Stručně vysvětli algoritmus z tématu. Převzaté části označ a uveď zdroj.

Kde se v kódu uplatní nejdůležitější předpoklad modelu? Kterou část bych při změně zadání upravil/a jako první? …

## 3. Srovnání s knihovnou

Uveď referenční funkci, stejné vstupy a zdůvodněné nastavení přesnosti.

## 4. Kontroly v `check.py`

Vysvětli původ očekávaných výsledků a tolerancí. Použij kontroly ze zvoleného tématu.

### M2 · Výsledek zkoušky

| Případ | Očekávání a jeho zdroj | Naměřeno a odchylka | Tolerance a důvod | Co z toho plyne |
|---|---|---|---|---|
| Případ známý předem | … | … | … | … |
| Jiný vstup, který rozliší dvě varianty | … | … | … | … |

Co by prošlo i chybnému výpočtu? Kterou část závěru knihovní srovnání neověří? …

## 5. Dvě rozhodnutí a předání výpočtu

1. Předpověď z oddílu 1, commit … · porovnávané možnosti … · naměřeno … · shoda nebo rozpor a důvod volby …
2. Alternativní návrh … · přijal/a, upravil/a nebo odmítl/a jsem ho, protože … · konkrétní výsledek zkoušky …

**Pro dalšího čtenáře** · Vstup … prochází funkcí …, výsledek ověřím pomocí … . Závěr platí za podmínek … . Při změně … bych postup zopakoval/a od … .

## 6. Grafy a odpověď zadavateli

Ukaž výstupy z tématu: situaci nebo řešení, ověření a odpověď s číslem, jednotkou a doporučením. Popiš omezení závěru.

**Odpověď zadavateli** · …

**Co z výpočtu nelze vyvodit** · …

## Použití AI

| Datum | Nástroj / model | K čemu | Klíčový prompt (zkráceně) | Výsledek | Jak ověřeno |
|---|---|---|---|---|---|
| … | … | … | … | … | … |

Při práci bez AI napiš „Nepoužil/a jsem AI.“

### Co jsem se naučil/a

…

### Před odevzdáním

- [ ] Dokážu bez chatu projít vstup výpočtem, změnit ho a vysvětlit důsledek.
- [ ] Příkazy z úvodu jsem spustil/a znovu a prošly i kontroly. Zkontroloval/a jsem číselné výsledky, jednotky a grafy.
- [ ] Výstupy jsou v `tmp/`, změny přečtené a poslední verze viditelná na GitHubu.
