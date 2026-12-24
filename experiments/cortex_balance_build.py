"""Usage: cortex_balance_build.py CLAIM_ID. ds004100 file list and reader from analyses/b6aaea9f.py (neuro1),
statistic from analyses/e9795639.py. Writes analyses/CLAIM_ID.py and .json."""
import os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
eco = open(ROOT + "/analyses/b6aaea9f.py").read()
eeg = open(ROOT + "/analyses/e9795639.py").read()
data = eco[eco.index("DATA = ["):eco.index("import cmath")]
reader = eco[eco.index("def read("):eco.index("def V(")]
i, j = reader.index("    car = ["), reader.index("FILES = ")
reader = reader[:i] + "    return out, fs0 / q\n\n" + reader[j:]
reader = reader.replace("~64 Hz, common-average ref.", "~64 Hz, reference as recorded.")
funcs = eeg[eeg.index("def band("):eeg.index("rng = random.Random(0)")]
src = '''"""CLAIM: is 8-13 Hz activity in cortex (ds004100 ECoG, 20 people) out of balance?
Odd-even antisymmetric lagged covariance after removing one fitted delay per electrode.
Rule: held if >=15/20 positive, else failed; void if balanced or skewed surrogates reach 15,
or if a planted one-way ring is found in fewer than 15."""
''' + data + '''import csv, json, math, random
from array import array
from multiprocessing import Pool
from statistics import mean, median

LAG = 2  # samples at ~64 Hz, 31 ms
dot = math.sumprod

''' + reader + funcs + '''def person(path):
    rng = random.Random(path)
    x, fs = read(path)
    y = band(x, fs)
    z = shifted(y, rng)
    late = [rng.choice((0, 0.25)) for _ in z]  # quarter sample = 4 ms
    skew = [[(1 - f) * a + f * b for a, b in zip(c, c[1:])] for f, c in zip(late, z)]
    ring = [[a + 0.3 * b for a, b in zip(c[LAG:], z[k - 1])] for k, c in enumerate(z)]
    real, raw = stat(y, fs)
    s, sraw = stat(skew, fs)
    return dict(real=real, raw=raw, null=stat(z, fs)[0], skew=s, skew_raw=sraw, ring=stat(ring, fs)[0], electrodes=len(y))

if __name__ == "__main__":
    with Pool() as pool:
        R = pool.map(person, FILES, chunksize=1)
    pos = {k: sum(r[k] > 0 for r in R) for k in ("real", "raw", "null", "skew", "skew_raw", "ring")}
    void = pos["null"] >= 15 or pos["skew"] >= 15 or pos["ring"] < 15
    print(json.dumps({"people": len(R), "positive": pos,
                      "median": {k: round(median(r[k] for r in R), 5) for k in R[0]},
                      "verdict": "void" if void else "held" if pos["real"] >= 15 else "failed"}))
'''
out = ROOT + "/analyses/" + sys.argv[1]
open(out + ".py", "w").write(src.replace("CLAIM", sys.argv[1], 1))
import ast
urls = [u for n in ast.parse(data).body for u, _ in ast.literal_eval(n.value)]
for u in urls:
    f = os.path.basename(u)
    if not os.path.exists(ROOT + "/sources/data/" + f):
        r = subprocess.run([sys.executable, "fetch.py", u, f], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f + ": " + (r.stdout + r.stderr)[-300:])
with tempfile.TemporaryDirectory() as d:
    os.symlink(ROOT + "/sources/data", d + "/data")
    r = subprocess.run([sys.executable, "-I", out + ".py"], cwd=d, capture_output=True, text=True)
print(r.stdout, r.stderr[-800:])
if r.returncode == 0:
    open(out + ".json", "w").write(r.stdout)
