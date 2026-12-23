# Are sleep and wake bout lengths memoryless within a night? (Sleep-EDF cassette, night 1)
# Night = longest stretch from sleep onset to final waking with no wake gap > 60 min.
# Movement time is merged into the current state; an unscored gap splits the recording.
# Null: geometric bouts (30 s epochs) with each night's own count and mean. Stdlib only.
import json, random, re
from math import log, log1p
from statistics import mean, stdev

rng = random.Random(0)
TAL = re.compile(rb"\+(\d+(?:\.\d+)?)\x15(\d+(?:\.\d+)?)\x14(Sleep stage .|Movement time)\x14")
MINB, NS = 8, 2000

def night(path):
    runs, seg, end = [], [], None          # seg: list of [is_wake, epochs]
    for t, d, s in TAL.findall(open(path, "rb").read()):
        t, n = float(t), round(float(d) / 30)
        if s.endswith(b"?") or (end is not None and abs(t - end) > 1):
            runs.append(seg)
            seg = []
        end = t + float(d)
        if s.endswith(b"?") or n == 0:
            continue
        w = (seg[-1][0] if seg else True) if s.startswith(b"Move") else s.endswith(b"W")
        if seg and seg[-1][0] == w:
            seg[-1][1] += n
        else:
            seg.append([w, n])
    runs.append(seg)
    parts = []
    for seg in runs:
        cur = []
        for w, n in seg:
            if w and n > 120:
                parts.append(cur)
                cur = []
            else:
                cur.append((w, n))
        parts.append(cur)
    best = max(parts, key=lambda p: sum(n for w, n in p if not w))
    while best and best[0][0]:
        best = best[1:]
    while best and best[-1][0]:
        best = best[:-1]
    return [n for w, n in best if not w], [n for w, n in best if w]

def cv(x):
    return stdev(x) / mean(x)

def geom(p):
    return 1 if p >= 1 else 1 + int(log(1.0 - rng.random()) / log1p(-p))

def test(bouts):
    b = [x for x in bouts if len(x) >= MINB and mean(x) > 1]
    obs, one = mean(cv(x) for x in b), mean(x.count(1) / len(x) for x in b)
    sims = sorted(mean(cv([geom(len(x) / sum(x)) for _ in x]) for x in b) for _ in range(NS))
    lo, hi = sims[int(.025 * NS)], sims[int(.975 * NS)]
    return {"nights": len(b), "bouts": sum(map(len, b)),
            "mean_bout_min": round(mean(mean(x) for x in b) / 2, 2),
            "cv": round(obs, 3), "memoryless_cv_95": [round(lo, 3), round(hi, 3)],
            "one_epoch_share": round(one, 3),
            "memoryless_one_epoch_share": round(mean(len(x) / sum(x) for x in b), 3),
            "memoryless_rejected": not lo <= obs <= hi}

R = [night("data/" + u.rsplit("/", 1)[1]) for u, _ in DATA]
print(json.dumps({"files": len(R), "sleep": test([r[0] for r in R]),
                  "wake": test([r[1] for r in R])}))
