"""Writes analyses/8a96bd81.py: Onsager symmetry of waking alpha power between sites."""
import re

BASE = "https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/"
rows = {}
for l in open("sources/data/eegmmidb_sums.txt"):
    m = re.search(r"\b([0-9a-f]{64})\b.*?(S\d{3}/S\d{3}R02\.edf)\s*$", l)
    if m:
        rows[m[2]] = m[1]
data = "DATA = [\n" + "".join('    ("%s%s", "%s"),\n' % (BASE, n, h) for n, h in sorted(rows.items())) + "]\n"
body = r'''import json, array, cmath, math, os, random
from operator import mul

F0, FS, STEP, SF = 10.0, 160, 10, 1.5  # centre Hz, sampling Hz, decimation, Gaussian half-width Hz
ST = FS / (2 * math.pi * SF)
W = int(3.5 * ST)
KER = [math.exp(-0.5 * (k / ST) ** 2) * cmath.exp(-2j * math.pi * F0 * k / FS) for k in range(-W, W + 1)]
KR, KI = [k.real for k in KER], [k.imag for k in KER]

def read(path, want):
    b = open(path, "rb").read()
    hb, nrec, dur, ns = int(b[184:192]), int(b[236:244]), float(b[244:252]), int(b[252:256])
    lab = [b[256 + 16 * i:272 + 16 * i].decode().strip().strip(".").upper() for i in range(ns)]
    spr = [int(b[256 + 216 * ns + 8 * i:264 + 216 * ns + 8 * i]) for i in range(ns)]
    off = [sum(spr[:i]) for i in range(ns)]
    a = array.array("h")
    a.frombytes(b[hb:hb + 2 * nrec * sum(spr)])
    out = {}
    for w in want:
        i = lab.index(w)
        if spr[i] / dur != FS:
            return None
        x = [v for r in range(nrec) for v in a[r * sum(spr) + off[i]:r * sum(spr) + off[i] + spr[i]]]
        while x and x[-1] == 0:  # zero padding at the end of some files
            x.pop()
        out[w] = x
    n = min(len(x) for x in out.values())
    return {w: [v - sum(x[:n]) / n for v in x[:n]] for w, x in out.items()}

def rho(x):
    """Alpha power |z|^2, 16 values per second; the filter is symmetric in time."""
    out = []
    for t in range(W, len(x) - W, STEP):
        s = x[t - W:t + W + 1]
        out.append(sum(map(mul, KR, s)) ** 2 + sum(map(mul, KI, s)) ** 2)
    return out

def z(v):
    m = sum(v) / len(v)
    s = math.sqrt(sum((a - m) ** 2 for a in v) / len(v))
    return [(a - m) / s for a in v]

def lead(p, q):
    """Mean over lags 1/16..1 s of corr(p(t), q(t+lag)) - corr(q(t), p(t+lag)); > 0 if p leads q."""
    p, q, d = z(p), z(q), 0.0
    for k in range(1, 17):
        n = len(p) - k
        d += sum(p[i] * q[i + k] - q[i] * p[i + k] for i in range(n)) / n
    return d / 16

def summary(v, rng):
    b = sorted(sum(v[rng.randrange(len(v))] for _ in v) / len(v) for _ in range(4000))
    return {"mean": round(sum(v) / len(v), 4), "ci": [round(b[100], 4), round(b[3899], 4)],
            "positive": sum(x > 0 for x in v)}

rng = random.Random(0)
res = {k: [] for k in ("Oz_leads_Fz", "Oz_leads_Fz_log", "C3_leads_C4", "Oz_leads_Fz_planted")}
for u, _ in DATA:
    x = read("data/" + os.path.basename(u), ("OZ", "FZ", "C3", "C4"))
    if x is None or len(x["OZ"]) < 40 * FS:
        continue
    o, f = x["OZ"], x["FZ"]
    ro, rf = rho(o), rho(f)
    res["Oz_leads_Fz"].append(lead(ro, rf))
    res["Oz_leads_Fz_log"].append(lead([math.log(v + 1e-9) for v in ro], [math.log(v + 1e-9) for v in rf]))
    res["C3_leads_C4"].append(lead(rho(x["C3"]), rho(x["C4"])))
    g = 0.5 * math.sqrt(sum(v * v for v in f) / sum(v * v for v in o))
    res["Oz_leads_Fz_planted"].append(lead(ro, rho([v + g * (o[i - 16] if i >= 16 else 0) for i, v in enumerate(f)])))
print(json.dumps({"people": len(res["C3_leads_C4"]), **{k: summary(v, rng) for k, v in res.items()}}))
'''
doc = '''"""8a96bd81: Onsager symmetry of alpha power rho at two sites, eyes closed (eegmmidb run 2).
Equilibrium predicts lead = 0. Planted control: Fz + a 100 ms delayed copy of Oz at half Fz's size."""
'''
open("analyses/8a96bd81.py", "w").write(doc + data + body)
print(len(rows))
