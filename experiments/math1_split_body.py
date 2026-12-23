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

# share = (joint - product) / (P(>2a) - product), as in 8236e878. Split of its numerator:
# sleeper part = joint expected if bouts are re-paired at random within each sleeper;
# neighbour part = what is left (n/(n-1) corrects for re-pairing a bout with its own partner).
def split(cs):
    n, j, x, y, d = [sum(v) for v in zip(*cs)]
    base = d - x * y / n
    nb = sum((c[1] - c[2] * c[3] / c[0]) * c[0] / (c[0] - 1) for c in cs)
    total = (j - x * y / n) / base
    return total, nb / base, nb / base / total

def analyse(groups, a):
    cs = [counts(g, a) for g in groups]
    bs = list(zip(*(split(rng.choices(cs, k=len(cs))) for _ in range(NB))))
    out = {}
    for name, v, b in zip(("total", "neighbour", "neighbour_fraction"), split(cs), bs):
        b = sorted(b)
        out[name] = [round(v, 3), round(b[int(.025 * NB)], 3), round(b[int(.975 * NB)], 3)]
    return out

def control():  # depth fixed per sleeper: neighbour part should be 0
    out = []
    for g in groups:
        r = max(rng.gammavariate(0.6, 0.2), 1e-6)
        out.append([tuple(1 + int(min(rng.expovariate(r), 1e6)) for _ in "xy") for _ in g])
    return out

by = defaultdict(list)
for u, _ in DATA:
    f = u.rsplit("/", 1)[1]
    by[f[3:5]] += pairs("data/" + f)
groups = [g for g in by.values() if len(g) > 1]
out = {"sleepers": len(groups), "pairs": sum(map(len, groups))}
out["data"] = {k: analyse(groups, a) for k, a in AGES.items()}
c = analyse(control(), AGES["5min"])
out["control_sleeper_only"] = {k: c[k] for k in ("total", "neighbour")}
print(json.dumps(out))
