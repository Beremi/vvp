"""Kontroly distribuce kurzu pro vyučujícího. Nehodnotí studentská řešení."""

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
WEEKS = sorted(ROOT.glob("Week_[0-9][0-9]"))
PRACTICE = [week for week in WEEKS if week.name != "Week_13"]
HOMEWORK = sorted(ROOT.glob("Week_*/DU[1-5]"))


def test_materials_are_complete():
    assert len(PRACTICE) == 12
    assert {folder.name for folder in HOMEWORK} == {f"DU{n}" for n in range(1, 6)}
    for folder in [*WEEKS, ROOT / "projekt", ROOT / "student_template"]:
        assert not list(folder.rglob("reseni_*"))
        assert not list(folder.rglob("hidden_tests"))
        for path in folder.rglob("*.py"):
            source = path.read_text(encoding="utf-8")
            compile(source, str(path), "exec")
            assert "# --- ŘEŠENÍ ---" not in source
        for path in folder.rglob("*.ipynb"):
            assert folder in PRACTICE and path.parent == folder
            assert not path.stem.endswith("_ukoly")
            assert path.stem not in {"01_agent", "agent_task"}
            for cell in json.loads(path.read_text(encoding="utf-8"))["cells"]:
                assert not {"solution-note", "needs-solution"}.intersection(
                    cell["metadata"].get("tags", [])
                )
                if cell["cell_type"] == "code":
                    assert "TODO" not in "".join(cell["source"])


@pytest.mark.parametrize("folder", PRACTICE + HOMEWORK, ids=lambda path: path.name)
def test_assignment_has_runnable_entry_points(folder):
    instructions = (folder / "README.md").read_text(encoding="utf-8")
    assert (folder / "zapis.md").is_file()
    assert "python check.py" in instructions
    checks = (folder / "check.py").read_text(encoding="utf-8")
    assert "NotImplementedError" not in checks
    assert "assert" in checks
    if folder in PRACTICE:
        assert list(folder.glob("*.ipynb"))
        assert len(re.findall(r"^##+ \d+\. 🤖", instructions, re.MULTILINE)) == 1
        for exercise in folder.glob("u[0-9][0-9].py"):
            assert f"python {exercise.name}" in instructions
    else:
        assert f"python {folder.name.lower()}.py" in instructions


def test_project_template_matches():
    for name in ("main.py", "check.py", "zapis.md"):
        assert (ROOT / "projekt" / name).read_bytes() == (
            ROOT / "student_template" / "projekt" / name
        ).read_bytes()


def test_first_workshop_in_fresh_processes():
    def run(*args):
        return subprocess.run(
            [sys.executable, *args],
            cwd=ROOT / "Week_01",
            text=True,
            capture_output=True,
            timeout=15,
        )

    help_result = run("distance.py", "--help")
    assert help_result.returncode == 0 and "speed_kmh" in help_result.stdout
    assert run("draft.py").returncode == 0
    unfinished = run("check.py")
    assert unfinished.returncode != 0 and "NotImplementedError" in unfinished.stderr
    optimized = run("-O", "check.py")
    assert optimized.returncode != 0 and "bez -O" in optimized.stderr
