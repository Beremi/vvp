#!/usr/bin/env python3
"""Spustí notebooky odshora dolů a ověří, že proběhnou bez chyby.

Použití (z kořene repozitáře)::

    uv run python tools/run_notebooks.py Week_03                 # všechny notebooky v týdnu
    uv run python tools/run_notebooks.py Week_03/03a_*.ipynb     # vybrané notebooky
    uv run python tools/run_notebooks.py _solutions/Week_03 --save-executed tmp/executed
    uv run python tools/run_notebooks.py Week_* --check-clean -j 2

Pravidla (konvence kurzu, §7.6):

- každý notebook běží v čerstvém jádře s pracovním adresářem = složka notebooku,
- buňky s tagem ``skip-execution`` se nespouštějí,
- buňky s tagem ``raises-exception`` *musí* skončit výjimkou (jinak je to chyba:
  záměrná chyba z výkladu „zmizela“); ``--lenient-raises`` tuto kontrolu vypne,
- jakákoli jiná výjimka znamená selhání notebooku,
- ``needs-solution`` se v master verzi spouští normálně (ve veřejné verzi ho
  ``strip_solutions.py`` změní na ``skip-execution``).

Engine je stejný jako u ``pytest --nbmake`` (nbclient). ``nbmake`` tagy
``raises-exception`` i ``skip-execution`` respektuje také, ale nekontroluje, že
buňka s ``raises-exception`` opravdu selže, a ``pytest`` při spuštění na
adresáři sbírá i ``test_*.py`` (např. testy ke kostrám DU, které ve veřejné
verzi selhávají). Proto kurz používá tento skript.

Návratový kód: 0 = všechny notebooky prošly, 1 = některý selhal, 2 = chybné použití.
"""

from __future__ import annotations

import argparse
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

TAG_SKIP = "skip-execution"
TAG_RAISES = "raises-exception"
EXPECTED_METADATA = {
    "kernelspec": {"name": "python3", "display_name": "Python (vvp .venv)", "language": "python"},
    "language_info": {"name": "python"},
}
# při procházení adresářů se tyto složky přeskakují (explicitně zadanou cestu lze spustit vždy)
SKIP_DIRS = {".ipynb_checkpoints", "tmp", ".venv", "_solutions", "student_template", "__pycache__"}


@dataclass
class Result:
    """Výsledek běhu jednoho notebooku."""

    path: str
    ok: bool
    seconds: float = 0.0
    problems: list[str] = field(default_factory=list)


def collect(paths: list[str]) -> list[Path]:
    """Najde notebooky v zadaných souborech/adresářích (deterministické pořadí, bez duplicit)."""
    found: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_file():
            if p.suffix != ".ipynb":
                raise SystemExit(f"CHYBA: {p} není notebook (.ipynb).")
            found.append(p)
        elif p.is_dir():
            for nb in sorted(p.rglob("*.ipynb")):
                rel_parts = nb.relative_to(p).parts[:-1]
                if any(part in SKIP_DIRS or part.startswith(".") for part in rel_parts):
                    continue
                found.append(nb)
        else:
            raise SystemExit(f"CHYBA: cesta {p} neexistuje.")
    unique: dict[Path, Path] = {}
    for nb in found:
        unique.setdefault(nb.resolve(), nb)
    return list(unique.values())


def _display(path: Path) -> str:
    try:
        return path.resolve().relative_to(Path.cwd()).as_posix()
    except ValueError:
        return str(path)


def check_clean(nb) -> list[str]:
    """Kontrola uloženého notebooku podle §7.5/§7.7: bez výstupů, správná metadata, id buněk."""
    problems = []
    if (nb.nbformat, nb.nbformat_minor) != (4, 5):
        problems.append(f"nbformat je {nb.nbformat}.{nb.nbformat_minor}, očekávám 4.5")
    if dict(nb.metadata) != EXPECTED_METADATA:
        problems.append(
            "metadata notebooku nejsou podle konvence (§7.7); "
            f"očekávám {EXPECTED_METADATA}, jsou {dict(nb.metadata)}"
        )
    for i, cell in enumerate(nb.cells, start=1):
        if not cell.get("id"):
            problems.append(f"buňka č. {i} nemá id")
        if cell.cell_type == "code":
            if cell.get("outputs"):
                problems.append(f"buňka č. {i} má uložené výstupy (spusť nbstripout --keep-id)")
            if cell.get("execution_count") is not None:
                problems.append(f"buňka č. {i} má execution_count")
    return problems


def _cell_source_head(cell, lines: int = 3) -> str:
    src = cell.source.splitlines()
    head = "\n".join("      | " + line for line in src[:lines])
    return head + ("\n      | ..." if len(src) > lines else "")


def _error_summary(cell) -> str:
    for out in cell.get("outputs", []):
        if out.get("output_type") == "error":
            return f"{out.get('ename')}: {out.get('evalue')}"
    return "?"


def run_notebook(
    path_str: str,
    timeout: int,
    kernel: str | None,
    strict_raises: bool,
    clean: bool,
    save_dir: str | None,
) -> Result:
    """Spustí jeden notebook a vrátí výsledek (volá se i v podprocesu)."""
    import nbformat
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError, CellTimeoutError, DeadKernelError

    path = Path(path_str)
    name = _display(path)
    result = Result(path=name, ok=True)
    try:
        nb = nbformat.read(path, as_version=4)
    except Exception as exc:  # noqa: BLE001 - neplatný soubor hlásíme jako selhání
        return Result(name, False, 0.0, [f"nelze načíst notebook: {exc}"])

    if clean:
        result.problems.extend(f"[čistota] {p}" for p in check_clean(nb))

    for cell in nb.cells:
        if cell.cell_type == "code":
            cell.outputs = []
            cell.execution_count = None

    client = NotebookClient(
        nb,
        timeout=timeout,
        kernel_name=kernel or nb.metadata.get("kernelspec", {}).get("name", "python3"),
        allow_errors=False,
        skip_cells_with_tag=TAG_SKIP,
        resources={"metadata": {"path": str(path.parent.resolve())}},
    )
    t0 = time.perf_counter()
    try:
        client.execute()
    except CellTimeoutError:
        result.problems.append(f"překročen časový limit {timeout} s na buňku")
    except DeadKernelError as exc:
        result.problems.append(f"jádro spadlo: {exc}")
    except CellExecutionError:
        for i, cell in enumerate(nb.cells, start=1):
            tags = cell.get("metadata", {}).get("tags", [])
            if cell.cell_type == "code" and TAG_RAISES not in tags:
                if any(o.get("output_type") == "error" for o in cell.get("outputs", [])):
                    result.problems.append(
                        f"buňka č. {i} skončila chybou {_error_summary(cell)}\n"
                        + _cell_source_head(cell)
                    )
                    break
        else:
            result.problems.append("buňka skončila chybou (podrobnosti nejsou k dispozici)")
    except Exception as exc:  # noqa: BLE001 - např. neznámé jádro
        result.problems.append(f"{type(exc).__name__}: {exc}")
    result.seconds = time.perf_counter() - t0

    executed_ok = not any(not p.startswith("[čistota]") for p in result.problems)
    if strict_raises and executed_ok:
        for i, cell in enumerate(nb.cells, start=1):
            tags = cell.get("metadata", {}).get("tags", [])
            if cell.cell_type != "code" or TAG_RAISES not in tags or TAG_SKIP in tags:
                continue
            if not any(o.get("output_type") == "error" for o in cell.get("outputs", [])):
                result.problems.append(
                    f"buňka č. {i} má tag {TAG_RAISES}, ale neskončila výjimkou\n"
                    + _cell_source_head(cell)
                )

    if save_dir:
        target = Path(save_dir) / Path(name.lstrip("/"))
        if target.suffix != ".ipynb":
            target = target.with_suffix(".ipynb")
        target.parent.mkdir(parents=True, exist_ok=True)
        nbformat.write(nb, target)

    result.ok = not result.problems
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Spustí notebooky (nbclient) s respektováním tagů skip-execution a "
        "raises-exception.",
    )
    parser.add_argument("paths", nargs="+", help="notebooky nebo adresáře (prochází se rekurzivně)")
    parser.add_argument(
        "--timeout", type=int, default=600, help="časový limit na jednu buňku v s (výchozí 600)"
    )
    parser.add_argument(
        "--kernel",
        default="python3",
        help="jméno jádra (výchozí python3 = Python, kterým je skript spuštěn; "
        "prázdný řetězec = podle metadat notebooku)",
    )
    parser.add_argument(
        "--lenient-raises",
        action="store_true",
        help=f"nevyžadovat, aby buňky s tagem {TAG_RAISES} opravdu skončily výjimkou",
    )
    parser.add_argument(
        "--check-clean",
        action="store_true",
        help="navíc kontrolovat uložený notebook: bez výstupů, metadata podle §7.7, nbformat 4.5",
    )
    parser.add_argument(
        "--save-executed",
        metavar="DIR",
        help="uložit spuštěné notebooky (s výstupy) do DIR pro prohlédnutí",
    )
    parser.add_argument(
        "--max-seconds",
        type=float,
        default=None,
        help="selhat, pokud běh notebooku trvá déle (rozpočet z §7.5)",
    )
    parser.add_argument(
        "-j", "--jobs", type=int, default=1, help="počet notebooků spouštěných paralelně"
    )
    parser.add_argument("-x", "--exitfirst", action="store_true", help="skončit po prvním selhání")
    args = parser.parse_args(argv)

    notebooks = collect(args.paths)
    if not notebooks:
        print("Nenalezen žádný notebook.", file=sys.stderr)
        return 2

    os.environ.setdefault("PYDEVD_DISABLE_FILE_VALIDATION", "1")
    task_args = (
        args.timeout,
        args.kernel or None,
        not args.lenient_raises,
        args.check_clean,
        args.save_executed,
    )

    results: list[Result] = []

    def report(res: Result) -> None:
        if res.ok and args.max_seconds is not None and res.seconds > args.max_seconds:
            res.ok = False
            res.problems.append(
                f"běh trval {res.seconds:.1f} s, rozpočet je {args.max_seconds:g} s"
            )
        status = "OK  " if res.ok else "FAIL"
        print(f"{status} {res.path}  ({res.seconds:.1f} s)", flush=True)
        for problem in res.problems:
            print(f"     - {problem}", flush=True)
        results.append(res)

    if args.jobs > 1 and len(notebooks) > 1:
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            futures = [pool.submit(run_notebook, str(nb), *task_args) for nb in notebooks]
            for fut in futures:
                report(fut.result())
                if args.exitfirst and not results[-1].ok:
                    for other in futures:
                        other.cancel()
                    break
    else:
        for nb in notebooks:
            report(run_notebook(str(nb), *task_args))
            if args.exitfirst and not results[-1].ok:
                break

    failed = [r for r in results if not r.ok]
    total = sum(r.seconds for r in results)
    print(
        f"\n{len(results) - len(failed)} prošlo, {len(failed)} selhalo "
        f"(z {len(notebooks)} notebooků, celkem {total:.1f} s)."
    )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
