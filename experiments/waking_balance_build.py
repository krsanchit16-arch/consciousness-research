"""Builds analyses/4d706999.py (+.json) for S001-S040 R02 and runs it on the local copies. Stdlib only."""
import os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sha = {}
for line in open(ROOT + "/sources/data/eegmmidb_sha.txt"):
    h, f = line.split()
    sha[f] = h
names = ["S%03d/S%03dR02.edf" % (i, i) for i in range(1, 41)]
data = "".join('    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/%s", "%s"),\n' % (n, sha[n]) for n in names)
BODY = '''"""4d706999: is the lagged covariance of 8-13 Hz resting EEG symmetric (balanced flows)?
Rule: balance fails if >=28/40 people have a positive odd-block . even-block antisymmetric part;
such a failure is void if the implied lag (median over people) is under one sample.
Chosen before any result: 19 standard 10-20 channels (no numpy here); the last 0.5 s of each 2 s
block is dropped so filter memory barely links odd and even blocks.
Null: whitened components shifted in time independently (reversible on average, same zero-lag covariance)."""
DATA = [
@DATA@]
import array, json, math, os, random
from statistics import median

LAG = 4  # samples = 25 ms
CH = "fp1 fp2 f7 f3 fz f4 f8 t7 c3 cz c4 t8 p7 p3 pz p4 p8 o1 o2".split()
dot = math.sumprod

def load(path):
    raw = open(path, "rb").read()
    ns, hb, nr, dur = int(raw[252:256]), int(raw[184:192]), int(raw[236:244]), float(raw[244:252])
    lab = [raw[256 + 16 * i:272 + 16 * i].decode().strip(" .").lower() for i in range(ns)]
    n = [int(raw[256 + ns * 216 + 8 * i:264 + ns * 216 + 8 * i]) for i in range(ns)]
    v = array.array("h", raw[hb:hb + nr * sum(n) * 2])
    tot, out = sum(n), []
    for c in CH:
        i = lab.index(c)
        o = sum(n[:i])
        out.append([float(q) for r in range(nr) for q in v[r * tot + o:r * tot + o + n[i]]])
    return out, n[0] / dur

def band(x, fs):
    """Symmetric FIR, 8-13 Hz, 1 s long; output scaled to unit variance."""
    h = int(fs / 2)
    k = [((math.sin(2 * math.pi * 13 * t / fs) - math.sin(2 * math.pi * 8 * t / fs)) / (math.pi * t)
          if t else 10 / fs) * (0.5 + 0.5 * math.cos(math.pi * t / (h + 1))) for t in range(-h, h + 1)]
    out = []
    for c in x:
        m = sum(c) / len(c)
        c = [q - m for q in c]
        y = [dot(k, c[i:i + len(k)]) for i in range(len(c) - len(k) + 1)]
        s = math.sqrt(dot(y, y) / len(y))
        out.append([q / s for q in y])
    return out

def stat(y, fs):
    """Cross-validated antisymmetric power ratio, and the rms lag in ms it implies at 10.5 Hz."""
    b, keep, n = int(2 * fs), int(1.5 * fs), len(y)
    A = [[0.0] * (n * n) for _ in "oe"]
    S = [[0.0] * (n * n) for _ in "oe"]
    nb = len(y[0]) // b // 2 * 2
    for q in range(nb):
        z = [c[q * b:q * b + keep] for c in y]
        e, l = [c[:-LAG] for c in z], [c[LAG:] for c in z]
        for i in range(n):
            S[q % 2][i * n + i] += dot(z[i], z[i]) / keep
            for j in range(i):
                a = (dot(e[i], l[j]) - dot(e[j], l[i])) / 2 / (keep - LAG)
                s = dot(z[i], z[j]) / keep
                A[q % 2][i * n + j] += a; A[q % 2][j * n + i] -= a
                S[q % 2][i * n + j] += s; S[q % 2][j * n + i] += s
    r, w = dot(*A) / dot(*S), 2 * math.pi * 10.5
    return r, 1000 * math.asin(min(1, math.sqrt(max(r, 0)) / math.sin(w * LAG / fs))) / w

def shifted(y, rng):
    n, T = len(y), len(y[0])
    L = [[0.0] * n for _ in y]
    W = []
    for i in range(n):  # Cholesky and forward substitution together
        w = y[i]
        for j in range(i):
            L[i][j] = g = dot(y[i], W[j]) / T
            w = [p - g * q for p, q in zip(w, W[j])]
        L[i][i] = g = math.sqrt(dot(w, w) / T)
        W.append([p / g for p in w])
    for i in range(n):
        s = rng.randrange(T)
        W[i] = W[i][s:] + W[i][:s]
    cols = list(zip(*W))
    return [[dot(row, c) for c in cols] for row in L]

rng = random.Random(0)
real, null, lags, rates = [], [], [], set()
for u, _ in DATA:
    x, fs = load("data/" + os.path.basename(u))
    rates.add(fs)
    y = band(x, fs)
    a, lag = stat(y, fs)
    real.append(a); lags.append(lag)
    null.append(stat(shifted(y, rng), fs)[0])
pos, lag = sum(a > 0 for a in real), median(lags)
verdict = "held" if pos < 28 else ("void" if lag < 1000 / min(rates) else "failed")
print(json.dumps({"people": len(real), "fs": sorted(rates), "positive": pos,
                  "null_positive": sum(a > 0 for a in null),
                  "median_ratio": round(median(real), 5), "null_median_ratio": round(median(null), 5),
                  "median_lag_ms": round(lag, 2), "people_lag_over_1_sample": sum(v > 6.25 for v in lags),
                  "verdict": verdict}))
'''
out = ROOT + "/analyses/4d706999"
open(out + ".py", "w").write(BODY.replace("@DATA@", data))
with tempfile.TemporaryDirectory() as d:
    os.symlink(ROOT + "/sources/data", d + "/data")
    r = subprocess.run([sys.executable, "-I", out + ".py"], cwd=d, capture_output=True, text=True)
print(r.stdout, r.stderr[-800:])
if r.returncode == 0:
    open(out + ".json", "w").write(r.stdout)
