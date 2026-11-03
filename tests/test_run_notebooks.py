"""Testy nástroje tools/run_notebooks.py (spouští skutečné jádro, proto jen pár notebooků)."""

import importlib.util
import sys
from pathlib import Path

import nbformat
import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("run_notebooks", ROOT / "tools" / "run_notebooks.py")
run_notebooks = importlib.util.module_from_spec(_spec)
sys.modules["run_notebooks"] = run_notebooks
_spec.loader.exec_module(run_notebooks)

METADATA = {
    "kernelspec": {"name": "python3", "display_name": "Python (vvp .venv)", "language": "python"},
    "language_info": {"name": "python"},
}


def _write(path: Path, cells: list[tuple[str, list[str]]]) -> Path:
    nb = nbformat.v4.new_notebook()
    nb.metadata = METADATA
    nb.cells = [nbformat.v4.new_code_cell(src, metadata={"tags": tags}) for src, tags in cells]
    path.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, path)
    return path


@pytest.fixture
def notebooks(tmp_path: Path) -> Path:
    week = tmp_path / "Week_99"
    _write(
        week / "ok.ipynb",
        [
            ("from pathlib import Path\nassert Path.cwd().name == 'Week_99'", []),
            ("1 / 0", ["raises-exception"]),
            ("raise SystemExit('nemá se spustit')", ["skip-execution"]),
            ("assert False, 've veřejné verzi přeskočeno'", ["needs-solution", "skip-execution"]),
            ("import vvp.verify\nprint('konec')", []),
        ],
    )
    _write(week / "tmp" / "ignored.ipynb", [("1 / 0", [])])
    return week


def test_runner_passes_with_tags(notebooks: Path, tmp_path: Path, capsys):
    out = tmp_path / "executed"
    code = run_notebooks.main([str(notebooks), "--check-clean", "--save-executed", str(out)])
    text = capsys.readouterr().out
    assert code == 0, text
    assert "1 prošlo, 0 selhalo" in text  # tmp/ se přeskakuje
    executed = list(out.rglob("ok.ipynb"))
    assert len(executed) == 1
    nb = nbformat.read(executed[0], as_version=4)
    assert nb.cells[1].outputs[0]["ename"] == "ZeroDivisionError"
    assert nb.cells[2].outputs == []
    assert nb.cells[4].outputs[0]["text"] == "konec\n"


def test_runner_fails_on_error_and_on_missing_exception(tmp_path: Path, capsys):
    bad = _write(tmp_path / "bad.ipynb", [("x = 1", []), ("1 / 0", [])])
    quiet = _write(tmp_path / "quiet.ipynb", [("x = 1", ["raises-exception"])])

    assert run_notebooks.main([str(bad)]) == 1
    assert "buňka č. 2 skončila chybou ZeroDivisionError" in capsys.readouterr().out

    assert run_notebooks.main([str(quiet)]) == 1
    assert "neskončila výjimkou" in capsys.readouterr().out
    assert run_notebooks.main([str(quiet), "--lenient-raises"]) == 0


def test_check_clean_detects_outputs_and_metadata():
    nb = nbformat.v4.new_notebook()
    nb.metadata = {"kernelspec": {"name": "python3", "display_name": "Python 3"}}
    cell = nbformat.v4.new_code_cell("1")
    cell.execution_count = 1
    cell.outputs = [nbformat.v4.new_output("execute_result", data={"text/plain": "1"})]
    nb.cells = [cell]
    problems = run_notebooks.check_clean(nb)
    assert any("metadata" in p for p in problems)
    assert any("výstupy" in p for p in problems)
    assert any("execution_count" in p for p in problems)
