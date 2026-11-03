# Review W01–W02 (Phase 4)

Scope: `Week_01/`, `Week_02/`, `_solutions/Week_01/`, `_solutions/Week_02/`.
Every number quoted in prose was checked against the executed notebooks in Python 3.14.7 / NumPy 2.5.4: variance demo, float facts, Heron errors, midpoint errors, cancellation table, Horner errors, savings years, exception messages. Python ≥ 3.12 compensated `sum` (`sum([0.1]*10) == 1.0`) and the 3.14 messages (`cannot use 'tuple' as a dict key (unhashable type: 'list')`, `expected a nonnegative input, got -6.5625`, IndentationError text) all match what the notebooks say.

## Opraveno

### Consistency with shared docs (`docs/nastaveni_AI.md`, `docs/pravidla_AI.md`, README, student_template)
- **01a §3.1 + §3.2 rule 1**: the two passages contradicted each other: one said "task without badge → week mode", the other said "default 🧑‍🏫". Both now say that a task without its own badge takes the notebook's badge (= week mode), and rule 1 also says that 🔮 items are always 🚫. The underlying conflict between the curriculum and the shared docs is listed below under "Pro jiné rozsahy".
- **01a §5**: completions were described as "vypnuté výchozím nastavením v repozitáři kurzu". They are now described as in `nastaveni_AI.md` §6: off in **both** repos via `.vscode/settings.json` `editor.inlineSuggest.enabled: false`, switched to `true` from W7, and the status-bar icon is only a temporary toggle. Also added Gemini's "Guided Learning" to the list of chat tutors, and the Codespaces quota now says "ověření studenti" (verified students).
- **01a §7**: the old text said the status-bar icon can turn completions on, but the workspace setting overrides it. That claim is gone; the icon now shows the remaining allowance. The chat modes now match docs §7: Ask (🧑‍🏫), Plan (if available), Agent (later weeks). The text also says the switcher is at the bottom of the chat panel.
- Terminology: "našeptávání" was replaced by "doplňování kódu" everywhere in W01 (01a table and bullets, 01c badge, lab checklist). This is the term used in the docs, the README and W02–W13; the term "našeptávání" no longer appears anywhere in the course.
- **01_cviceni 1.2**: the checklist is now the 9-item checklist from `nastaveni_AI.md`. The doc explicitly says to "zkopíruj si do cvičení 01, úkol 1.2"; before this, the notebook had a different 6-item list.
- **01_cviceni 1.1**: added a direct template URL `https://github.com/Beremi/vvp-DU-template` (as in `odevzdavani.md`). "Odevzdej podle pokynů vyučujícího" became "zapiš do formuláře v LMS", as in the template README and `odevzdavani.md`.
- **01_cviceni 2.7**: added step 4 (replace `<tvuj-login>` in the README badge), as in the template README step 5 and `odevzdavani.md` step 6.
- **01a env cell and 01_cviceni 1.3**: the "uv not found" message pointed to `docs/nastaveni_AI.md`, which says nothing about installing uv. It now says that uv is preinstalled in Codespaces and in the Dev Container.

### Correctness and technical accuracy
- **01a §7 and 01c §4**: the format-shortcut table said "Linux, Codespaces v prohlížeči → Ctrl+Shift+I". VS Code for the Web uses the keybindings of the client OS, and in Chrome or Firefox on Linux/Windows `Ctrl+Shift+I` opens the browser's DevTools. The table row now just says "Linux". Added a note that the shortcut follows the client OS, with the right-click → *Format Cell* / command palette as fallback.
- **01c §5**: the quoted pytest failure summary showed the second line as `… - assert ...`. Real pytest prints no message for that line (reproduced), so the quote now matches. Also added which folder to run `pytest` from in the terminal (`Week_01`, or `kurz/Week_01` in the student's Codespace).
- **01b §6**: "U nové větve … `git push -u origin main`". The example is now a branch placeholder (`jmeno-vetve`).
- **01b §1**: "V roce 2027 přibyl ještě jeden důvod" → "Dnes …". The text is read in LS 2026/27, so the year was confusing.
- **01a §4 🧮 box**: a forward reference used the "(→ 02b)" arrow format, which the conventions reserve for earlier material. It is now phrased "V 02b uvidíme …" (§7.8).
- **02a 🪤 explanation**: it claimed that calling `normalize` again "dělí znovu už normalizovaná data". Dividing data that already sum to 1 changes nothing, so the explanation was misleading. The real consequence is now stated instead: `sum(counts)` gives 1.0 instead of 10.
- **02c 🧮 box**: Heron error list "9e-2, 2e-3, 2e-6, 2e-12, …" now says these are rounded and that the next value is 2e-16 (checked against the printed table).
- **02d §3**: `%debug` debugs the *last* exception. After Run All that is the `triangle_area` error, not the `mean_speed` one the text describes. Added that note and "spusť hned po pádu".
- **02_cviceni 5 (Horner)**: "přesná hodnota je 10⁻⁴⁰" was wrong, because `x = 1.01` is not exact in binary; the oracle gives 1.0000000000000177e-40. Changed to "≈ 10⁻⁴⁰" with the reason. The condition number was "≈ 2²⁰/10⁻⁴⁰" and is now "= 2,01²⁰/10⁻⁴⁰ ≈ 10⁴⁶", since Σ|c_k x^k| = 2.01²⁰ ≈ 1.16·10⁶.

### Conventions and structure
- **Lab task badges** (W01 and W02 masters, public versions regenerated):
  - Badges were inconsistent: some tasks used "(🚫)", the section headings of 2.x/3.x carried the badge, and some tasks had no badge. Every task now carries its own inline badge in the course-wide format `### 1.1 ⭐ Název 🚫` (used by W03–W13), and the badges were removed from section headings.
  - W01 §5 now has a proper task heading `### 5.1 ➕ … 🚫`, and W02 §5 has `### 5.1 🏆 … 🚫`.
- **02_cviceni**: the 4.2 explanation and the 4.3 task statement shared one markdown cell. 4.3 now has its own cell (new id `w02l-046b`).
- **01c**: `## Shrnutí` was inside the NumPy-teaser cell. It is now a separate cell (new id `w01c-035b`), per the §7.1 template.
- **Předpoklady lines** in 01b, 01c, 02a, 02b, 02c and 02d now use the `(→ 01a §7)` reference format, and each target section was checked.
- 02d: "sám/sama" → "sám(a)" so the W01–W02 notebooks use one form internally.
- 01_cviceni 1.3: reformatted one `print(...)` so that `ruff format --check` passes.

### Workload
- **02_cviceni 2.3 Spoření**: changed from ⭐ to ➕. The ⭐ load was about 95 min (1.1 has 12 predictions, plus three debugger tasks); it is now about 85 min. See "Rozhodnutí pro vyučujícího".

## Ponecháno záměrně
- The W01 lab task order differs from the outline: the repo/Codespace is 1.1, the env check is 1.3, and the outline's 2.7 is now 1.1 + 2.7. This is a sensible deviation, because students should copy the lab into `cviceni/` first.
- 02_cviceni 1.1 has 12 predictions instead of the outline's 8. These are exactly the outline's items, with the `2**53` pair split in two.
- 01b uses `/tmp/git-demo` instead of `Week_01/tmp/`. The outline asks for this, and it keeps the demo repo outside the course repo.
- 02b `-2**2  # fmt: skip` and 02a `(1)  # fmt: skip`: verified that ruff format really would rewrite them (`-(2**2)`, `1`), so the comments are justified.
- The 02c heron loop claim (`abs(x*x - a) > 1e-12` never ends for `a = 2e10`) was verified: the residual sticks at 3.8e-6.
- 02_cviceni 3.3 solution note ("sum == fsum == n*0.1") was verified for n = 10, 100, 10⁶.
- W01–W02 use "(a)" gender forms; course-wide the "/a" form is more common (57 vs 33). This is a course-wide style choice for the teacher, so W01–W02 were left as they are.
- 01a "vysvětlovatel" is an unusual but understandable word, so it was kept.

## Pro jiné rozsahy
- **`docs/pravidla_AI.md` §1 and `README.md` "Pravidla AI"** say "Není-li režim uveden, platí 🧑‍🏫". Curriculum §1.3 (binding) says "Default when a task has no badge: the week's mode". For W7+ this matters: an unbadged task in a 🤝 notebook. 01a now follows the curriculum, i.e. the notebook's badge applies. Suggestion: change both docs to "platí režim notebooku (týdne); úlohy 🔮 jsou vždy 🚫".
- **Week_03/DU1/zadani.ipynb**: it tells students to run `python -m pytest -q` in `DU1/`, while `docs/odevzdavani.md` §2.4 says `uv run pytest DU1` from the repo root. Both work, because DU1 has a `conftest.py`, but one form would be cleaner.

## Rozhodnutí pro vyučujícího
- **Lab 02 ⭐ load** is still about 85 min for beginners, even after moving 2.3 to ➕; the target is 60–70 min. If needed, the next candidate to move is 3.1 (strojové epsilon) or 4.1.3 (logpoint). The 12-item 1.1 is checkpoint training and should stay ⭐.
- **Lab 01 1.2 (accounts)** can take much longer than planned if GitHub Education verification stalls; `nastaveni_AI.md` mentions a 2026 registration pause. The lab already says to finish it at home.
- Whether the course should say "výchozí režim = režim týdne" or "výchozí = 🧑‍🏫" (see "Pro jiné rozsahy"). This needs one decision, then the docs need syncing.

## Verification (all pass)
- `tools/run_notebooks.py Week_01 Week_02 _solutions/Week_01 _solutions/Week_02 --check-clean`: 11/11 OK (12 s total).
- `tools/strip_solutions.py _solutions/Week_0{1,2} --out Week_0{1,2} --check`: OK.
- `ruff check` and `ruff format --check` on all four dirs: clean.
- `pytest Week_01 Week_02` (example tests + `tests_01`): 2 passed, 1 skipped (`prvni.py` absent: intended `importorskip`). There are no DUs in W01–W02.
