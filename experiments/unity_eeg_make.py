"""Build analyses/<id>.py (EDF helpers from budget_eeg_body.py + unity_eeg_body.py), run it, write json, check."""
import shutil, subprocess, sys, tempfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root))
import replicate

cid, run = sys.argv[1], int(sys.argv[2])
sha = {n: h for h, n in (l.split() for l in (root / "sources/data/eegmmidb_sha.txt").read_text().splitlines())}
names = [f"S{s:03d}/S{s:03d}R{run:02d}.edf" for s in range(1, 21)]
data = [(f"https://physionet.org/files/eegmmidb/1.0.0/{k}", sha[k]) for k in names]
b = (root / "experiments/budget_eeg_body.py").read_text()
helpers = b[b.index("import json"):b.index("def norm(")] + b[b.index("def wilcoxon("):b.index("def subject(")]
script = root / f"analyses/{cid}.py"
script.write_text("DATA = [\n" + "".join(f"    {d!r},\n" for d in data) + "]\n" + helpers.rstrip()
                  + (root / "experiments/unity_eeg_body.py").read_text())
w = Path(tempfile.mkdtemp())
(w / "data").mkdir()
for u, h in data:
    replicate.obtain(u, h)
for f in replicate.CACHE.rglob("*"):
    hit = [d for d in data if f.is_file() and (d[1] in f.name or d[0].endswith(f.name))]
    if hit:
        shutil.copy(f, w / "data" / hit[0][0].split("/")[-1])
out = subprocess.run([sys.executable, str(script)], cwd=w, capture_output=True, text=True)
print(out.stdout, out.stderr[-500:])
if out.returncode == 0:
    (root / f"analyses/{cid}.json").write_text(out.stdout)
    print(str(replicate.check(cid))[:300])
