# Is night wakefulness a well (constant exit rate) or a scale-free excursion (exit rate ~ 1/age)?
# Exit rate per epoch h = c_i * age^s, own c_i for each sleeper. Conditioning on each sleeper's
# number of exits removes c_i, so differences between sleepers cannot fake a falling rate.
# s = 0: one barrier. s = -1: random walk in depth. Ages 2-30 min, 78 sleepers, both nights.
# Wake bout = run of W after sleep; cut off by a gap, the record end, or 30 min -> censored.
# Movement time is merged into the current state. Stdlib only.
import json, random, re
from collections import defaultdict
from math import log, exp

rng = random.Random(0)
TAL = re.compile(rb"\+(\d+(?:\.\d+)?)\x15(\d+(?:\.\d+)?)\x14(Sleep stage .|Movement time)\x14")
LO, HI, NB = 4, 60, 2000                      # epochs of 30 s
GRID = [round(-2.5 + .02 * i, 2) for i in range(176)]   # -2.5 .. 1.0

def bouts(path):
    seq, end = [], None                       # [state, epochs]; X = gap
    for t, d, s in TAL.findall(open(path, "rb").read()):
        t, d = float(t), float(d)
        n = round(d / 30)
        if s.endswith(b"?") or (end is not None and abs(t - end) > 1):
            seq.append(["X", 0])
        end = t + d
        if s.endswith(b"?") or n == 0:
            continue
        c = s[-1:]
        if s.startswith(b"Move"):
            k = seq[-1][0] if seq and seq[-1][0] != "X" else "W"
        else:
            k = "N" if c in b"1234" else c.decode()
        if seq and seq[-1][0] == k:
            seq[-1][1] += n
        else:
            seq.append([k, n])
    seq.append(["X", 0])
    return [(b[0], b[1], c[0] != "X") for a, b, c in zip(seq, seq[1:], seq[2:])
            if a[0] != "X" and b[0] != "X"]   # (state, length, exit seen)

def table(bs):
    risk, ex = [0] * (HI + 1), [0] * (HI + 1)
    for n, seen in bs:
        for t in range(LO, min(n, HI) + 1):
            risk[t] += 1
        if seen and LO <= n <= HI:
            ex[n] += 1
    return risk, ex

def curve(tab):                               # conditional log-likelihood on GRID
    risk, ex = tab
    d = sum(ex)
    if not d:
        return [0.0] * len(GRID)
    a = sum(e * log(t) for t, e in enumerate(ex) if e)
    return [s * a - d * log(sum(r * t ** s for t, r in enumerate(risk) if r)) for s in GRID]

def best(cs):
    tot = [sum(v) for v in zip(*cs)]
    return GRID[tot.index(max(tot))]

def fit(groups):
    tabs = [table(g) for g in groups]
    cs = [curve(t) for t in tabs]
    bs = sorted(best(rng.choices(cs, k=len(cs))) for _ in range(NB))
    pool = tuple([sum(v) for v in zip(*[t[k] for t in tabs])] for k in (0, 1))
    # age x exit rate = local slope of the survival curve on log-log axes
    slope = {}
    for lo, hi in ((4, 7), (8, 15), (16, 30), (31, 60)):
        r = sum(pool[0][lo:hi + 1])
        slope["%g-%gmin" % (lo / 2, hi / 2)] = round(
            sum(t * e for t, e in enumerate(pool[1]) if lo <= t <= hi) / r, 3) if r else None
    return {"exits": sum(pool[1]), "s": best(cs), "s_pooled": best([curve(pool)]),
            "s_ci95": [bs[int(.025 * NB)], bs[int(.975 * NB)]], "age_x_rate": slope}

def fake(groups, s):                          # planted: same bout counts, h = c * age^s
    out = []
    for g in groups:
        c = rng.uniform(.5, 1.5) * (1.0 if s else .08)
        o = []
        for _ in g:
            t = LO
            while t <= HI and rng.random() >= c * t ** s:
                t += 1
            o.append((t, t <= HI))
        out.append(o)
    return out

by = {k: defaultdict(list) for k in "WNR"}
for u, _ in DATA:
    f = u.rsplit("/", 1)[1]
    for k, n, seen in bouts("data/" + f):
        by[k][f[3:5]].append((n, seen))
wake = list(by["W"].values())
out = {"sleepers": len(wake), "wake": fit(wake), "nrem": fit(list(by["N"].values())),
       "rem": fit(list(by["R"].values()))}
out["control_barrier"] = fit(fake(wake, 0))["s_ci95"]
out["control_walk"] = fit(fake(wake, -1))["s_ci95"]
lo, hi = out["wake"]["s_ci95"]
out["verdict"] = "held" if -1.3 <= lo and hi <= -.7 else "failed"
print(json.dumps(out))
