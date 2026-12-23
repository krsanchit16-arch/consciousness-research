"""Print the output of analyses/2ac33f27.py against the local copy of its data file."""
import os, runpy, shutil, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
with tempfile.TemporaryDirectory() as d:
    os.mkdir(f"{d}/data")
    shutil.copy(ROOT / "sources/data/vbt.txt", f"{d}/data/sa_vijJAnabhairava.txt")
    os.chdir(d)
    runpy.run_path(str(ROOT / "analyses/2ac33f27.py"))
    os.chdir(ROOT)
