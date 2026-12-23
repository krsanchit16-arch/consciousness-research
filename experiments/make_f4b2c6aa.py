"""Writes analyses/f4b2c6aa.py: held-out test, reusing the bout parser of analyses/11b07b44.py unchanged."""
import re

BASE = "https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/"
rows = sorted((n, h) for h, n in (l.split() for l in open("sources/data/sleepedfx_sums.txt"))
              if re.search(r"/(SC4..2|ST7).*Hypnogram", n))
src = open("analyses/11b07b44.py").read()
parser = src[src.index("def bouts"):src.index("def logp")]
body = '''
import json, os, random, re

NMAX = 10 ** 6

''' + parser + '''def exits(x, a, b):
    """(exits, minutes at risk) for durations x (epochs) between a and b minutes."""
    return sum(2 * a < v <= 2 * b for v in x), sum(min(max(v - 2 * a, 0), 2 * (b - a)) for v in x) / 2

def ratio(rows):
    e1, r1, e2, r2 = (sum(c) for c in zip(*rows))
    return (e2 / r2) / (e1 / r1) if e1 and r2 else float("nan")

def result(P, c, rng):
    """Exit rate at 15-60 min over exit rate at 2-15 min; CI resamples people, not bouts."""
    rows = [exits(b[c], 2, 15) + exits(b[c], 15, 60) for b in P]
    t = [sum(v) for v in zip(*rows)]
    boot = sorted(ratio([rows[rng.randrange(len(rows))] for _ in rows]) for _ in range(4000))
    return {"early_exits": t[0], "late_exits": t[2], "early_per_min": round(t[0] / t[1], 4),
            "late_per_min": round(t[2] / t[3], 4), "ratio": round(ratio(rows), 2),
            "ratio_ci": [round(boot[100], 2), round(boot[3899], 2)]}

rng = random.Random(0)
out = {}
for name, tag in (("cassette_night2", "SC"), ("telemetry", "ST")):
    people = {}
    for u, _ in DATA:
        f = os.path.basename(u)
        if f.startswith(tag):
            p = people.setdefault(f[:5], {"N": [], "R": [], "W": []})
            for c, v in bouts("data/" + f).items():
                p[c] += v
    P = list(people.values())
    out[name] = {"people": len(P), "REM": result(P, "R", rng), "NREM": result(P, "N", rng)}
print(json.dumps(out))
'''
doc = '"""f4b2c6aa: held-out test of constant REM exit rate and falling NREM exit rate (Sleep-EDF).\nPredicted: REM ratio CI includes 1 and lies in 0.6-1.6; NREM ratio CI below 0.8."""\n'
data = "DATA = [\n" + "".join('    ("%s%s", "%s"),\n' % (BASE, n, h) for n, h in rows) + "]\n"
open("analyses/f4b2c6aa.py", "w").write(doc + data + body)
print(len(rows))
