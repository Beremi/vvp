# Odevzdávání a hodnocení domácích úkolů

DU odevzdáváš pushnutím do svého soukromého repozitáře `vvp-DU`. Přesná data najdeš v LMS.
Hodnotí se poslední commit, který dorazil na GitHub před termínem (neděle 23:59).

| DU | Zadání v bloku | Neděle týdne | Zdroj v kurzu | Režim | Body |
|---|---|---|---|---|---|
| DU1 | 03 | 5 | `Week_03/DU1/README.md` | 🧑‍🏫 | 10 + 2 bonus |
| DU2 | 04 | 6 | `Week_04/DU2/README.md` | 🧑‍🏫 | 10 + 2 bonus |
| DU3 | 06 | 8 | `Week_06/DU3/README.md` | 🧑‍🏫 | 10 + 2 bonus |
| DU4 | 08 | 10 | `Week_08/DU4/README.md` | 🤝 | 10 + 2 bonus |
| DU5 | 09 | 12 | `Week_09/DU5/README.md` | 🤝 | 10 + 2 bonus |

Za DU získáš nejvýš 50 bodů; bonusy doplňují ztráty. Projekt má dalších 50 bodů.
K absolvování potřebuješ aspoň 51 bodů celkem a obhájený projekt.

## 1. Nastavení repozitáře

1. Ze [šablony](https://github.com/Beremi/vvp-DU-template) vytvoř soukromý repozitář `vvp-DU`.
2. Přidej vyučujícího `Beremi` jako collaborator a do formuláře v LMS zapiš adresu repozitáře.
3. Otevři Codespace. Příprava naklonuje kurz do `kurz/` a připraví společné prostředí.
   Výpočty spouštěj v terminálu kontejneru podle [návodu](nastaveni_AI.md).

## 2. Práce na DU

Začni v čistém repozitáři. Pokud už DU1 existuje, pokračuj ve své kopii. Následující příklad je pro první uložení zadání z kořene repozitáře.

```bash
git -C kurz pull --ff-only
test -e DU1 || cp -r kurz/Week_03/DU1 DU1
git status --short
git add -- DU1
git diff --cached --stat
git commit -m "DU1: zadání"
git push
```

Otevři `DU1/README.md` a `DU1/du1.py`. Data ponech v `data/`. Výpočty a vlastní kontroly piš do skriptu, číslované odpovědi a **Použití AI** do `DU1/zapis.md`. Z kořene repozitáře spusť

```bash
cd DU1
python du1.py --help
python du1.py
python check.py
```

Skript znovu načte všechny definice při každém spuštění. První `NotImplementedError` ukazuje nedokončené místo. Po dokončení povinné části musí výpočet a kontroly doběhnout bez výjimky. Pro dobrovolné části použij přepínače v zadání, například `python du1.py --bonus-a`. U DU3 použij stejný výběr bonusů i pro `check.py`.

Názvy souborů, jména a signatury zadaných funkcí, text zadání ani dodané kontroly neměň.
Kontroly spouštěj průběžně. Po každé ucelené změně si přečti rozdíl a ulož přijatou verzi do Gitu.

U DU1–DU3 smí AI jen vysvětlovat; kód píšeš sám/sama. U DU4–DU5 smí navrhovat kód,
ale musíš ho zadat, nezávisle ověřit a použití průběžně zapsat do `zapis.md`.
Viz [pravidla AI](pravidla_AI.md) a [šablona záznamu](AI_LOG_sablona.md).

**Jak převzít výpočet.** U DU1–DU3 posuzuješ připravený návrh, doplňuješ podstatné části algoritmu a ověření děláš samostatně. U DU4–DU5 může chat po specifikaci dodat veškerý kód. Předem uveď očekávaný výstup a vlastní rozlišující příklad. Ty rozhodneš, zda je návrh přijatelný. V `zapis.md` uchovej i důvod a pozorovaný výsledek.

## 3. Před odevzdáním

- [ ] Výpočet i `python check.py` doběhnou ze složky úlohy včetně zvolených bonusů.
- [ ] Zkontroloval/a jsi výsledky a doplnil/a písemné odpovědi a případné potíže do `zapis.md`.
- [ ] Data se načítají relativně z `data/`, generované soubory jdou do `tmp/`.
- [ ] Používáš knihovny společného prostředí; **Použití AI** je vyplněné i při práci bez AI.
- [ ] Příkazy a vstupní soubory stačí ke zopakování výpočtu i bez předchozího obsahu `tmp/`.
- [ ] Vše je commitnuté a pushnuté před termínem; poslední commit vidíš na GitHubu.

Commity po termínu se nehodnotí. Pravidla pro pozdní odevzdání najdeš v LMS.

## 4. Hodnocení (10 b + 2 b bonus)

| Část | Body |
|---|---|
| Správnost výsledků (`check.py` a skrytá kontrola vyučujícího) | 5 |
| Ověření a komentáře | 4 |
| Přehlednost řešení a Použití AI | 1 |
| Bonus | +2 |

Vyučující spustí oba skripty v čistém prostředí, ověří další vstupy a okrajové případy
a přečte tvoje závěry. Splnění dodaných kontrol samo o sobě nezaručuje plný počet bodů.
Hodnocení provádí vyučující bez AI. Bonusy mají společný strop 50 bodů za DU.

Ze 4 bodů za ověření a komentáře připadá po jednom bodu na nezávislý zdroj očekávání, rozlišující vstup nebo posouzení návrhu, skutečný výsledek s přesností odpovídající úloze a vysvětlení závěru v odpovědích. Podíly ručně a strojově zapsaných řádků v povoleném režimu nehrají roli.

Každý během semestru **obhajuje aspoň jeden DU**: 5 minut během samostatné práce v blocích 05–12,
bez AI. Termín se dozvíš předem. Vysvětlíš vybranou část skriptu, předpovíš účinek malé změny,
provedeš ji a ověříš. Počítej s minutou na vstup, minutou na předpověď, dvěma na změnu a běh a minutou na závěr. Pokud vlastní kód nevysvětlíš, může se hodnocení snížit.

## 5. Když něco nejde

| Problém | Co zkontrolovat |
|---|---|
| Kontrolní skript hlásí chybu | Přečti poslední řádek tracebacku, hodnoty a tvary vstupů. Dodanou kontrolu ani toleranci neupravuj. |
| Skript funguje jen v jednom terminálu | Porovnej `pwd`, `python --version`, uložený soubor a relativní cesty k datům. |
| Aktualizace `kurz/` selhala | Uchovej si vlastní změny mimo `kurz/`, potom vyřeš stav gitu; materiály upravuj jen v kopii. |
| Došla kvóta Codespaces | Použij stejné prostředí lokálně přes VS Code + Docker + Dev Containers. |

## Pro autory materiálů

Složka DU obsahuje zadání `README.md`, skript `duN.py` s funkcemi a experimenty, pevné kontroly `check.py` a `zapis.md` pro výsledky, zdůvodnění a použití AI. Volitelný bonus nesmí bránit spuštění povinné části. Dodatečné kontroly pro vyučujícího patří do neveřejného `reseni_check.py`. Podrobnosti jsou v [návodu pro autory](../tools/README.md).
