# 10 · Úlohy: spolehlivý kód a agent

**Úlohy 1–4, ≈ 50 min.** Výklad najdeš v `kurz/Week_10/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_10 || cp -r kurz/Week_10 cviceni/
cd cviceni/Week_10
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [integral.py](integral.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🤖 Převezmi průběžný integrál

**Úprava** [integral.py](integral.py) · **ověření** `python check.py`

Po doplnění spusť například `python integral.py --nodes 0 0.5 2 --values 0 1 4`. Změň vstup a předem odhadni, co se změní na výstupu. Popis argumentů vypíše `python integral.py --help`.

Pracuj v kopii ve svém repozitáři. Doplň jedinou funkci `cumulative_trapezoid(values, nodes)` v `integral.py`. Vstupy jsou jednorozměrné posloupnosti stejné délky, mají aspoň dva prvky, konečné hodnoty a rostoucí uzly. Ošetřování jiných vstupů nyní není součástí zadání.

Výstup: nové pole `float64` se stejnou délkou jako vstup. Prvek `k` je lichoběžníkový integrál od prvního uzlu po uzel `k`; první prvek je nula. Uzly nemusí být rovnoměrné. Použij NumPy, knihovní kumulativní integraci ve vlastní funkci nevolej.

Pracuj v terminálu ve složce `cviceni/Week_10`. Nejdřív odvoď jeden výsledek pro přímku na **nerovnoměrných** uzlech.

1. Přečti `git status -sb`. Ulož výchozí verzi úlohy, ověř čistý stav, poznamenej si původní větev. Pak `git switch -c agent/integral`.
2. Předej jen pravidla a zadání. Změna se smí týkat jen těla `cumulative_trapezoid`. Zakázané jsou změny kontrol, tolerancí, závislostí i modulu `numerics.py`. Bez agenta použij návrh z §4 hlavního notebooku a sám/sama ho prověř.
3. Porovnej výsledek se SciPy i se svou přímkou. Proč tyto dvě kontroly ověřují různé věci? Ukaž, co se stane, když použiješ jedinou šířku ve všech intervalech.
4. Spusť `python check.py` a vlastní případ v `vlastni.py`. Popiš rozhodnutí v `zapis.md`. Projdi `git diff`, `git add -- integral.py vlastni.py zapis.md` a `git diff --cached`. Commitni pouze přijatou verzi.
5. Ulož práci a ověř čistý stav. Vrať se na původní větev pomocí `git switch -`. Přijatý commit začleň příkazem `git merge --ff-only agent/integral`. Při odmítnutí neslučuj. Když se větve rozešly, ukaž vyučujícímu `git log --oneline --graph --all` a nic nepřepisuj.

Pro dalšího čtenáře napiš, co umí výpočet, pro jaké vstupy byl ověřen a kde ho nepoužívat. Potom projdi podstrčenou záplatu v úloze 4.

## 2. 🚫 Kontrola z primitivní funkce

[u02.py](u02.py) · `python u02.py`

Napiš `integrate_quadratic(n)`: integrál $x^2$ na $[0,1]$ lichoběžníkem s `n` stejnými podintervaly. Pro `n=10` a `n=20` ulož absolutní chyby do `errors`; přesnou hodnotu získej ručně. Kontrola ověří obě chyby a jejich poměr. Jak se změní chyba při půlení kroku?

## 3. 🧑‍🏫 Proč import nevidí změnu?

V interaktivním Pythonu zavoláš `from numerics import trapezoid_samples`. Potom opravíš modul a provedeš `import numerics`. Proč může jméno `trapezoid_samples` pořád odkazovat na starou funkci? Popiš rozdíl mezi opětovným importem a novým během `python u02.py`.

## 4. 🚫 Recenze záplaty

[u04.py](u04.py) · `python u04.py`

Přečti `numkit_patch/agent.diff` bez aplikování. Ke třem problémům zapiš soubor nebo funkci a vlastními slovy důvod odmítnutí. U každého uveď, jak bys dopad nezávisle ověřil/a. Kontrola hlídá jen vyplnění slovníku; věcnou správnost projdi s vyučujícím.

## Navíc (doma)

### 5. 🤝 Stručné zadání projektu pro agenta

Do začátku `projekt/zapis.md` napiš kontext, úkol, omezení a ověření. Uveď konkrétní vstupy a výstupy, jeden analytický případ a jednu knihovní referenci. Popiš, které funkce agent smí měnit a které kontroly zůstávají pevné.

Volitelně dej tento odstavec do *Ask*: „Najdi nejasná místa v tomto zadání. Nic nepřepisuj.“ Stačí jeden dotaz; připomínky zvaž sám/sama. Přehlednost ověř tím, že spolužák podle zadání popíše očekávaný výstup.

Použití AI: …

## Výzva

### 6. 🚫 Kontrola, která nestačí

V jednoduchém testu by někdo kontroloval pouze délku výsledku a první nulu. Navrhni vlastní chybný výstup, který oběma kontrolami projde. Vysvětli, kterou další kontrolou z `check.py` jej odhalíš a proč ani několik příkladů nedokazuje správnost pro všechny vstupy.

Tvoje odpověď: …

## Co dál

Téma projektu si vybereš dnes; M1 je v neděli 11. týdne. Přesný obsah najdeš v `projekt/zadani.md`. V bloku 11 budeš stejným postupem ověřovat i změny výkonu. DU4 odevzdáváš v neděli tohoto týdne.
