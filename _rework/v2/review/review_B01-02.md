# Review v2 – bloky 01 a 02

Rozsah: `Week_01/`, `Week_02/`, `_solutions/Week_01/`, `_solutions/Week_02/` (osnovy `block_01.md`, `block_02.md`).
Veřejné kopie znovu vygenerované z masterů (`strip_solutions.py`); `02x` upraveno přímo.

## Opraveno

### Git za 20 minut (B01 §1) – ověřeno krok za krokem v reálném shellu
Prošel jsem všechny příkazy kroků 0–10 v prázdném `$HOME` (git 2.56, bez systémové konfigurace): bez identity, s identitou,
`git init` bez `-b main` (větev `master`), konflikt i nekonfliktní merge. Výpisy (`@@ -1,3 +1 @@`, Fast-forward, CONFLICT,
graf se 6 commity) sedí s textem. Opravy:
- **Instrukce ke zrcadlu byla nejednoznačná** (b01m-006, b01m-010): „piš bez prvního řádku `cd tmp/git-demo`“ neplatilo pro
  první buňku (první řádek byl `rm -rf …`, pak `cd`, pak `git config user.name "Ada Lovelace"`). Student, který by poslechl,
  by si v repozitáři přepsal identitu na Adu. Teď: první řádek každé buňky patří zrcadlu (`rm … && mkdir … && cd …` je na
  jednom řádku) a řádky s identitou Ady mají komentář `# jen zrcadlo`; instrukce to říká.
- **Krok 0:** `mkdir` → `mkdir -p` (opakované spuštění dřív končilo *File exists*).
- **Krok 3:** „`add` přesune změnu“ → „zařadí“; přidána věta pro *Author identity unknown* → krok 0 (studentům, ne jen vyučujícímu).
- **Krok 7:** přidána věta pro *invalid reference: main* (repozitář s větví `master`): `git branch -m master main`.
- **Krok 9:** přidána věta pro případ, kdy se místo konfliktu otevře editor se zprávou merge (vim / nano / karta VS Code).
- **Poznámka pro vyučujícího (b01m-007):** chybná rada `git branch -m main` při *invalid reference: main* – v kroku 7 je student
  ve větvi `vzorec`, takže by přejmenoval špatnou větev; opraveno na `git branch -m master main`. Doplněny řádky: git < 2.28
  (`unknown switch 'b'`), varování CRLF na Windows, stránkovač `(END)` → `q`.
- **Klikací cesty VS Code** (b01m-006): v Codespace je otevřená složka `vvp-DU`, takže *Initialize Repository* pro
  `~/git-cviceni` nenabídne; doplněno „když máš složku otevřenou (*File → Open Folder*), dnes píšeš do terminálu“.

### Flow a obsah
- B01 §3: odstraněn box ⚠️, který jen opakoval seznam dvou vrstev a tabulku režimů hned nad ním (b01m-038).
- B01 §4: věta o kontrole za 5 minut říká, že jde o šest kroků z `docs/nastaveni_AI.md` §3 (dřív vypadala jako úplný výčet).
- B01 §5.2: meta-věta „automatická kontrola notebooků by buňku odmítla“ nahrazena neutrální; řetězec s chybným kódem
  bez úvodního řádku, takže hláška *on line 1* odpovídá řádku `def`; text upozorní, že horní rámce tracebacku patří k `exec`.
- B02 §4: „Stříšky ukazují přesné místo ve výrazu“ bylo v Jupyteru (IPython 9.18) nepravdivé – stříšky se nevypisují;
  opraveno na „Šipka `---->` ukazuje řádek“.
- B02 §3: „rezidum“ → „reziduum“ (glosář §4.9), dvakrát.
- `01_ukoly` poznámka pro vyučujícího k úloze 1: rozbitý seznam (první odrážka slepená s nadpisem).
- `02x`: věta o „automatické kontrole, která buňku přeskakuje“ (meta) nahrazena pokynem; odkaz „z bloku 2“ → „(→ 02 §2)“.

### Časování B02 (hlavní notebook přes rozpočet)
- **AI past `max_of_three`** (box 🪤 + 2 buňky + vysvětlení + buňka `raises-exception`) přesunuta do `02_ukoly` jako
  **úloha 11 🚫 (Navíc)**: najdi vstup, na kterém funkce selže (`failing_input`), a napiš opravu; kontrola ověří, že původní
  funkce na vstupu selže (výjimkou i špatným výsledkem) a oprava souhlasí s `max` na všech permutacích pěti trojic
  vč. shodných čísel. V §3 zůstala jedna věta o okrajových případech s odkazem na úlohu 11. B02 má dál 2 AI pasti (normalize, almost_equal).
- **Boxy ⚠️ Záměrná chyba: z 5 na 1.** Box zůstal jen u `mean_speed` v §4 (tam se traceback čte). U `{(1, [2]): 1}`,
  `float(10**400)` a v ukázce 💬 „vysvětli chybu“ je místo boxu věta s názvem výjimky; čtvrtý box odešel s `max_of_three`.
- Box ⚠️ Pozor „asistent vysvětluje kód, který čekal“ v ukázce 2 → jedna věta v „Co čekáme“.
- `02x`: box Záměrná chyba u `math.sqrt(-1)` → věta (předchozí věta už chybu ohlašovala).

### Ověřeno beze změny
- Čísla v textu B01/B02/02x proti výstupům (Python 3.14.7): `variance_one_pass` → `0.0` místo `1.0`, rozestup 4 u 3·10¹⁶;
  `ulp(1e20) = 16384`; chyby Heronovy metody 8,6·10⁻² … 2,2·10⁻¹⁶ (5 kroků); reziduum u 2·10¹⁰ = 3,8·10⁻⁶ = `ulp(2e10)`;
  `sum([0.1]*10) == 1.0` (od 3.12) True; tabulka krácení; `Decimal` prec 5 → `0.33333 333.33`; kvadratická rovnice 25 %;
  kontrolní předpovědi úlohy 1; logpoint NSD; `np.float_` v NumPy 2.5 neexistuje.
- 💬 ukázky (B01: vysvětli kód, napiš `variance`, tutor neřeší; B02: tolerance, vysvětli chybu) mají formát §4.4, krátké
  prompty pro Auto, nezávislou kontrolu funkční pro libovolnou odpověď (tutor: pozorování, podle osnovy) a zálohu
  označenou `solution-note` k nahrazení v testovacím kole. Agent `tutor` odkazovaný správně
  (`.github/agents/tutor.agent.md`, totožný se `student_template/`; `tools: ['read','search']`).
- Údaje o Copilot Free v B01 §4 odpovídají `docs/nastaveni_AI.md` a `_rework/06_copilot_free.md`
  (Auto, kredity, 2 000 doplnění, reset 1. dne 00:00 UTC, opt-out tréninku a *Evaluation models*, hover = model + cena).
- Kredity: B01 studenti ≈ 3–6 (kontrola 1–3, úloha 5 1–2, úloha 7 1), B02 ≈ 3; obojí ≤ 15.

## Časový plán (po opravách)

Heuristika auditu (`0,5·slova/130 + 0,8·kód + 2·boxy + ✏️`) a realistický odhad (markdown sekce B01 §2/§4 vykládá
vyučující, ukázky 💬 ≈ 4 min, krokování debuggeru ≈ 4 min – heuristika je podceňuje).

| B01 | plán | heuristika | realisticky |
|---|---|---|---|
| §1 Git za 20 minut | 5–25 (20) | 34,5* | 20 |
| §2 Jak kurz funguje | 25–40 (15) | 2,4 | 12–15 |
| §3 AI a ověřování (2 × 💬) | 40–55 (15) | 11,2 | 15 |
| §4 Copilot Free (💬 tutor) | 65–80 (15) | 2,4 | 15 |
| §5 První Python + §6 + Shrnutí | 80–110 (30) | 33,2 | 28–30 |
| **celkem** | 95 | 85,0 | ≈ 92 |

\* heuristika v §1 počítá 20 min cvičení i buňky zrcadla, které jsou jeho součástí.

| B02 | plán | heuristika před → po | realisticky |
|---|---|---|---|
| §1 Jména, objekty, kontejnery | 5–30 (25) | 29,6 → 27,6 | 27 |
| §2 Čísla a float (💬) | 30–55 (25) | 28,7 → 26,7 | 27 |
| §3 Řízení toku a funkce | 65–85 (20) | 22,2 → 16,4 | 18 |
| §4 Traceback a debugger (💬) + Shrnutí | 85–105 (20) | 21,4 → 17,3 | 21 |
| **celkem** | 95 | 103,4 → 89,4 | ≈ 93 |

Část A B02 (§1–§2) vychází na ≈ 54 min z 50; část B má rezervu ≈ 6 min. Jádro úloh: `01_ukoly` 45 min (10 + 10 + 8 + 7 + 10),
`02_ukoly` 46 min (10 + 5 + 8 + 8 + 8 + 7); nová úloha 11 je v Navíc (≈ 6 min doma).

## Ponecháno záměrně
- `exec` u `IndentationError` v B01 §5.2: syntakticky chybná buňka by shodila `ruff check` (notebooky se lintují);
  cena je jeden rámec IPythonu navíc v tracebacku, text na něj upozorní.
- Ukázka „tutor neřeší“ nemá kontrolní buňku (chování, podle osnovy); poznámka pro vyučujícího říká, co dělat, když tutor kód napíše.
- Úloha 7 v `01_ukoly` (Navíc) používá NumPy před blokem 5 – podle osnovy (ověření tvrzení o NumPy 2), jen jako kontrola atributu.
- Box ⚠️ Záměrná chyba v `02_ukoly` úloha 6 (jediný v souboru, student pracuje sám).
- Druhý box 🧮 v B02 §2 (konečná síť floatů) – osnova ho výslovně chce; na něj navazuje vysvětlení AI pasti.
- Vysvětlení v `<details>` u nové úlohy 11 je viditelné i ve veřejné kopii (stejný vzor jako u ostatních úloh).

## Pro jiné rozsahy
- `tools/strip_solutions.py`: v buňkách `%%bash` (úlohy 2, 3, 8 v `01_ukoly`) nahrazuje řešení pythonovským `...  # TODO: doplň`;
  v bashi to vypíše `...: command not found`. Neškodí (student řádek přepíše), ale pro `%%bash` by bylo čistší `# TODO: doplň`.

## Rozhodnutí pro vyučujícího
- **Verze gitu v učebně:** cvičení počítá s `git init -b main` (git ≥ 2.28) a `git switch`/`restore` (≥ 2.23). Před semestrem
  ověř `git --version` na počítačích v učebně; jinak platí řádky v poznámce pro vyučujícího (`git checkout`, `git branch -m master main`).
- Zálohy všech pěti ukázek 💬 jsou připravené, ne zachycené; nahradit v lednovém testování (poznámky `solution-note` zůstávají).
