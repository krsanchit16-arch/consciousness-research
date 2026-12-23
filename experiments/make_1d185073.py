"""Writes analyses/1d185073.py (stdlib only) with DATA taken from PhysioNet's own SHA256SUMS."""
import re

BASE = "https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/"
rows = sorted((n, h) for h, n in (l.split() for l in open("sources/data/sleepedfx_sums.txt"))
              if re.search(r"SC4..1.*Hypnogram", n))
data = "DATA = [\n" + "".join('    ("%s%s", "%s"),\n' % (BASE, n, h) for n, h in rows) + "]\n"
body = r'''
import json, math, os, random, re
from collections import Counter

KS = [0.4 + 0.05 * i for i in range(37)]
LA = [math.log(0.3) + i * math.log(2000) / 44 for i in range(45)]
NMAX = 700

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
    runs = []
    for c in seq[sl[0]:sl[-1] + 1]:
        if runs and runs[-1][0] == c:
            runs[-1][1] += 1
        else:
            runs.append([c, 1])
    out = {"N": [], "R": [], "W": []}
    for i, (c, n) in enumerate(runs[:-1]):  # last run is cut by the trim
        if c != "?" and runs[i + 1][0] != "?" and (i == 0 or runs[i - 1][0] != "?"):
            out[c].append(min(n, NMAX))
    return out

def logp(k, la):
    """log P(duration = n), n = 1..NMAX, and cumulative hazard H(n), n = 0..NMAX."""
    a = math.exp(la)
    H = [(n / a) ** k for n in range(NMAX + 1)]
    return [None] + [-H[n - 1] + math.log(-math.expm1(H[n - 1] - H[n]) or 1e-300)
                     for n in range(1, NMAX + 1)], H

TAB = [[logp(k, la) for la in LA] for k in KS]

def peak(y):
    """Max of y on a uniform grid by local parabola: (position, value)."""
    i = max(range(len(y)), key=y.__getitem__)
    if 0 < i < len(y) - 1:
        l, c, r = y[i - 1], y[i], y[i + 1]
        d = l - 2 * c + r
        if d < 0:
            x = 0.5 * (l - r) / d
            return i + x, c - 0.25 * (l - r) * x
    return i, y[i]

def table(d, lo):
    """log-likelihood[k][a] of durations d (all >= lo), left-truncated at lo."""
    h, m = Counter(d), len(d)
    return [[sum(c * lp[n] for n, c in h.items()) + m * H[lo - 1] for lp, H in row] for row in TAB]

def kval(prof):
    return KS[0] + 0.05 * peak(prof)[0]

def k_pooled(Ts):
    return kval([peak([sum(c) for c in zip(*(T[i] for T in Ts))])[1] for i in range(len(KS))])

def k_subject(Ps):  # each sleeper has their own time scale; Ps are profiles over it
    return kval([sum(c) for c in zip(*Ps)])

def profile(T):
    return [peak(r)[1] for r in T]

def pct(v, q):
    v = sorted(v)
    return round(v[int(round(q * (len(v) - 1)))], 2)

def analyse(D, lo, rng):
    D = [[x for x in d if x >= lo] for d in D]
    D = [d for d in D if len(d) >= 3]
    Ts = [table(d, lo) for d in D]
    Ps = [profile(T) for T in Ts]
    bp, bs = [], []
    for _ in range(200):
        i = [rng.randrange(len(D)) for _ in D]
        bp.append(k_pooled([Ts[j] for j in i]))
        bs.append(k_subject([Ps[j] for j in i]))
    null = []
    for _ in range(40):  # memoryless null: same sleepers, same counts, same mean excess
        S = []
        for d in D:
            q = 1 - 1 / (sum(d) / len(d) - lo + 1)
            S.append(profile(table([min(NMAX, lo + (int(math.log(1 - rng.random()) / math.log(q))
                                                    if q > 0 else 0)) for _ in d], lo)))
        null.append(k_subject(S))
    x = sorted(v - lo + 1 for d in D for v in d)
    m = sum(x) / len(x)
    return {"sleepers": len(D), "bouts": len(x), "median_min": (x[len(x) // 2] + lo - 1) / 2,
            "cv": round(math.sqrt(sum((v - m) ** 2 for v in x) / len(x)) / m, 2),
            "k_pooled": round(k_pooled(Ts), 2), "k_pooled_ci": [pct(bp, .025), pct(bp, .975)],
            "k_subject": round(k_subject(Ps), 2), "k_subject_ci": [pct(bs, .025), pct(bs, .975)],
            "k_subject_if_memoryless": [pct(null, 0), pct(null, 1)]}

def hazard(D):
    """Exits per minute at risk, in duration bins (minutes)."""
    x = [v for d in D for v in d]
    out = {}
    for a, b in ((0, 2), (2, 5), (5, 15), (15, 30), (30, 60), (60, 120)):
        risk = sum(min(max(v - 2 * a, 0), 2 * (b - a)) for v in x) / 2
        out["%d-%d" % (a, b)] = round(sum(2 * a < v <= 2 * b for v in x) / risk, 3) if risk else None
    return out

rng = random.Random(0)
B = [bouts("data/" + os.path.basename(u)) for u, _ in DATA]
N, R, W = ([b[c] for b in B] for c in "NRW")
print(json.dumps({"NREM": analyse(N, 1, rng), "NREM_ge5min": analyse(N, 10, rng),
                  "REM": analyse(R, 1, rng), "WAKE": analyse(W, 1, rng),
                  "exit_per_min_NREM": hazard(N), "exit_per_min_REM": hazard(R),
                  "exit_per_min_WAKE": hazard(W)}))
'''
doc = '"""11b07b44: is leaving NREM memoryless? Sleep-EDF Expanded, night 1 of each cassette sleeper.\nDiscrete Weibull shape k: 1 = memoryless, >1 = rising hazard (drift), <1 = falling hazard."""\n'
open("analyses/11b07b44.py", "w").write(doc + data + body)
print(len(rows))
