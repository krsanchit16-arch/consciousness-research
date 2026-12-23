"""Write analyses/<id>.py = literal DATA list (S001-S020, runs 4,8,12) + budget_eeg_body.py."""
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
sha = {}
for line in (root / "sources/data/eegmmidb_sha.txt").read_text().splitlines():
    h, name = line.split()
    sha[name] = h
data = [(f"https://physionet.org/files/eegmmidb/1.0.0/{k}", sha[k])
        for s in range(1, 21) for r in (4, 8, 12) for k in [f"S{s:03d}/S{s:03d}R{r:02d}.edf"]]
body = (root / "experiments/budget_eeg_body.py").read_text()
(root / f"analyses/{sys.argv[1]}.py").write_text(
    "DATA = [\n" + "".join(f"    {d!r},\n" for d in data) + "]\n" + body)
print(len(data), "files")
import shutil, subprocess, tempfile
sys.path.insert(0, str(root))
import replicate
w = Path(tempfile.mkdtemp())
(w / "data").mkdir()
for u, h in data:
    replicate.obtain(u, h)
for f in replicate.CACHE.rglob("*"):
    if f.is_file():
        h = [d for d in data if d[1] in f.name or d[0].endswith(f.name)]
        if h:
            shutil.copy(f, w / "data" / h[0][0].split("/")[-1])
out = subprocess.run([sys.executable, str(root / f"analyses/{sys.argv[1]}.py")], cwd=w, capture_output=True, text=True)
print(out.stdout, out.stderr[-400:])
if out.returncode == 0:
    (root / f"analyses/{sys.argv[1]}.json").write_text(out.stdout)
    print(str(replicate.check(sys.argv[1]))[:300])
