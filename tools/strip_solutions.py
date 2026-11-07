#!/usr/bin/env python3
"""Generuje veřejné verze notebooků a modulů z master verzí s řešením.

Použití::

    uv run python tools/strip_solutions.py _solutions/Week_03 --out Week_03
    uv run python tools/strip_solutions.py _solutions/Week_03 --out Week_03 --check

Skript projde adresář s master verzemi rekurzivně a do ``--out`` zapíše
veřejné verze se stejnými relativními cestami:

``*.ipynb``
    - v kódových buňkách nahradí blok mezi řádky ``# --- ŘEŠENÍ ---`` a
      ``# --- KONEC ŘEŠENÍ ---`` (včetně značek) řádkem ``...  # TODO: doplň``
      se stejným odsazením jako počáteční značka,
    - odstraní buňky s tagem ``solution-note`` (poznámky pro vyučujícího),
    - přejmenuje tag ``needs-solution`` na ``skip-execution``,
    - smaže výstupy a ``execution_count``, z metadat buněk ponechá jen
      ``tags``, ``editable``, ``deletable``, ``jupyter``, ``slideshow``, ``vscode``,
    - metadata notebooku nastaví přesně podle konvence kurzu (kernel
      ``python3`` / "Python (vvp .venv)", ``language_info = {"name": "python"}``),
    - zapíše nbformat 4.5 s id buněk (existující id zachová, chybějící nebo
      neplatná doplní deterministicky).

``*.py``
    blok mezi značkami nahradí řádkem ``raise NotImplementedError("TODO")``
    se stejným odsazením jako počáteční značka.

Soubory v adresáři ``hidden_tests`` (na libovolné úrovni) a soubory, jejichž
jméno začíná ``reseni_``, se nekopírují. Nekopírují se ani dočasné/generované
soubory (``__pycache__``, ``.ipynb_checkpoints``, ``tmp/``, ``*.pyc``, ``*.so``,
``*.o``, ...). Ostatní soubory (data, ``.md``, ``.c``, ``.h``, ``.csv``,
``.wav``, testy) se kopírují beze změny.

Výstup je deterministický: opakované spuštění dá bajtově stejné soubory
(soubory se stejným obsahem se nepřepisují). Soubory v ``--out``, které
nemají předlohu v master adresáři (např. přednáškové notebooky), se nemažou.

S přepínačem ``--check`` se nic nezapisuje; skript skončí s kódem 1, pokud by
se některý výstupní soubor změnil nebo chybí (vhodné pro CI).

Návratové kódy: 0 = v pořádku, 1 = ``--check`` našel rozdíly,
2 = chyba (např. neuzavřený blok řešení).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import nbformat

START_MARKER = "# --- ŘEŠENÍ ---"
END_MARKER = "# --- KONEC ŘEŠENÍ ---"
NB_PLACEHOLDER = "...  # TODO: doplň"
SHELL_PLACEHOLDER = "# TODO: doplň"
SHELL_MAGICS = ("%%bash", "%%sh")
PY_PLACEHOLDER = 'raise NotImplementedError("TODO")'

TAG_SOLUTION_NOTE = "solution-note"
TAG_NEEDS_SOLUTION = "needs-solution"
TAG_SKIP_EXECUTION = "skip-execution"

NOTEBOOK_METADATA = {
    "kernelspec": {
        "name": "python3",
        "display_name": "Python (vvp .venv)",
        "language": "python",
    },
    "language_info": {"name": "python"},
}
KEPT_CELL_METADATA = ("tags", "editable", "deletable", "jupyter", "slideshow", "vscode")

HIDDEN_DIR = "hidden_tests"
HIDDEN_PREFIX = "reseni_"
IGNORED_DIRS = {
    "__pycache__",
    ".ipynb_checkpoints",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
    ".hypothesis",
    "tmp",
    "build",
}
IGNORED_SUFFIXES = {".pyc", ".pyo", ".so", ".pyd", ".o", ".prof", ".lprof"}
IGNORED_NAMES = {".DS_Store"}

CELL_ID_RE = re.compile(r"^[a-zA-Z0-9_-]{1,64}$")


class StripError(Exception):
    """Chyba ve zdrojovém souboru (např. neuzavřený blok řešení)."""


# ------------------------------------------------------------------ značky řešení


def _marker(line: str) -> str | None:
    """Vrátí ``"start"``/``"end"``, pokud je řádek značkou řešení, jinak None."""
    stripped = line.strip()
    if stripped == START_MARKER:
        return "start"
    if stripped == END_MARKER:
        return "end"
    return None


def strip_marked_blocks(text: str, placeholder: str, where: str) -> str:
    """Nahradí bloky ``# --- ŘEŠENÍ ---`` … ``# --- KONEC ŘEŠENÍ ---`` zástupným řádkem.

    Parameters
    ----------
    text : str
        Zdrojový kód.
    placeholder : str
        Řádek, který nahradí celý blok (odsadí se jako počáteční značka).
    where : str
        Popis místa pro chybové hlášky (soubor, buňka).

    Returns
    -------
    str
        Kód bez řešení. Konce řádků se zachovávají.

    Raises
    ------
    StripError
        Pokud je blok neuzavřený, vnořený nebo koncová značka nemá začátek.
    """
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    inside = False
    start_lineno = 0
    for lineno, line in enumerate(lines, start=1):
        kind = _marker(line)
        if kind == "start":
            if inside:
                raise StripError(
                    f"{where}: vnořená značka {START_MARKER!r} na řádku {lineno} "
                    f"(blok otevřený na řádku {start_lineno} není uzavřený)."
                )
            inside = True
            start_lineno = lineno
            indent = line[: len(line) - len(line.lstrip())]
            body = line.rstrip("\r\n")
            newline = line[len(body) :]
            out.append(f"{indent}{placeholder}{newline}")
        elif kind == "end":
            if not inside:
                raise StripError(
                    f"{where}: značka {END_MARKER!r} na řádku {lineno} bez počáteční značky."
                )
            inside = False
            # Koncová značka na posledním řádku bez konce řádku → ani zástupný řádek
            # nemá končit novým řádkem (jinak by ruff format hlásil změnu).
            if not line.endswith(("\n", "\r")) and out:
                out[-1] = out[-1].rstrip("\r\n")
        elif not inside:
            out.append(line)
    if inside:
        raise StripError(
            f"{where}: blok řešení otevřený na řádku {start_lineno} není uzavřený "
            f"značkou {END_MARKER!r}."
        )
    return "".join(out)


# ------------------------------------------------------------------ notebooky


def _source_text(source) -> str:
    return "".join(source) if isinstance(source, list) else str(source)


def _retag(tags: list[str]) -> list[str]:
    """``needs-solution`` -> ``skip-execution``, bez duplicit, pořadí zachováno."""
    result: list[str] = []
    for tag in tags:
        new = TAG_SKIP_EXECUTION if tag == TAG_NEEDS_SOLUTION else tag
        if new not in result:
            result.append(new)
    return result


def _clean_cell_metadata(meta: dict) -> dict:
    cleaned = {key: meta[key] for key in KEPT_CELL_METADATA if key in meta}
    if "tags" in cleaned:
        tags = _retag(list(cleaned["tags"]))
        if tags:
            cleaned["tags"] = tags
        else:
            del cleaned["tags"]
    return cleaned


def _deterministic_id(rel_path: str, index: int, used: set[str]) -> str:
    salt = 0
    while True:
        digest = hashlib.sha1(f"{rel_path}:{index}:{salt}".encode()).hexdigest()[:8]
        if digest not in used:
            return digest
        salt += 1


def strip_notebook(raw: str, rel_path: str) -> str:
    """Vytvoří veřejnou verzi notebooku (vstup i výstup jako JSON text).

    Parameters
    ----------
    raw : str
        Obsah master notebooku (JSON).
    rel_path : str
        Relativní cesta notebooku (pro chybové hlášky a deterministická id).

    Returns
    -------
    str
        Obsah veřejného notebooku ve formátu nbformat 4.5.

    Raises
    ------
    StripError
        Při chybných značkách řešení nebo neplatném notebooku.
    """
    try:
        nb = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise StripError(f"{rel_path}: neplatný JSON notebooku ({exc}).") from exc
    if nb.get("nbformat") != 4:
        raise StripError(f"{rel_path}: podporován je jen nbformat 4 (je {nb.get('nbformat')}).")

    cells_out = []
    used_ids: set[str] = set()
    for index, cell in enumerate(nb.get("cells", [])):
        cell_type = cell.get("cell_type")
        meta = cell.get("metadata", {}) or {}
        tags = list(meta.get("tags", []) or [])
        if TAG_SOLUTION_NOTE in tags:
            continue

        source = _source_text(cell.get("source", ""))
        where = f"{rel_path}, buňka č. {index + 1}"
        if cell_type == "code":
            # v shellových buňkách (%%bash, %%sh) by `...` byl neznámý příkaz → jen komentář
            placeholder = (
                SHELL_PLACEHOLDER if source.lstrip().startswith(SHELL_MAGICS) else NB_PLACEHOLDER
            )
            source = strip_marked_blocks(source, placeholder, where)
        elif any(_marker(line) for line in source.splitlines()):
            print(
                f"VAROVÁNÍ: {where} ({cell_type}) obsahuje značku řešení, "
                "ale značky se zpracovávají jen v kódových buňkách.",
                file=sys.stderr,
            )

        new_cell: dict = {"cell_type": cell_type, "metadata": _clean_cell_metadata(meta)}
        cell_id = cell.get("id")
        if not (isinstance(cell_id, str) and CELL_ID_RE.match(cell_id)) or cell_id in used_ids:
            cell_id = _deterministic_id(rel_path, index, used_ids)
        used_ids.add(cell_id)
        new_cell["id"] = cell_id
        new_cell["source"] = source
        if cell_type == "code":
            new_cell["execution_count"] = None
            new_cell["outputs"] = []
        elif "attachments" in cell and cell_type in ("markdown", "raw"):
            new_cell["attachments"] = cell["attachments"]
        cells_out.append(new_cell)

    public = {
        "cells": cells_out,
        "metadata": json.loads(json.dumps(NOTEBOOK_METADATA)),
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    node = nbformat.from_dict(public)
    try:
        nbformat.validate(node)
    except nbformat.ValidationError as exc:
        raise StripError(f"{rel_path}: výsledný notebook není platný: {exc.message}") from exc
    text = nbformat.writes(node, version=4)
    # stejně jako nbformat.write() a nbstripout: soubor končí znakem nového řádku
    return text if text.endswith("\n") else text + "\n"


# ------------------------------------------------------------------ soubory


@dataclass(frozen=True)
class Planned:
    """Jeden výstupní soubor: relativní cesta a jeho obsah."""

    rel: Path
    content: bytes


def _is_hidden(rel: Path) -> bool:
    """Má se soubor vynechat (skryté testy, řešení, generované soubory)?"""
    if HIDDEN_DIR in rel.parts[:-1] or rel.name.startswith(HIDDEN_PREFIX):
        return True
    if any(part in IGNORED_DIRS for part in rel.parts[:-1]):
        return True
    return rel.name in IGNORED_NAMES or rel.suffix.lower() in IGNORED_SUFFIXES


def _walk(master: Path) -> Iterator[Path]:
    """Všechny soubory v `master` v deterministickém pořadí (relativní cesty)."""
    for path in sorted(master.rglob("*")):
        if path.is_file():
            yield path.relative_to(master)


def plan(master: Path) -> list[Planned]:
    """Spočítá obsah všech výstupních souborů (nic nezapisuje)."""
    result: list[Planned] = []
    for rel in _walk(master):
        if _is_hidden(rel):
            continue
        src = master / rel
        rel_posix = rel.as_posix()
        if rel.suffix == ".ipynb":
            text = src.read_text(encoding="utf-8")
            content = strip_notebook(text, rel_posix).encode("utf-8")
        elif rel.suffix == ".py":
            raw = src.read_bytes()
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise StripError(f"{rel_posix}: soubor není v kódování UTF-8.") from exc
            content = strip_marked_blocks(text, PY_PLACEHOLDER, rel_posix).encode("utf-8")
        else:
            content = src.read_bytes()
        result.append(Planned(rel, content))
    return result


def run(master: Path, out: Path, *, check: bool = False, quiet: bool = False) -> int:
    """Vygeneruje (nebo s ``check=True`` jen zkontroluje) veřejné soubory.

    Returns
    -------
    int
        Návratový kód: 0 = v pořádku, 1 = ``check`` našel rozdíly.
    """
    rerun_hint = f"python tools/strip_solutions.py {master} --out {out}"
    master = master.resolve()
    out = out.resolve()
    if not master.is_dir():
        raise StripError(f"Master adresář {master} neexistuje.")
    if out == master or out.is_relative_to(master):
        raise StripError("Výstupní adresář nesmí být master adresář ani jeho podadresář.")

    planned = plan(master)
    differing: list[str] = []
    written = 0
    for item in planned:
        target = out / item.rel
        current = target.read_bytes() if target.is_file() else None
        if current == item.content:
            continue
        differing.append(item.rel.as_posix())
        if check:
            state = "chybí" if current is None else "liší se"
            print(f"✗ {item.rel.as_posix()} ({state})")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(item.content)
        src = master / item.rel
        if item.rel.suffix not in (".ipynb", ".py"):
            shutil.copymode(src, target)
        written += 1
        if not quiet:
            print(f"zapsáno: {item.rel.as_posix()}")

    if check:
        if differing:
            print(
                f"{len(differing)} z {len(planned)} veřejných souborů neodpovídá master verzi. "
                f"Spusť: {rerun_hint}"
            )
            return 1
        if not quiet:
            print(f"OK: všech {len(planned)} veřejných souborů odpovídá master verzi.")
        return 0
    if not quiet:
        print(f"Hotovo: {written} zapsáno, {len(planned) - written} beze změny.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Vygeneruje veřejné notebooky a kostry modulů z master verzí s řešením.",
    )
    parser.add_argument(
        "master_dir", type=Path, help="adresář s master verzemi (např. _solutions/Week_03)"
    )
    parser.add_argument(
        "--out", type=Path, required=True, help="výstupní veřejný adresář (např. Week_03)"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="nic nezapisovat; skončit s kódem 1, pokud se výstup liší od obsahu --out",
    )
    parser.add_argument("-q", "--quiet", action="store_true", help="vypisovat jen chyby a rozdíly")
    args = parser.parse_args(argv)
    try:
        return run(args.master_dir, args.out, check=args.check, quiet=args.quiet)
    except StripError as exc:
        print(f"CHYBA: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
