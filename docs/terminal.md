# První běh v terminálu

V Jupyteru sleduješ výklad. Při cvičení měníš uložený textový soubor `.py` a spouštíš ho z terminálu ve VS Code. Příklady používají Bash v kontejneru kurzu. Na Windows otevři terminál **uvnitř** kontejneru. Všechny příkazy níže spouštěj po jednom.

## 1. Kde právě jsem?

V nabídce *Terminal → New Terminal* otevři terminál. Vlevo v Exploreru uvidíš soubory projektu. Otevření souboru v editoru samo pracovní složku terminálu nezmění.

```bash
pwd
ls
git status -sb
```

`pwd` ukáže pracovní složku, `ls` vypíše její obsah. V kořeni soukromého `vvp-DU` hledej `AGENTS.md`, `kurz/` a `cviceni/`. Poslední příkaz ukáže větev a stav souborů. Pokud jsi o složku níž, `cd ..` tě vrátí o úroveň výš.

```bash
test -e cviceni/Week_01 || cp -r kurz/Week_01 cviceni/
cd cviceni/Week_01
python u01.py
```

První řádek vytvoří kopii jen tehdy, když chybí. Druhý přejde do kopie. Třetí spustí kontrolu prostředí, která vypíše verzi Pythonu a `OK`. Složka `kurz/` zůstává beze změny.

## 2. Jak se ze souboru stane běžící program?

V editoru přes Ctrl+P otevři `cviceni/Week_01/distance.py`. Všimni si funkce nahoře a volání pod `if __name__ == "__main__":`. Když soubor spustíš přímo, Python provede i tento blok. Když kontrola použije `from distance import distance_m`, načte funkci bez čtení argumentů terminálu.

```bash
python distance.py --help
python check.py
echo $?
```

Nápověda popíše vstupy. V nedokončené kostře je očekávaný výsledek druhého příkazu `NotImplementedError: TODO`. Návratový kód předchozího příkazu ukáže `echo $?`. Nula značí úspěšný běh, nenulový kód chybu. Číselnou správnost posuzuj zvlášť.

## 3. Co přesně ověřuji?

Nejdřív si v [úloze 4](../Week_01/README.md) zapiš vlastní odhad a ulož výchozí stav v Gitu. Projdi nabídnutý návrh a doplň jednu schválenou změnu. Ctrl+S zapíše změny na disk. Šipka nahoru v terminálu vyvolá minulý příkaz, Enter ho zopakuje.

```bash
python distance.py 36 5
python check.py
git status --short
git diff -- distance.py check.py
```

- `python` je program, `distance.py` název souboru a `36` a `5` argumenty v pořadí rychlost v km/h a čas v sekundách. Vyzkoušej také vlastní dvojici.
- `check.py` porovná vybrané výsledky se zadanými hodnotami. Při každém běhu se funkce načte z disku. Nepoužívej přepínač `-O`, protože vypíná aserce.
- V rozdílu hledej řádky se znaménky `-` a `+`. Ověř, že se změnila jen povolená funkce. Nové nesledované soubory (`??`) si otevři zvlášť. Po `git add` zkontroluj také `git diff --cached`.
- V `zapis.md` uveď příkaz, očekávání, výsledek, omezení a důvod přijetí či odmítnutí. Pak pokračuj v zadání dílny.

## 4. Jak číst chybu?

| Co vidím | Co ověřím jako první |
|---|---|
| Výzva `>>>` | Jsem v interaktivním Pythonu. Přes `exit()` se vrátím do terminálu. |
| `can't open file` nebo `FileNotFoundError` | Přes `pwd` a `ls` ověřím cestu. Relativní cesta `data/…` začíná v pracovní složce. |
| `NotImplementedError: TODO` | V posledním odkazu na svůj skript najdu nedoplněné místo. |
| `AssertionError` | Přečtu zprávu, porovnám skutečnost s očekáváním a zmenším příklad. Dodané kontroly a tolerance zachovám. |
| Po opravě vidím starý výsledek | Ověřím cestu otevřeného souboru, uložím jej a zopakuji příkaz. Graf v `tmp/` po novém běhu otevřu znovu. |

Dlouhý běh lze přerušit přes Ctrl+C. Pokud posíláš chybu tutorovi, vyber jen relevantní řádky bez osobních údajů. V režimu 🚫 zůstává AI vypnutá.
