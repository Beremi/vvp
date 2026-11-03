"""Testy nástroje tools/strip_solutions.py."""

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import nbformat
import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "strip_solutions.py"

_spec = importlib.util.spec_from_file_location("strip_solutions", SCRIPT)
strip_solutions = importlib.util.module_from_spec(_spec)
sys.modules["strip_solutions"] = strip_solutions
_spec.loader.exec_module(strip_solutions)

MASTER_CODE = """\
def heron_sqrt(a, n):
    # --- ŘEŠENÍ ---
    x = a
    for _ in range(n):
        x = (a / x + x) / 2
    return x
    # --- KONEC ŘEŠENÍ ---
"""

MASTER_MODULE = '''\
"""Kostra DU."""


def trapezoid(f, a, b, n):
    """Lichoběžníkové pravidlo."""
    # --- ŘEŠENÍ ---
    h = (b - a) / n
    return h * (f(a) / 2 + sum(f(a + i * h) for i in range(1, n)) + f(b) / 2)
    # --- KONEC ŘEŠENÍ ---


def simpson(f, a, b, n):
    """Simpsonovo pravidlo."""
        # --- ŘEŠENÍ ---
    return 0.0
        # --- KONEC ŘEŠENÍ ---
'''


def _master_notebook() -> nbformat.NotebookNode:
    nb = nbformat.v4.new_notebook()
    nb.metadata = {
        "kernelspec": {
            "name": "vvp",
            "display_name": "Python 3 (něco jiného)",
            "language": "python",
        },
        "language_info": {"name": "python", "version": "3.14.7", "mimetype": "text/x-python"},
        "widgets": {"state": {}},
    }
    md = nbformat.v4.new_markdown_cell("# 03 · Cvičení\n\nZadání úkolu.")
    md.id = "intro"
    answer = nbformat.v4.new_code_cell(MASTER_CODE)
    answer.id = "answer"
    answer.execution_count = 3
    answer.outputs = [nbformat.v4.new_output("stream", name="stdout", text="1.41\n")]
    answer.metadata = {
        "tags": ["solution"],
        "collapsed": False,
        "execution": {"iopub.status.busy": "2026-11-02T10:00:00.000Z"},
    }
    note = nbformat.v4.new_markdown_cell("Poznámka pro vyučujícího: řešení je triviální.")
    note.metadata = {"tags": ["solution-note"]}
    check = nbformat.v4.new_code_cell(
        "# --- Kontrola ---\nassert abs(heron_sqrt(2.0, 20) - 2**0.5) < 1e-12\nprint('✅ V pořádku')"
    )
    check.id = "check"
    check.metadata = {"tags": ["needs-solution"]}
    boom = nbformat.v4.new_code_cell("1 / 0")
    boom.id = "boom"
    boom.metadata = {"tags": ["raises-exception"]}
    inline = nbformat.v4.new_code_cell(
        "values = [1, 2, 3]\n# --- ŘEŠENÍ ---\ntotal = sum(values)\n# --- KONEC ŘEŠENÍ ---\n"
        "print(values)"
    )
    inline.id = "inline"
    nb.cells = [md, answer, note, check, boom, inline]
    return nb


@pytest.fixture
def master(tmp_path: Path) -> Path:
    root = tmp_path / "_solutions" / "Week_03"
    (root / "DU1" / "tests").mkdir(parents=True)
    (root / "DU1" / "hidden_tests").mkdir()
    (root / "data").mkdir()
    (root / "tmp").mkdir()
    (root / "__pycache__").mkdir()
    nbformat.write(_master_notebook(), root / "03_cviceni.ipynb")
    (root / "DU1" / "du1.py").write_text(MASTER_MODULE, encoding="utf-8")
    (root / "DU1" / "tests" / "test_du1.py").write_text("def test_x():\n    pass\n")
    (root / "DU1" / "hidden_tests" / "test_hidden.py").write_text("SECRET = 1\n")
    (root / "DU1" / "reseni_du1.md").write_text("tajné řešení\n")
    (root / "data" / "mereni.csv").write_bytes(b"t,x\r\n0,1\r\n")
    (root / "data" / "signal.wav").write_bytes(bytes(range(256)))
    (root / "tmp" / "vystup.png").write_bytes(b"png")
    (root / "__pycache__" / "x.cpython-314.pyc").write_bytes(b"\0")
    (root / "kontrolni_test_ukazka.md").write_text("# Ukázka\n", encoding="utf-8")
    return root


def _run(master: Path, out: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(master), "--out", str(out), *extra],
        capture_output=True,
        text=True,
        check=False,
    )


def _snapshot(directory: Path) -> dict[str, bytes]:
    return {
        p.relative_to(directory).as_posix(): p.read_bytes()
        for p in sorted(directory.rglob("*"))
        if p.is_file()
    }


def test_cli_generates_public_tree(master: Path, tmp_path: Path):
    out = tmp_path / "Week_03"
    result = _run(master, out)
    assert result.returncode == 0, result.stderr

    files = set(_snapshot(out))
    assert files == {
        "03_cviceni.ipynb",
        "DU1/du1.py",
        "DU1/tests/test_du1.py",
        "data/mereni.csv",
        "data/signal.wav",
        "kontrolni_test_ukazka.md",
    }
    # data a ostatní soubory se kopírují beze změny
    for rel in ("data/mereni.csv", "data/signal.wav", "DU1/tests/test_du1.py"):
        assert (out / rel).read_bytes() == (master / rel).read_bytes()


def test_notebook_is_stripped(master: Path, tmp_path: Path):
    out = tmp_path / "Week_03"
    assert _run(master, out).returncode == 0
    raw = (out / "03_cviceni.ipynb").read_text(encoding="utf-8")
    nb = nbformat.reads(raw, as_version=4)
    nbformat.validate(nb)

    assert nb.nbformat == 4 and nb.nbformat_minor == 5
    assert nb.metadata == {
        "kernelspec": {
            "name": "python3",
            "display_name": "Python (vvp .venv)",
            "language": "python",
        },
        "language_info": {"name": "python"},
    }
    ids = [c.id for c in nb.cells]
    assert ids == ["intro", "answer", "check", "boom", "inline"]  # solution-note odstraněna
    assert "Poznámka pro vyučujícího" not in raw
    assert "ŘEŠENÍ" not in raw

    cells = {c.id: c for c in nb.cells}
    assert cells["answer"].source == "def heron_sqrt(a, n):\n    ...  # TODO: doplň\n"
    assert cells["inline"].source == "values = [1, 2, 3]\n...  # TODO: doplň\nprint(values)"
    assert cells["check"].metadata == {"tags": ["skip-execution"]}
    assert cells["boom"].metadata == {"tags": ["raises-exception"]}
    assert cells["answer"].metadata == {"tags": ["solution"]}
    for cell in nb.cells:
        if cell.cell_type == "code":
            assert cell.outputs == []
            assert cell.execution_count is None


def test_python_module_is_stripped(master: Path, tmp_path: Path):
    out = tmp_path / "Week_03"
    assert _run(master, out).returncode == 0
    text = (out / "DU1" / "du1.py").read_text(encoding="utf-8")
    assert "ŘEŠENÍ" not in text
    assert '    """Lichoběžníkové pravidlo."""\n    raise NotImplementedError("TODO")\n' in text
    assert '        raise NotImplementedError("TODO")\n' in text  # odsazení podle značky
    assert "h = (b - a) / n" not in text


def test_idempotent_and_check(master: Path, tmp_path: Path):
    out = tmp_path / "Week_03"
    assert _run(master, out).returncode == 0
    first = _snapshot(out)
    second_run = _run(master, out)
    assert second_run.returncode == 0
    assert _snapshot(out) == first
    assert "0 zapsáno" in second_run.stdout

    assert _run(master, out, "--check").returncode == 0

    # ruční úprava veřejného souboru -> --check selže a nic nepřepíše
    nb_path = out / "03_cviceni.ipynb"
    nb_path.write_text(nb_path.read_text(encoding="utf-8").replace("Zadání", "Zadani"), "utf-8")
    edited = nb_path.read_bytes()
    result = _run(master, out, "--check")
    assert result.returncode == 1
    assert "03_cviceni.ipynb" in result.stdout
    assert nb_path.read_bytes() == edited

    # chybějící soubor -> --check selže
    assert _run(master, out).returncode == 0
    (out / "data" / "signal.wav").unlink()
    assert _run(master, out, "--check").returncode == 1


def test_stripping_public_output_is_noop(master: Path, tmp_path: Path):
    out = tmp_path / "Week_03"
    assert _run(master, out).returncode == 0
    again = tmp_path / "again"
    assert _run(out, again).returncode == 0
    assert _snapshot(again) == _snapshot(out)


def test_output_is_independent_of_location(master: Path, tmp_path: Path):
    out1 = tmp_path / "a" / "Week_03"
    out2 = tmp_path / "b" / "Week_03"
    assert _run(master, out1).returncode == 0
    assert _run(master, out2).returncode == 0
    assert _snapshot(out1) == _snapshot(out2)


def test_unrelated_files_in_out_are_kept(master: Path, tmp_path: Path):
    out = tmp_path / "Week_03"
    out.mkdir()
    (out / "03a_prednaska.ipynb").write_text("{}", encoding="utf-8")
    assert _run(master, out).returncode == 0
    assert (out / "03a_prednaska.ipynb").read_text(encoding="utf-8") == "{}"


def test_missing_cell_ids_are_generated_deterministically(tmp_path: Path):
    nb = {
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": ["# A"]},
            {
                "cell_type": "code",
                "metadata": {},
                "source": "x = 1",
                "outputs": [],
                "execution_count": None,
            },
        ],
        "metadata": {},
        "nbformat": 4,
        "nbformat_minor": 4,
    }
    raw = json.dumps(nb)
    out1 = strip_solutions.strip_notebook(raw, "Week_01/x.ipynb")
    out2 = strip_solutions.strip_notebook(raw, "Week_01/x.ipynb")
    assert out1 == out2
    parsed = nbformat.reads(out1, as_version=4)
    nbformat.validate(parsed)
    ids = [c.id for c in parsed.cells]
    assert len(set(ids)) == 2 and all(ids)


@pytest.mark.parametrize(
    "source",
    [
        "# --- ŘEŠENÍ ---\nx = 1\n",  # neuzavřený blok
        "x = 1\n# --- KONEC ŘEŠENÍ ---\n",  # konec bez začátku
        "# --- ŘEŠENÍ ---\n# --- ŘEŠENÍ ---\n# --- KONEC ŘEŠENÍ ---\n",  # vnořený
    ],
)
def test_bad_markers_fail(tmp_path: Path, source: str):
    master = tmp_path / "m"
    master.mkdir()
    (master / "modul.py").write_text(source, encoding="utf-8")
    result = _run(master, tmp_path / "out")
    assert result.returncode == 2
    assert "CHYBA" in result.stderr
    assert not (tmp_path / "out" / "modul.py").exists()


def test_out_inside_master_is_rejected(master: Path):
    result = _run(master, master / "public")
    assert result.returncode == 2


def test_strip_marked_blocks_keeps_crlf():
    text = "a = 1\r\n    # --- ŘEŠENÍ ---\r\n    b = 2\r\n    # --- KONEC ŘEŠENÍ ---\r\nc = 3\r\n"
    result = strip_solutions.strip_marked_blocks(text, "pass", "test")
    assert result == "a = 1\r\n    pass\r\nc = 3\r\n"


def test_output_is_nbstripout_clean(master: Path, tmp_path: Path):
    out = tmp_path / "Week_03"
    assert _run(master, out).returncode == 0
    nbstripout = Path(sys.executable).with_name("nbstripout")
    if not nbstripout.exists():
        pytest.skip("nbstripout není v prostředí")
    result = subprocess.run(
        [str(nbstripout), "--verify", "--keep-id", str(out / "03_cviceni.ipynb")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
