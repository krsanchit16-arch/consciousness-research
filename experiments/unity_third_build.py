"""python3 experiments/unity_third_build.py CLAIM_ID : analyses/09055f3f.py on S081-S109, signal share >= .3."""
import hashlib, pathlib, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent.parent
CID = sys.argv[1]
BASE = "https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/"
sums = dict(reversed(l.split()) for l in open(ROOT / "sources/data/eegmmidb_sums.txt"))
want = ["S%03d/S%03dR02.edf" % (i, i) for i in range(81, 110) if i not in (88, 92, 100)]
def get(p):
    f = ROOT / "sources/data" / p.split("/")[-1]
    if not f.exists():
        subprocess.run([sys.executable, "fetch.py", BASE + p], cwd=ROOT, check=True, capture_output=True, timeout=120)
    assert hashlib.sha256(f.read_bytes()).hexdigest() == sums[p], p
    return f
with ThreadPoolExecutor(6) as ex:
    files = list(ex.map(get, want))
src = (ROOT / "analyses/09055f3f.py").read_text()
body = src[src.index("]\n", src.index("DATA = [")) + 2:]
assert body.count(">= .5") >= 4
body = body.replace(">= .5", ">= .3").replace("n_signal_share_over_half", "n_signal_share_over_0.3")
out = ROOT / "analyses" / (CID + ".py")
out.write_text('"""%s: unity excess over splice, S081-S109."""\nDATA = [\n' % CID
               + "".join('    ("%s", "%s"),\n' % (BASE + p, sums[p]) for p in want) + "]\n" + body)
with tempfile.TemporaryDirectory() as t:
    (pathlib.Path(t) / "data").mkdir()
    for f in files:
        shutil.copy(f, pathlib.Path(t) / "data")
    r = subprocess.run([sys.executable, "-I", str(out)], cwd=t, capture_output=True, text=True, timeout=400)
print(r.stdout, r.stderr[-400:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    k = subprocess.run([sys.executable, "replicate.py", "check", CID], cwd=ROOT, capture_output=True, text=True)
    print((k.stdout + k.stderr)[-300:])
