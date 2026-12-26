# Odevzdávání a hodnocení domácích úkolů

DU odevzdáváš pushnutím do svého soukromého repozitáře `vvp-DU`. Přesná data najdeš v LMS.
Hodnotí se poslední commit, který dorazil na GitHub před termínem (neděle 23:59).

| DU | Zadání v bloku | Neděle týdne | Zdroj v kurzu | Režim | Body |
|---|---|---|---|---|---|
| DU1 | 03 | 5 | `Week_03/DU1/du1.ipynb` | 🧑‍🏫 | 10 + 2 bonus |
| DU2 | 04 | 6 | `Week_04/DU2/du2.ipynb` | 🧑‍🏫 | 10 + 2 bonus |
| DU3 | 06 | 8 | `Week_06/DU3/du3.ipynb` | 🧑‍🏫 | 10 + 2 bonus |
| DU4 | 08 | 10 | `Week_08/DU4/du4.ipynb` | 🤝 | 10 + 2 bonus |
| DU5 | 09 | 12 | `Week_09/DU5/du5.ipynb` | 🤝 | 10 + 2 bonus |

Za DU získáš nejvýš 50 bodů; bonusy doplňují ztráty. Projekt má dalších 50 bodů.
K absolvování potřebuješ aspoň 51 bodů celkem a obhájený projekt.

## 1. Nastavení repozitáře

1. Ze [šablony](https://github.com/Beremi/vvp-DU-template) vytvoř soukromý repozitář `vvp-DU`.
2. Přidej vyučujícího `Beremi` jako collaborator a do formuláře v LMS zapiš adresu repozitáře.
3. Otevři Codespace. Příprava naklonuje kurz do `kurz/` a připraví společné prostředí.
   V notebooku vyber **Python (vvp)**. Podrobnosti: [nastavení](nastaveni_AI.md).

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

Otevři `DU1/du1.ipynb`. Obsahuje zadání, místa pro kód, krátké buňky **Kontrola**, písemné odpovědi
a sekci **Použití AI**. Případná data jsou v `data/`. Vše řešíš v tomto notebooku.
Názvy souborů, jména a signatury zadaných funkcí, text zadání ani dodané kontroly neměň.
Vlastní ověření přidej do dalších buněk. Kontroly spouštěj průběžně a pravidelně commituj a pushuj.

U DU1–DU3 smí AI jen vysvětlovat; kód píšeš sám/sama. U DU4–DU5 smí navrhovat kód,
ale musíš ho zadat, nezávisle ověřit a použití průběžně zapsat do notebooku.
Viz [pravidla AI](pravidla_AI.md) a [šablona záznamu](AI_LOG_sablona.md).

**Jak převzít výpočet.** U DU1–DU3 posuzuješ připravený návrh, doplňuješ podstatné části algoritmu a ověření děláš samostatně. U DU4–DU5 může chat po specifikaci dodat veškerý kód. Předem uveď očekávaný výstup a vlastní rozlišující příklad. Ty rozhodneš, zda je návrh přijatelný. Přímo v notebooku uchovej i důvod a pozorovaný výsledek.

## 3. Před odevzdáním

- [ ] Notebook projde **Restart & Run All** v jádru Python (vvp).
- [ ] Prošel/prošla jsi kontrolní buňky a doplnil/a písemné odpovědi; případné potíže jsi popsal/a.
- [ ] Data se načítají relativně z `data/`, generované soubory jdou do `tmp/`.
- [ ] Používáš knihovny společného prostředí; **Použití AI** je vyplněné i při práci bez AI.
- [ ] Výstupy před uložením vymaž (*Clear All Outputs*); vyučující notebook spustí znovu.
- [ ] Vše je commitnuté a pushnuté před termínem; poslední commit vidíš na GitHubu.

Commity po termínu se nehodnotí. Pravidla pro pozdní odevzdání najdeš v LMS.

## 4. Hodnocení (10 b + 2 b bonus)

| Část | Body |
|---|---|
| Správnost výsledků (kontroly v notebooku a skrytá kontrola vyučujícího) | 5 |
| Ověření a komentáře | 4 |
| Přehlednost notebooku a Použití AI | 1 |
| Bonus | +2 |

Vyučující spustí notebook v čistém prostředí, ověří další vstupy a okrajové případy
a přečte tvoje závěry. Splnění dodaných kontrol samo o sobě nezaručuje plný počet bodů.
Hodnocení provádí vyučující bez AI. Bonusy mají společný strop 50 bodů za DU.

Ze 4 bodů za ověření a komentáře připadá po jednom bodu na nezávislý zdroj očekávání, rozlišující vstup nebo posouzení návrhu, skutečný výsledek s přesností odpovídající úloze a vysvětlení závěru v odpovědích. Podíly ručně a strojově zapsaných řádků v povoleném režimu nehrají roli.

Každý během semestru **obhajuje aspoň jeden DU**: 5 minut během samostatné práce v blocích 05–12,
bez AI. Termín se dozvíš předem. Vysvětlíš vybranou část notebooku, předpovíš účinek malé změny,
provedeš ji a ověříš. Počítej s minutou na vstup, minutou na předpověď, dvěma na změnu a běh a minutou na závěr. Pokud vlastní kód nevysvětlíš, může se hodnocení snížit.

## 5. Když něco nejde

| Problém | Co zkontrolovat |
|---|---|
| Kontrolní buňka hlásí chybu | Přečti poslední řádek tracebacku, hodnoty a tvary vstupů. Dodanou kontrolu ani toleranci neupravuj. |
| Notebook funguje jen po ručním spouštění buněk | Restartuj jádro a spusť vše odshora; doplň chybějící definice a importy. |
| Aktualizace `kurz/` selhala | Uchovej si vlastní změny mimo `kurz/`, potom vyřeš stav gitu; materiály upravuj jen v kopii. |
| Došla kvóta Codespaces | Použij stejné prostředí lokálně přes VS Code + Docker + Dev Containers. |

## Standardní text do DU (pro autory materiálů)

V každém `duN.ipynb` použij sekce Instrukce k odevzdávání, Motivace, číslované části,
Ověření (od DU4), Bonus, Příprava na obhajobu a Použití AI. Přidej výše uvedenou rubriku.
Hlavička: `**<emoji> Režim: …** · 10 b + 2 b bonus · odevzdání v neděli N. týdne · odhad práce A–B h`.

```markdown
## Instrukce k odevzdávání

**Termín:** viz LMS (neděle N. týdne, 23:59). Hodnotí se poslední commit pushnutý před termínem.
- Složku `DUn/` zkopíruj do svého soukromého `vvp-DU` (`cp -r kurz/Week_XX/DUn DUn`).
- Řešení, kontroly, experimenty i odpovědi piš do `duN.ipynb`.
  Neměň zadané názvy funkcí, jejich signatury ani dodané kontroly a tolerance.
- Průběžně spouštěj buňky Kontrola. Před odevzdáním dej Restart & Run All a vymaž výstupy.
- Vyplň sekci Použití AI; u DU4–DU5 veď průběžný AI log přímo v notebooku.
- Každý obhajuje alespoň jeden DU (5 minut v bloku, bez AI).
- Bonusy nahrazují ztráty v DU, za všechny DU dohromady nejvýš 50 bodů.
```

Master DU je `_solutions/Week_XX/DUn/duN.ipynb`. Dodatečné kontroly vyučujícího jsou kódové buňky
s tagem `solution-note`; veřejná kopie je neobsahuje. Postup: [tools/README.md](../tools/README.md).
