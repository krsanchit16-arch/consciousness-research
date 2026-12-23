"""Fill the template's DATA from PhysioNet's published SHA256SUMS (first night of the first 20
Sleep-EDF cassette subjects), run it once through replicate.py's own runner, save the output."""
import json, re, shutil, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import replicate as rp

BASE = "https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/"
sums = {p[1]: p[0] for p in (l.split() for l in open(ROOT / "sources/data/sleepedf_sums.txt")) if len(p) == 2}
night = {}
for n in sorted(sums):
    m = re.fullmatch(r"sleep-cassette/SC4(\d\d)(\d)\w\w-(PSG|Hypnogram)\.edf", n)
    if m:
        night.setdefault((m[1], m[2]), {})[m[3]] = n
first = {}
for (s, k), d in sorted(night.items()):
    if len(d) == 2:
        first.setdefault(s, d)
data = [(BASE + d[k], sums[d[k]]) for s, d in sorted(first.items())[:20] for k in ("PSG", "Hypnogram")]
lit = "[\n" + "".join(f'    ("{u}", "{h}"),\n' for u, h in data) + "]"
script = rp.ANALYSES / "1fbefb92.py"
script.write_text((ROOT / "experiments/ews_sleep_template.py").read_text().replace("@DATA@", lit))

work = Path(tempfile.mkdtemp())
(work / "data").mkdir()
for u, h in data:
    f, why = rp.obtain(u, h)
    if why:
        sys.exit(why)
    (work / "data" / u.split("/")[-1]).symlink_to(f)
shutil.copy(script, work / "analysis.py")
out, why = rp.run_once(script, work, {"PATH": "/usr/bin:/bin", "HOME": str(work), "PYTHONHASHSEED": "0"})
shutil.rmtree(work)
if why:
    sys.exit(why)
(rp.ANALYSES / "1fbefb92.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=0))
