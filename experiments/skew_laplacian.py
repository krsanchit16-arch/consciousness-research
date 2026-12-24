"""Can one fitted delay per Laplacian site remove timing skew that is per electrode? Balanced surrogates of S041-S052 R02."""
import os
from statistics import median
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(ROOT + "/analyses/e9795639.py").read()
g = {}
exec(src[src.index("import array"):src.index("rng = random.Random(0)")], g)
LEFT = {"FC3": "F3 C3 FC1 FC5", "FC5": "F5 C5 FC3 FT7", "C3": "FC3 CP3 C1 C5", "C5": "FC5 CP5 C3 T7",
        "CP3": "C3 P3 CP1 CP5", "CP5": "C5 P5 CP3 TP7", "P3": "CP3 PO3 P1 P5", "P5": "CP5 PO7 P3 P7"}
M = str.maketrans("1357", "2468")
sites = [(k.lower(), v.lower().split()) for k, v in LEFT.items()]
sites += [(k.translate(M), [c.translate(M) for c in v]) for k, v in sites]
g["CH"] = CH = sorted({c for k, v in sites for c in [k] + v})
rng = g["random"].Random(0)

def lap(x):
    X = dict(zip(CH, x))
    out = []
    for k, v in sites:
        y = [a - (p + q + r + s) / 4 for a, p, q, r, s in zip(X[k], *(X[c] for c in v))]
        s = (sum(a * a for a in y) / len(y)) ** .5
        out.append([a / s for a in y])
    return out

def skew(x):
    out = []
    for c in x:
        f = rng.random()  # delay of 0 to 1 sample
        out.append([(1 - f) * a + f * b for a, b in zip(c, c[1:])])
    return out

R = {"no skew": [], "skew per site, after Laplacian": [], "skew per electrode, before Laplacian": [], "per electrode, no Laplacian": []}
for i in range(41, 53):
    x, fs = g["load"](ROOT + "/sources/data/S%03dR02.edf" % i)
    z = g["shifted"](g["band"](x, fs), rng)
    s = skew(z)
    for k, y in zip(R, (lap(z), skew(lap(z)), lap(s), s)):
        R[k].append(g["stat"](y, fs)[0])
for k, v in R.items():
    print(k, "| positive %d/%d | median leftover %.5f" % (sum(a > 0 for a in v), len(v), median(v)))
