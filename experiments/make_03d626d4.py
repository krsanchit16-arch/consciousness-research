"""Writes analyses/03d626d4.py: NREM exit rate by scored stage and time since NREM began."""
src = open("analyses/f4b2c6aa.py").read()
data = src[src.index("DATA = ["):src.index("import json")]
body = r'''import json, os, random, re

def epochs(path):
    """(stage, epochs since NREM began, left NREM next?) for every epoch of completed NREM bouts."""
    raw = open(path, "rb").read()
    raw = raw[int(raw[184:192]):]
    seq = []
    for on, dur, lab in re.findall(rb"\+([\d.]+)\x15([\d.]+)\x14([^\x14\x00]+)\x14", raw):
        s = lab.decode().split()[-1]
        c = {"W": "W", "R": "R", "1": "1", "2": "2", "3": "3", "4": "3"}.get(s, "?")
        if s == "time":  # movement time: keep the previous state
            c = seq[-1] if seq else "?"
        seq += [c] * int(round(float(dur) / 30))
    out, i = [], 0
    while i < len(seq):
        j = i
        while j < len(seq) and seq[j] in "123":
            j += 1
        if j > i and j < len(seq) and seq[j] in "WR" and (i == 0 or seq[i - 1] in "WR"):
            out += [(seq[m], m - i + 1, m == j - 1) for m in range(i, j)]
        i = max(j, i + 1)
    return out

def counts(E, stages):
    """[early exits, early minutes, late exits, late minutes]; early 2-15 min, late 15-60 min."""
    c = [0, 0.0, 0, 0.0]
    for s, t, x in E:
        if s in stages and 4 < t <= 120:
            k = 0 if t <= 30 else 2
            c[k] += x
            c[k + 1] += 0.5
    return c

def ratio(rows):
    a, b, c, d = (sum(v) for v in zip(*rows))
    return (c / d) / (a / b) if a and d else float("nan")

rng = random.Random(0)
P = {}
for u, _ in DATA:
    f = os.path.basename(u)
    P.setdefault(f[:5], []).extend(epochs("data/" + f))
P = list(P.values())
out = {"people": len(P)}
for name, st in (("N1", "1"), ("N2", "2"), ("N3", "3"), ("all", "123")):
    rows = [counts(E, st) for E in P]
    t = [sum(v) for v in zip(*rows)]
    boot = sorted(ratio([rows[rng.randrange(len(rows))] for _ in rows]) for _ in range(4000))
    out[name] = {"exits": t[0] + t[2], "exit_per_min": round((t[0] + t[2]) / (t[1] + t[3]), 4),
                 "early_per_min": round(t[0] / t[1], 4), "late_per_min": round(t[2] / t[3], 4),
                 "ratio": round(ratio(rows), 2), "ratio_ci": [round(boot[100], 2), round(boot[3899], 2)]}
print(json.dumps(out))
'''
doc = '"""03d626d4: is the falling NREM exit rate explained by scored stage? CI resamples people.\nPredicted: N2 ratio late/early CI inside 0.8-1.25, and exit rate N1 > N2 > N3."""\n'
open("analyses/03d626d4.py", "w").write(doc + data + body)
