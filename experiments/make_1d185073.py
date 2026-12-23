"""Writes analyses/1d185073.py with the DATA list taken from PhysioNet's own SHA256SUMS."""
import re

BASE = "https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/"
rows = sorted((n, h) for h, n in (l.split() for l in open("sources/data/sleepedfx_sums.txt"))
              if re.search(r"SC4..1.*Hypnogram", n))
data = "DATA = [\n" + "".join('    ("%s%s", "%s"),\n' % (BASE, n, h) for n, h in rows) + "]\n"
body = r'''
import json, os, re
import numpy as np

KS = np.arange(0.30, 2.501, 0.01)
AS = np.geomspace(0.3, 600, 140)
NMAX = 1000

def bouts(path):
    """Completed bouts, in 30 s epochs, between the first and last sleep epoch."""
    raw = open(path, "rb").read()
    raw = raw[int(raw[184:192]):]
    seq = []
    for on, dur, lab in re.findall(rb"\+([\d.]+)\x15([\d.]+)\x14([^\x14\x00]+)\x14", raw):
        s = lab.decode().split()[-1]
        c = {"W": "W", "R": "R", "1": "N", "2": "N", "3": "N", "4": "N"}.get(s, "?")
        if s == "time":  # movement time: keep the previous state
            c = seq[-1] if seq else "?"
        seq += [c] * int(round(float(dur) / 30))
    sl = [i for i, c in enumerate(seq) if c in "NR"]
    seq = seq[sl[0]:sl[-1] + 1]
    runs = []
    for c in seq:
        if runs and runs[-1][0] == c:
            runs[-1][1] += 1
        else:
            runs.append([c, 1])
    out = {"N": [], "R": [], "W": []}
    for i, (c, n) in enumerate(runs[:-1]):  # last run is cut by the trim
        if c != "?" and runs[i + 1][0] != "?" and (i == 0 or runs[i - 1][0] != "?"):
            out[c].append(n)
    return out

n = np.arange(NMAX + 1)
H = (n[None, None, :] / AS[None, :, None]) ** KS[:, None, None]
LP = -H[:, :, :-1] + np.log(-np.expm1(-(H[:, :, 1:] - H[:, :, :-1])) + 1e-300)  # log P(n+1)

def table(d, lo):
    """log-likelihood on the (k, a) grid, durations >= lo epochs, left-truncated."""
    d = np.asarray([x for x in d if x >= lo], int)
    return LP[:, :, d - 1].sum(2) + len(d) * H[:, :, lo - 1]

def k_pooled(T):
    return KS[T.sum(0).max(1).argmax()]

def k_subject(T):  # each sleeper has their own time scale
    return KS[T.max(2).sum(0).argmax()]

def analyse(D, lo, rng):
    D = [d for d in D if sum(x >= lo for x in d) >= 3]
    T = np.array([table(d, lo) for d in D])
    idx = [rng.integers(0, len(D), len(D)) for _ in range(500)]
    q = lambda f: [round(float(v), 2) for v in np.percentile([f(T[i]) for i in idx], [2.5, 97.5])]
    null = []
    for _ in range(40):  # memoryless null with the same sleepers, counts and mean excess
        S = []
        for d in D:
            e = np.array([x for x in d if x >= lo])
            p = 1 / (e.mean() - lo + 1)
            S.append(table(np.minimum(lo - 1 + rng.geometric(p, len(e)), NMAX), lo))
        null.append(k_subject(np.array(S)))
    x = np.array([v for d in D for v in d if v >= lo])
    return {"sleepers": len(D), "bouts": len(x), "median_min": float(np.median(x)) / 2,
            "cv": round(float((x - lo + 1).std() / (x - lo + 1).mean()), 2),
            "k_pooled": round(float(k_pooled(T)), 2), "k_pooled_ci": q(k_pooled),
            "k_subject": round(float(k_subject(T)), 2), "k_subject_ci": q(k_subject),
            "k_subject_if_memoryless": [round(float(v), 2) for v in (min(null), max(null))]}

def hazard(D):
    """Exit probability per minute in duration bins (minutes)."""
    x = np.array([v for d in D for v in d])
    out = {}
    for a, b in ((0, 2), (2, 5), (5, 15), (15, 30), (30, 60), (60, 120)):
        risk = np.clip(x - 2 * a, 0, 2 * (b - a)).sum() / 2
        out["%d-%d" % (a, b)] = round(float(((x > 2 * a) & (x <= 2 * b)).sum() / risk), 3) if risk else None
    return out

rng = np.random.default_rng(0)
B = [bouts("data/" + os.path.basename(u)) for u, _ in DATA]
N, R, W = ([b[c] for b in B] for c in "NRW")
print(json.dumps({"NREM": analyse(N, 1, rng), "NREM_ge5min": analyse(N, 10, rng),
                  "REM": analyse(R, 1, rng), "WAKE": analyse(W, 1, rng),
                  "exit_per_min_NREM": hazard(N), "exit_per_min_REM": hazard(R),
                  "exit_per_min_WAKE": hazard(W)}))
'''
doc = '"""1d185073: is leaving NREM memoryless? Sleep-EDF Expanded, night 1 of each cassette sleeper.\nDiscrete Weibull shape k: 1 = memoryless, >1 = rising hazard (drift), <1 = falling hazard."""\n'
open("analyses/1d185073.py", "w").write(doc + data + body)
print(len(rows))
