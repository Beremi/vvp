"""Testy ke cvičení 13 (úloha 4.1): hledají modul `matvec_cffi` ve složce Week_13 nebo Week_13/tmp."""

import sys
from pathlib import Path

WEEK = Path(__file__).resolve().parent.parent
for path in (WEEK / "tmp", WEEK):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))
