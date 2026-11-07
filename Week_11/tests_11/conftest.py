"""Testy k úloze 10 v 11_ukoly (doplněk 11x): hledají modul `matvec_cffi` ve složce Week_11 nebo Week_11/tmp."""

import sys
from pathlib import Path

WEEK = Path(__file__).resolve().parent.parent
for path in (WEEK / "tmp", WEEK):  # složka týdne skončí v sys.path první
    sys.path.insert(0, str(path))
