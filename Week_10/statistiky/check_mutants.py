"""Mutační test pro modul statistiky.

Skript zkopíruje modul a testy do dočasné složky a:

1. spustí testy na modulu, který považuješ za správný (výchozí ``statistiky.py``)
   – testy musí projít, jinak nemá smysl mutanty zkoušet;
2. postupně nahradí modul každým mutantem ze složky ``mutants/`` a spustí testy znovu.
   Mutant je „zabitý“, když aspoň jeden test selže.

Použití (ze složky ``statistiky/``)::

    python check_mutants.py
    python check_mutants.py --tests tests/test_statistiky.py --module statistiky.py
    python check_mutants.py --baseline-only     # jen krok 1

Návratový kód: 0 = testy prošly a všichni mutanti zabiti, 1 = jinak.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODULE_NAME = "statistiky.py"


def run_pytest(workdir: Path) -> tuple[int, str]:
    """Spustí pytest v `workdir` a vrátí (návratový kód, výstup)."""
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", "tests"],
        cwd=workdir,
        capture_output=True,
        text=True,
        timeout=120,
    )
    return proc.returncode, proc.stdout + proc.stderr


def count_passed(output: str) -> int:
    """Počet prošlých testů ze souhrnného řádku pytestu."""
    match = re.search(r"(\d+) passed", output)
    return int(match.group(1)) if match else 0


def prepare(workdir: Path, tests: Path, module: Path) -> None:
    """Zkopíruje testy a modul do `workdir` a izoluje ho od konfigurace repozitáře."""
    (workdir / "tests").mkdir()
    test_files = sorted(tests.glob("test_*.py")) if tests.is_dir() else [tests]
    for test_file in test_files:
        name = test_file.name if test_file.name.startswith("test_") else f"test_{test_file.name}"
        shutil.copy(test_file, workdir / "tests" / name)
    conftest = tests / "conftest.py" if tests.is_dir() else tests.parent / "conftest.py"
    if conftest.exists():
        shutil.copy(conftest, workdir / "tests" / "conftest.py")
    shutil.copy(module, workdir / MODULE_NAME)
    # vlastní pytest.ini: pytest pak nehledá konfiguraci výš v repozitáři
    (workdir / "pytest.ini").write_text("[pytest]\npythonpath = .\n", encoding="utf-8")


def first_doc_line(path: Path, prefix: str) -> str:
    """Řádek docstringu mutanta začínající `prefix` (nápověda), nebo prázdný řetězec."""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith(prefix):
            return line
    return ""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Mutační test pro modul statistiky.")
    parser.add_argument("--tests", type=Path, default=HERE / "tests", help="soubor nebo složka")
    parser.add_argument("--module", type=Path, default=HERE / MODULE_NAME)
    parser.add_argument("--mutants", type=Path, default=HERE / "mutants")
    parser.add_argument("--baseline-only", action="store_true", help="jen testy na modulu")
    args = parser.parse_args(argv)

    with tempfile.TemporaryDirectory(prefix="mutanti_") as tmp:
        workdir = Path(tmp)
        prepare(workdir, args.tests, args.module)

        code, output = run_pytest(workdir)
        passed = count_passed(output)
        if code != 0 or passed == 0:
            print(output[-2000:])
            print(f"❌ Testy na {args.module.name} neprošly (nebo žádné nejsou).")
            print("   Nejdřív oprav modul (nebo test, pokud odporuje README.md).")
            return 1
        print(f"✅ Testy na {args.module.name}: {passed} prošlo.")
        if args.baseline_only:
            return 0

        mutants = sorted(args.mutants.glob("*.py"))
        killed = 0
        for mutant in mutants:
            shutil.copy(mutant, workdir / MODULE_NAME)
            code, _ = run_pytest(workdir)
            if code != 0:
                killed += 1
                print(f"   {mutant.stem}: zabit ✅")
            else:
                hint = first_doc_line(mutant, "Nápověda")
                print(f"   {mutant.stem}: přežil ❌  {hint}")
        print(f"{killed}/{len(mutants)} mutantů zabito")
        return 0 if killed == len(mutants) else 1


if __name__ == "__main__":
    raise SystemExit(main())
