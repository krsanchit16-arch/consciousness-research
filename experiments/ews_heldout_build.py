"""Held-out run of the N2-exit test: derives analyses/862ef3dc.py from analyses/1fbefb92.py
(delta and N2 exit only, plus early-window AC1), SC420-SC451 night 1. Saves json, then checks."""
import json, re, shutil, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import replicate as rp

BASE = "https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/"
night = {}
for l in open(ROOT / "sources/data/sleepedf_sums.txt"):
    h, n = l.split()
    m = re.fullmatch(r"sleep-cassette/SC4(\d\d)1\w\w-(PSG|Hypnogram)\.edf", n)
    if m and 20 <= int(m[1]) <= 51:
        night.setdefault(m[1], {})[m[2]] = (BASE + n, h)
data = [d[k] for _, d in sorted(night.items()) if len(d) == 2 for k in ("PSG", "Hypnogram")]

src = (rp.ANALYSES / "1fbefb92.py").read_text()
body = src[src.index("\n]") + 2:]
for old, new in (
        ('("alpha", "EEG Pz-Oz", (8, 9, 10, 11, 12)), ("delta", "EEG Fpz-Cz", (1, 2, 3, 4))',
         '("delta", "EEG Fpz-Cz", (1, 2, 3, 4)),'),
        ('(("sleep_onset", "W", "1234R"), ("n2_exit", "2", "WR"))', '(("n2_exit", "2", "WR"),)'),
        ('for key in ("sleep_onset", "n2_exit")', 'for key in ("n2_exit",)'),
        ("    return a[0] - b[0], a[1] - b[1]", "    EARLY.append(b[0])\n    return a[0] - b[0], a[1] - b[1]"),
        ("rng = random.Random(0)", "EARLY = []\nrng = random.Random(0)"),
        ("print(json.dumps(out))", 'out["early_window_AC1"] = round(mean(EARLY), 4)\nprint(json.dumps(out))')):
    assert body.count(old) == 1, old
    body = body.replace(old, new)
# EARLY must exist before subject() runs: it is defined ahead of the ci() helper, above R.
head = '''"""Test of 862ef3dc: held-out repeat of 1fbefb92's N2-exit test. Sleep-EDF SC420-SC451, night 1,
delta (1-4 Hz) only; windows, controls and estimators as in 1fbefb92.py. Rule set before opening:
no slowing if dAC1's 95% CI upper end < .05 and early-window AC1 >= .2; slowing if the CIs for
dAC1 and dlogvar are both above 0; else undecided."""
'''
script = rp.ANALYSES / "862ef3dc.py"
script.write_text(head + "DATA = [\n" + "".join(f'    ("{u}", "{h}"),\n' for u, h in data) + "]" + body)
with ThreadPoolExecutor(4) as ex:
    got = list(ex.map(lambda d: rp.obtain(*d), data))
if bad := [w for _, w in got if w]:
    sys.exit(bad[0])
work = Path(tempfile.mkdtemp())
(work / "data").mkdir()
for (u, _), (f, _) in zip(data, got):
    (work / "data" / u.split("/")[-1]).symlink_to(f)
shutil.copy(script, work / "analysis.py")
out, why = rp.run_once(script, work, {"PATH": "/usr/bin:/bin", "HOME": str(work), "PYTHONHASHSEED": "0"})
shutil.rmtree(work)
if why:
    sys.exit(why)
(rp.ANALYSES / "862ef3dc.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out), flush=True)
print(rp.check("862ef3dc"))
