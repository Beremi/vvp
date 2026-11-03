# Pending proofreading findings for Week 03–04 lecture notebooks (NOT yet applied)

Source: read-only proofreading pass during WP2 (cell indices in [brackets] are 0-based cell positions at the time of review).

## 03a_iterace_a_comprehension.ipynb
1. [23] "Přesněji to v dvojité přesnosti nejde" is false: math.sqrt(2) is correctly rounded (err 9.7e-17); Newton fixed point …0949 is 1 ulp off (err 1.25e-16). Fix: "Newtonova iterace se v dvojité přesnosti dál nepohne: další kroky vracejí stále totéž číslo. `math.sqrt` vrací správně zaokrouhlenou hodnotu, náš výsledek je o 1 ulp vedle."
2. [23] "exponent se zdvojuje" — exponents −1,−2,−3 do not double at first. Fix: "…: od x₂ dál se exponent zdvojuje (2e-3 → 2e-6 → 2e-12); první kroky daleko od kořene jsou pomalejší."
3. [52] Shrnutí: "skončí o ulp vedle math.sqrt" true only for some a (a=3,5,7,0.1,1e10 land exactly). Fix: "…; pro √2 skončí o 1 ulp vedle `math.sqrt` → porovnávej s tolerancí."
4. [50] "`|` spojuje alternativní literály" → "`|` spojuje alternativní vzory (tady dva literály)".
5. [6] self-contradiction → "Právě tohle dělá každý cyklus `for x in values:` — zhruba odpovídá tomuto zápisu".
6. [33] "Která ze dvou řádek" → "Který ze dvou řádků něco vypíše a co?"
7. [42] "V cvičení" → "Ve cvičení".
8. [44] → "`fib(30)` vyvolá přes 2,6 milionu rekurzivních volání".
9. [50] → "Pro neznámý nebo neplatný útvar tu funkce vrací `math.nan`".
10. [52] → "vyčerpaný generátor už nic nevydá (a nehlásí chybu)".

## 03b_vyjimky_a_overovani.ipynb
11. [16] bare except vs except Exception both swallow NameError. Fix: "Obě varianty spolknou i překlepy (`NameError`); holé `except:` navíc chytí `KeyboardInterrupt`, takže program nejde zastavit přes Ctrl+C."
12. [26]/[28] uses `with` before 03c; add "(blok `with` podrobně v 03c; tady jen vymezuje, kde nastavení platí)".
13. [39] tutor box must follow §7.3 pattern: "> 🧑‍🏫 **Zeptej se tutora.** Např.: „Vysvětli mi, proč chyba centrální diference pro velmi malé h zase roste a proč je optimální krok úměrný ε^(1/3).“ (ne „napiš mi …“)."
14. "vs" → "vs." in headings (03b [3]; 04a [1],[11],[16]; 04b [13]).

## 03c_retezce_soubory_moduly.ipynb
15. [51] factorial counts: loop 199 multiplications, recursion 200 multiplications and 201 calls.
16. [40] DU1 tree missing `obrazky/` → add "├── obrazky/          ← obrázky k zadání".
17. [25] stray output `13` from write_text → prefix `_ = `.

## 04a_prostory_jmen_a_closures.ipynb
18./19. cross-ref "(→ 03c §5)" → "(→ 03c §4)" ([1] Předpoklady and [52]).
20. [21] comment wrong: without nonlocal → UnboundLocalError. Fix: `# bez tohoto řádku by message bylo v inner lokální a čtení vpravo by skončilo UnboundLocalError`.
21. [25] → "funkce si s sebou nese odkazy na proměnné obalující funkce, ve které vznikla".
22. [30] → "Knihovní řešiče (integrace, ODR, optimalizace) chtějí funkci s pevně danými argumenty, např. `f(t)` nebo `f(t, y)`."
23. [22] → "Stejné jméno může současně existovat v několika prostorech jmen; tyto výskyty se navzájem nepřepisují."
24. [26] → `# neměnná kopie: když volající později změní svůj seznam, p se nezmění`
25. [28] → "každé volání továrny vytvoří nový, nezávislý stav".
26. [52] "`from modul import jmeno`" → "`from modul import jméno`".
27. [57] → "V buňce uzávěru (objekt `cell`, nezaměňovat s buňkou notebooku)".
28. [32] double punctuation „…2.“. → „…2.“

## 04b_tridy.ipynb
29./30. f-strings cross-ref "(→ 03c §2)" → "(→ 03c §1)" ([1], [7]).
31. [64] json cross-ref "(→ 03c §4)" → "(→ 03c §3)".
32. [55] → "V 03b §4 stačila dvouřádková třída `ConvergenceError(RuntimeError)` s docstringem — pojmenovaný typ chyby."
33. [37] hash claim → "…, takže k ní nejde napsat použitelný hash (podmínku by splnila jen konstanta, a s tou by množina i slovník degenerovaly na seznam)."
34. [75] 🧮 → "Ani jeden návrh to neřeší — a náhodný test v plovoucí čárce to neodhalí, protože součiny počítá stejně zaokrouhleně. Tady pomůže jen znalost, ne test."
35. [75] 🧮 → "může přesný reálný součin ležet až o půl jednotky posledního místa (ulp) mimo vypočtený interval".
36. [13] "v `vars(obj)`" → "ve `vars(obj)`".
37. [13] → "existuje jednou a sdílejí ho všechny instance".
38. [76] → "Atribut třídy sdílejí všechny instance".
39. [22] → "Setter může mít i *odvozená* vlastnost. Příklad: nastavení obsahu přepočítá poloměr. …"
40. [24] → "obyčejná funkce uložená v prostoru jmen třídy".
41. [70]/[71] 🪤 box order: move box to end of [69] before "**Návrh A**"; text "Najdi chyby v obou návrzích, než se podíváš na vysvětlení."
42. [15], [71] double punctuation „…“. → „…“
