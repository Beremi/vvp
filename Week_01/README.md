# 01 · Úlohy v editoru, Gitu a terminálu

**60 minut včetně dílny.** Výklad najdeš v `kurz/Week_01/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_01 || cp -r kurz/Week_01 cviceni/
cd cviceni/Week_01
```

Návod k terminálu najdeš v `kurz/docs/terminal.md`.

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [distance.py](distance.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🚫 Účty a prostředí

[u01.py](u01.py) · `python u01.py`

- [ ] V soukromém `vvp-DU` ze šablony mám přidaného vyučujícího `Beremi`, adresu jsem zapsal/a do LMS a mám zapnuté dvoufázové ověřování.
- [ ] Mám otevřenou kopii v `cviceni/Week_01/`, našel/našla jsem terminál, Source Control a jádro **Python (vvp)**.
- [ ] Umím zavřít chat i vypnout doplňování. Vím, kdy mám odmítnout příkaz a kde jsou pravidla v `AGENTS.md`.
- [ ] Pro dílnu mám připravenou cestu (školní server / agent v editoru / dodaný návrh).

Při potížích pokračuj ve dvojici u funkčního pracoviště. Vlastní přístup do GitHubu dokonči do bloku 3 kvůli DU1.

Spusť `python u01.py`. Pokud chybí knihovny nebo nesedí verze Pythonu, ověř, že máš otevřený terminál kontejneru kurzu.

## 2. 🚫 První funkce a kontrola

[u02.py](u02.py) · `python u02.py`

Do `u02.py` doplň `greet` a `circle_area` podle ukázky z výkladu (§5.3). Kontrola ověří pozdrav a obsah kruhu pro dva známé poloměry. Než ji spustíš, přečti si, jaké hodnoty očekává.

## 3. 🧑‍🏫 Tutor: vysvětli a převyprávěj

[u03.py](u03.py) · `python u03.py`

Funkce v `u03.py` počítá nejmenší společný násobek. Používá cyklus `while` a přiřazení dvou proměnných najednou, které jsme ještě neprobrali. Spusť ji.

1. Otevři chat, vyber agenta `tutor` a pošli mu tento prompt i s kódem funkce:

   ```text
   Jsem začátečník v Pythonu. Vysvětli mi řádek po řádku, co dělá tato funkce
   a proč dává správný výsledek. Nepiš žádný nový kód. Na konci mi polož
   jednu kontrolní otázku.

   <sem vlož kód funkce lcm>
   ```
2. Odpověz na kontrolní otázku a doptej se, čemu nerozumíš.
3. **Zavři chat** a do `zapis.md` napiš vlastními slovy (3–5 vět), jak funkce funguje. Do chatu se přitom nedívej. Připiš jednu otázku, kterou jsi tutorovi položil/a.

Bez chatu si pro jeden pár vypiš hodnoty `x, y` po jednotlivých krocích. Požádej souseda, ať ti položí kontrolní otázku. V záznamu uveď práci bez AI.

*Moje vysvětlení:* …

*Moje otázka tutorovi:* …

Použití AI: …

## 4. 🤖 Dílna · Převezmeš výpočet dráhy?

**Úprava** [distance.py](distance.py) · **ověření** `python check.py`

**25 minut ve dvojici nebo samostatně.** Jeden člověk zadává práci, druhý vybírá vlastní kontrolní vstup. Pak si role vyměňte. Živý agent je volitelný.

### Nejdřív bez AI

Auto jede stálou rychlostí. Vstupy jsou konečná nezáporná čísla, rychlost v km/h a čas v sekundách. Výstup má být v metrech. Do `zapis.md` zapiš odhad pro 36 km/h po 1 s a po 5 s. Zvol ještě jinou rychlost i čas a vlastní výsledek si nech pro sebe. Teprve teď spusť `python draft.py`. Proč první kontrola projde, i když je návrh chybný?

### Jedna změna

V terminálu ověř přes `pwd`, že jsi v `cviceni/Week_01`. Ulož výchozí stav. Pokud `git diff --cached` ukáže nesouvisející práci, zastav se a odděl ji.

```bash
git status -sb
git add -- distance.py draft.py check.py zapis.md
git diff --cached
git commit -m "Ulož zadání a předpověď dráhy"
python distance.py --help
python check.py
```

Poslední příkaz má u prázdné funkce skončit na `NotImplementedError`. Přečti poslední řádek a najdi místo v `distance.py`. Ve VS Code otevři tento soubor a ulož ho před každým během.

> Řeším 🤖 v `cviceni/Week_01`. Navrhni plán bez úprav a počkej. Smíš doplnit jen tělo `distance_m` v `distance.py`. Pro konečnou nezápornou rychlost v km/h a čas v sekundách vrať při rovnoměrném pohybu dráhu v metrech. Zachovej rozhraní příkazové řádky, kontroly i tolerance. Nepřidávej závislosti. Po jediné úpravě spusť `python check.py`, ukaž rozdíl a skonči. Nic necommituj.

Povol úpravu až po přečtení plánu. **Bez připojení** posuď návrh z `draft.py` a oprav jeho myšlenku v těle `distance_m`. Návrh nech pro srovnání.

### Důkaz a rozhodnutí bez AI

```bash
git diff
python distance.py 36 5
echo $?
python check.py
```

První argument je rychlost, druhý čas. Nula v `echo $?` znamená, že předchozí příkaz doběhl úspěšně. Ověř jednotky, nulový čas a vlastní vstup. Kterou chybu poznáš až při změně času? Do **Použití AI** v `zapis.md` zapiš skutečné výsledky a své rozhodnutí. Když se změnila kontrola, změnu odmítni a porovnej dotčené řádky s výchozím commitem. Přijatou verzi ulož sám/sama.

```bash
git add -- distance.py zapis.md
git diff --cached
git commit -m "Ověř dráhu pro různé doby jízdy"
```

## 5. 🚫 Vlastní repozitář a push

Zavři agenta. Ověř, že terminál je v `cviceni/Week_01`. Zkontroluj uložené změny z dílny a další hotové úlohy. V Source Control otevři rozdíl u každého souboru. Podle potřeby ulož další práci samostatným commitem. Nezařazuj výstupy, `tmp/`, osobní údaje ani přístupové klíče.

```bash
git status -sb
git log -1 --oneline
git push
```

Na GitHubu najdi stejný commit a otevři odeslaný skript. Pokud zatím pracuješ ve dvojici, později zopakuj postup ve svém repozitáři. Kopii týdne podruhé nepřepisuj.

## Navíc (doma)

### 6. 🚫 Git: tři commity a větev

[u06.py](u06.py) · `python u06.py`

Pracuješ v cvičném repozitáři `tmp/git-ukol` (složka `tmp/` je v gitu ignorovaná, nic se nepomíchá s tvým `vvp-DU`). Z `Week_01` zadej `mkdir -p tmp/git-ukol` a `cd tmp/git-ukol`. Pracuj v terminálu a před kontrolou se vrať přes `cd ../..`.

1. Založ repozitář s hlavní větví `main` a zkontroluj, že má git tvou identitu (`git config user.name`).
2. Vytvoř `poznamky.md` (obsah níže) a commitni ho.
3. Vytvoř `vypocet.py` (obsah níže) a commitni ho samostatným commitem.

Soubor vytvoříš v editoru (Explorer → `tmp/git-ukol` → *New File*), nebo v shellu: `cat > soubor <<'EOF'`, pak obsah a nakonec řádek `EOF`.

```text
# Poznámky k VVP
Volný pád: h = g t^2 / 2
Hodnota g: 9.81 m/s^2
```

```python
"""Výpočty k volnému pádu."""

G = 9.81  # tíhové zrychlení [m/s^2]


def fall_time(h):
    """Doba volného pádu [s] z výšky h [m]."""
    return (2 * h / G) ** 0.5
```

4. Vytvoř větev `funkce2`, přidej do `vypocet.py` druhou funkci (třeba rychlost dopadu $v = \sqrt{2 g h}$) a commitni.
5. Přepni se do `main` a sluč do ní větev `funkce2`. Na konci zůstaň ve větvi `main`.

Příkazy prováděj v `tmp/git-ukol`. Kontrola ověří, že historie má aspoň 3 commity, že je `funkce2` sloučená do `main` a že `vypocet.py` na `main` obsahuje dvě funkce.

Podívej se na výstup `git merge`. Vznikl při sloučení nový commit?

<details><summary>Vysvětlení</summary>

Nevznikl. Git vypsal **Fast-forward**: na `main` od vytvoření větve `funkce2` nic nepřibylo, takže stačilo posunout ukazatel `main` na poslední commit větve. Slučovací commit vznikne, až se historie skutečně rozdvojí – v úloze 7.

</details>

### 7. 🚫 Git: konflikt sám/sama

[u07.py](u07.py) · `python u07.py`

Pokračuješ v `tmp/git-ukol`.

1. Vytvoř větev `presnost` a v ní změň třetí řádek `poznamky.md` na `Hodnota g: 9.80665 m/s^2 (normální tíhové zrychlení)`. Commitni.
2. Přepni se do `main` a tam změň **tentýž řádek** na `Hodnota g: 9.81 m/s^2 (stačí tři platné cifry)`. Commitni.
3. Sluč `presnost` do `main`. Git ohlásí konflikt.
4. Otevři `tmp/git-ukol/poznamky.md` v editoru, rozhodni, která hodnota platí (nebo napiš vlastní řádek), a smaž všechny značky `<<<<<<<`, `=======`, `>>>>>>>`. Ulož.
5. Dokonči merge: `git add poznamky.md` a `git commit -m "Sluč větev presnost"`.

Příkazy prováděj v `tmp/git-ukol`. Kontrola ověří, že v souboru nezůstala žádná značka, že historie obsahuje slučovací commit a že je repozitář čistý.

### 8. 🧑‍🏫 Ověř asistenta

[u08.py](u08.py) · `python u08.py`

Zeptej se agenta `tutor`: „Co se změnilo v NumPy 2 oproti NumPy 1?“ Vyber z odpovědi dvě tvrzení a ověř je kódem. Například: je nainstalovaná verze opravdu ta, o které asistent mluví? Existuje ještě alias `np.float_`? Skript obě otázky zkontroluje.

*Co asistent tvrdil, co jsem ověřil/a a jak to dopadlo:* …

Použití AI: …

<details><summary>Vysvětlení</summary>

Asistent zná svět jen do data, kdy skončil jeho trénink; o novějších verzích neví, a přesto často odpoví s jistotou. Nainstalovaná verze (`np.__version__`) je fakt, odpověď chatu ne. Alias `np.float_` NumPy 2.0 odstranil (správně je `np.float64`); starší kód a starší rady ho ale používají a skončí chybou `AttributeError`. K zastaralým API se vrátíme v bloku 5.

</details>

### 9. 🚫 Git navíc

V repozitáři `tmp/git-ukol` vyzkoušej tři příkazy a ke každému napiš jednou větou, co udělal:

- `git log -p -1 vypocet.py` – co znamená `-p`, co `-1` a co jméno souboru na konci?
- `git show HEAD~1` – co je `HEAD~1`?
- `git restore --staged poznamky.md` – nejdřív v souboru něco změň a dej `git add`, pak tento příkaz a nakonec `git status`. Kde změna skončila?

Příkazy zadávej v `tmp/git-ukol`.

*Moje poznámky:* …

## Co dál

Do bloku 3 dokonči vlastní repozitář a ověř push. Příště budeš sledovat stav proměnných v debuggeru a posuzovat, jestli dvě varianty funkce splňují stejné zadání.
