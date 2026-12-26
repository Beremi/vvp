# 09 · Úlohy: řídké matice v praxi

**Úlohy 1–4, ≈ 40 min.** Výklad najdeš v `kurz/Week_09/`. V terminálu kontejneru začni v kořeni `vvp-DU`. Při dalším otevření stačí příkaz `cd` z posledního řádku.

```bash
test -e cviceni/Week_09 || cp -r kurz/Week_09 cviceni/
cd cviceni/Week_09
```

Ulož skript a spusť uvedený příkaz. Místo `raise NotImplementedError("TODO")` patří tvoje řešení. Předpovědi, odpovědi a rozhodnutí piš do [zápisu](zapis.md). Neměň dodané kontroly ani tolerance. Grafy a dočasné výstupy patří do `tmp/`.

**Režim platí vždy pro jednu úlohu.** 🚫 bez AI · 🧑‍🏫 vysvětlení bez řešení · 🤝 kód po specifikaci a s vlastní kontrolou · 🤖 nejdřív vlastní očekávání, pak plán a jediná schválená změna v [chain.py](chain.py). Předem ulož výchozí stav do Gitu. U 🤖 si přečti `git diff`, sám/sama spusť `python check.py`, vyzkoušej vlastní případ a rozhodni, co přijmeš. Commit a zápis **Použití AI** jsou tvoje práce.

## 1. 🚫 Předpověz tvar

[u01.py](u01.py) · `python u01.py`

Bez spuštění doplň `predictions`: tvary `A @ v` a `A * v`, počet uložených nenulových hodnot a velikost husté matice v bajtech. Pak spusť kontrolu; `A` má rozměr `4×4`, diagonálu 2 a vedlejší diagonály −1, `v` má čtyři prvky.

<details><summary>Vysvětlení</summary>

`@` vrací vektor, kdežto `*` rozšíří vektor na tvar matice a násobí po prvcích. Vedle čtyř diagonálních hodnot jsou tři pod diagonálou a tři nad ní. Hustý výpočet paměti je `4*4*8`.

</details>

## 2. 🧑‍🏫 COO a opakované pozice

[u02.py](u02.py) · `python u02.py`

Sestav `C` z dodaných trojic ve formátu COO a převeď ho do CSR. Vypiš hustou podobu (tady je malá) a `C @ [1, 2, 3]`.
Kontrola použije ruční součet příspěvků na opakované pozici. Vysvětli, proč se na pozici `(0,0)` příspěvky sečtou.

*Tvoje vysvětlení:*

Použití AI: …

## 3. 🤖 Řetězec, nebo prstenec

**Úprava** [chain.py](chain.py) · **ověření** `python check.py`

Po doplnění spusť například `python chain.py 4`. Změň vstup a předem odhadni, co se změní na výstupu. Popis argumentů vypíše `python chain.py --help`.

Napiš `chain_matrix(n)`: diagonála je počet sousedů (uvnitř 2, na konci 1), vedlejší diagonály jsou −1. Pro `n=1` nemá bod žádného souseda, takže matice obsahuje jen nulu. Vrať `csr_array`.

Před případným dotazem napiš Kontext · Úkol · Omezení · Ověření. Kontrola použije ruční matici tří bodů a konstantní vektor.

**Rozsah a vlastní zkouška.** Povol jen tělo `chain_matrix`. Vezmi čtyři body a ručně vyznač vliv jedničky v prvním bodě a nul jinde. Porovnej s jedním násobením matice vektorem a ověř typ výsledné matice. Ponech dodané kontroly i zvláštní případ jednoho bodu.

<details><summary>Varianta bez agenta · návrh k recenzi</summary>

Návrh spojuje poslední bod s prvním a na diagonálu zapíše počet sousedů v tomto novém grafu. Vyzkoušej, zda ho prozradí konstantní vektor. Potom sestav správný řetězec podle nákresu.

</details>

**Před změnou** · vstup a očekávání včetně důvodu … · povolený zásah … · co bude důvodem k odmítnutí …

**Po změně.** Proč může projít kontrola konstanty i se špatnými sousedy? Uveď výsledek pro krajní bod.

Moje pozorování … · rozhodnutí a důvod …

Použití AI · nástroj/model nebo práce bez AI … · co jsem převzal/a a jak jsem to ověřil/a …

## 4. 🤝 Vyrovnání v řetězci

[u04.py](u04.py) · `python u04.py`

Pro `n=40` sestav `A_chain=I+0.5*chain_matrix(n)`. Pravá strana je nulová kromě jedniček na pozicích `18:22`. Vyřeš soustavu do `x_direct` pomocí `spsolve` a do `x_iter` pomocí `cg` (`rtol=1e-10`, `atol=0`). Vykresli původní a nové hodnoty.

Nejdřív napiš specifikaci a zdůvodni kontrolu: známá matice je symetrická a její řádky mají součet 1, proto se má zachovat součet hodnot. Kontrola porovná i oba řešiče a reziduum. Stačí jeden dotaz.

*Specifikace a vysvětlení zachování součtu:*

Použití AI: …

## Navíc (doma)

### 5. 🧑‍🏫 Opakované vyrovnání

[u05.py](u05.py) · `python u05.py`

Převezmi matici z úlohy 4, rozlož ji jednou pomocí `splu` a proveď 20 vyrovnání. Výsledek včetně vstupu ulož do `history` s tvarem `(21, 40)`. Vykresli první a poslední stav, zkontroluj součty a vysvětli výhodu jednoho rozkladu.

Použití AI: …

## Výzva

### 6. 🤝 Dominantní frekvence

[u06.py](u06.py) · `python u06.py`

Najdi hlavní frekvenci dodaného signálu (`peak_hz`) pomocí `scipy.fft.rfft` a `rfftfreq`; nejdřív odečti průměr. Vykresli velikost koeficientů proti frekvenci. Bez teorie FFT: postup z hlavního notebooku ověř na známém vstupu.

Před případným dotazem napiš specifikaci a jako nezávislou kontrolu použij známou frekvenci ze vzorce signálu. Stačí jeden dotaz.

*Specifikace a komentář:*

Použití AI: …

## Co dál

DU5 vypracuj v `DU5/du5.py`. Sestavíš matici ze sousedů mřížky a pomocí soustavy vyrovnáš hodnoty mezi buňkami.
