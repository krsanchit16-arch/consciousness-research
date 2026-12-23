"""Build analyses/<id>.py from sleep_cut_body.py + first nights of the first 16 Sleep-EDF sleepers, run, check."""
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root))
import replicate

cid = sys.argv[1]
sha = {}
for line in (root / "sources/data/sleepedfx_sums.txt").read_text().splitlines():
    h, name = line.split()
    sha[name] = h
names = sorted(k for k in sha if k.startswith("sleep-cassette/SC4") and k[20] == "1" and int(k[18:20]) < 16)
data = [(f"https://physionet.org/files/sleep-edfx/1.0.0/{k}", sha[k]) for k in names]
script = root / f"analyses/{cid}.py"
script.write_text("DATA = [\n" + "".join(f"    {d!r},\n" for d in data) + "]\n"
                  + (root / "experiments/sleep_cut_body.py").read_text())
with ThreadPoolExecutor(4) as ex:
    got = list(ex.map(lambda d: replicate.obtain(*d), data))
bad = [w for p, w in got if p is None]
print(len(data), "files", bad[:2])
if bad:
    sys.exit(1)
w = Path(tempfile.mkdtemp())
(w / "data").mkdir()
for (u, _), (p, _) in zip(data, got):
    os.symlink(p, w / "data" / u.split("/")[-1])
out = subprocess.run([sys.executable, str(script)], cwd=w, capture_output=True, text=True)
print(out.stdout, out.stderr[-500:])
if out.returncode == 0:
    (root / f"analyses/{cid}.json").write_text(out.stdout)
    print(str(replicate.check(cid))[:300])
