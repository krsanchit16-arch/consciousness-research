# Do neighbouring NREM bouts share a hidden depth? (Sleep-EDF cassette, both nights)
# If each bout is memoryless given its depth and neighbours share that depth, then
# P(X>a, Y>a) = P(one bout > 2a). If depths are unrelated it is P(X>a) P(Y>a).
# share = (joint - product) / (P(>2a) - product): 1 = fully shared, 0 = unrelated.
# NREM bout = run of N1-N3 up to wake/REM; pairs are successive bouts with < 60 min between.
# Movement time is merged into the current state; unscored gaps break the sequence. Stdlib only.
import json, random, re
from collections import defaultdict
from math import exp

rng = random.Random(0)
TAL = re.compile(rb"\+(\d+(?:\.\d+)?)\x15(\d+(?:\.\d+)?)\x14(Sleep stage .|Movement time)\x14")
AGES = {"2min": 4, "5min": 10, "10min": 20}   # in 30-s epochs
NB = 2000

def pairs(path):
    seq, end = [], None                       # [state, epochs], state in N, O (other), X (gap)
    for t, d, s in TAL.findall(open(path, "rb").read()):
        t, d = float(t), float(d)
        n = round(d / 30)
        if s.endswith(b"?") or (end is not None and abs(t - end) > 1):
            seq.append(["X", 0])
        end = t + d
        if s.endswith(b"?") or n == 0:
            continue
        if s.startswith(b"Move"):
            k = seq[-1][0] if seq and seq[-1][0] != "X" else "O"
        else:
            k = "N" if s[-1:] in b"1234" else "O"
        if seq and seq[-1][0] == k:
            seq[-1][1] += n
        else:
            seq.append([k, n])
    return [(a[1], c[1]) for a, b, c in zip(seq, seq[1:], seq[2:])
            if a[0] == "N" and b[0] == "O" and b[1] < 120 and c[0] == "N"]

def counts(ps, a):
    return (len(ps), sum(x > a and y > a for x, y in ps),
            sum(x > a for x, _ in ps), sum(y > a for _, y in ps),
            sum((x > 2 * a) + (y > 2 * a) for x, y in ps) / 2)

def share(c):
    n, j, x, y, d = c
    return (j / n - x * y / n / n) / (d / n - x * y / n / n)

def analyse(groups, a):
    cs = [counts(g, a) for g in groups]
    tot = [sum(v) for v in zip(*cs)]
    bs = []
    for _ in range(NB):
        bs.append(share([sum(v) for v in zip(*rng.choices(cs, k=len(cs)))]))
    bs.sort()
    n, j, x, y, d = tot
    return {"P_one_over_a": round((x + y) / 2 / n, 3), "P_both_over_a": round(j / n, 3),
            "if_unrelated": round(x * y / n / n, 3), "if_shared": round(d / n, 3),
            "share": round(share(tot), 3),
            "share_ci95": [round(bs[int(.025 * NB)], 3), round(bs[int(.975 * NB)], 3)]}

def fake(shared):
    # controls: depth redrawn per pair (shared) or per bout; rate gamma(0.6), mean 0.12/epoch
    out = []
    for g in groups:
        o = []
        for _ in g:
            r = rng.gammavariate(0.6, 0.2)
            r2 = r if shared else rng.gammavariate(0.6, 0.2)
            o.append(tuple(1 + int(min(rng.expovariate(1) / max(q, 1e-9), 1e6)) for q in (r, r2)))
        out.append(o)
    return out

by = defaultdict(list)
for u, _ in DATA:
    f = u.rsplit("/", 1)[1]
    by[f[3:5]] += pairs("data/" + f)
groups = [g for g in by.values() if g]
out = {"sleepers": len(groups), "pairs": sum(map(len, groups))}
out["data"] = {k: analyse(groups, a) for k, a in AGES.items()}
for name, sh in (("control_shared", True), ("control_unrelated", False)):
    r = analyse(fake(sh), AGES["5min"])
    out[name] = [r["share"], r["share_ci95"]]
print(json.dumps(out))
