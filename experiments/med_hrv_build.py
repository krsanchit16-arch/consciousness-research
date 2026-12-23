"""Fetch the 24 records, fill DATA with the dataset's published hashes, run the analysis once."""
import hashlib, pathlib, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://physionet-open.s3.amazonaws.com/meditation/1.0.0/"
sums = [l.split() for l in open(ROOT / "sources/data/med_sums_s3.txt")]
want = sorted((p, h) for h, p in sums if p.endswith((".pre", ".med")))
def get(ph):
    name = "med_" + ph[0].split("/")[-1]
    f = ROOT / "sources/data" / name
    if not f.exists():
        subprocess.run([sys.executable, "fetch.py", BASE + ph[0], name], cwd=ROOT,
                       check=True, capture_output=True, timeout=50)
    assert hashlib.sha256(f.read_bytes()).hexdigest() == ph[1], name
    return f
with ThreadPoolExecutor(4) as ex:
    files = list(ex.map(get, want))
print(len(files), "files; head of", files[0].name, files[0].read_text()[:90].split("\n"))
src = (ROOT / "experiments/med_hrv_template.py").read_text()
lst = "DATA = [\n" + "".join(f'    ("{BASE + p}", "{h}"),\n' for p, h in want) + "]"
out = ROOT / "analyses/3853f4ba.py"
out.write_text(src.replace("DATA = []", lst))
with tempfile.TemporaryDirectory() as d:
    (pathlib.Path(d) / "data").mkdir()
    for f in files:
        shutil.copy(f, pathlib.Path(d) / "data" / f.name[4:])
    r = subprocess.run([sys.executable, "-I", str(out)], cwd=d, capture_output=True, text=True, timeout=60)
print(r.stdout, r.stderr[-600:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
