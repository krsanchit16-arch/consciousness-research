# Least number of memoryless hidden states outside REM that could give the spread of REM gaps.
# A gap that has already lasted 15 min has a remaining time X that is still phase-type with the same
# n states, so CV^2(X) >= 1/n (Aldous & Shepp 1987); in 30-s steps CV^2 >= 1/n - 1/mean (Telek 2000).
# n_min = 1 / (CV^2 + 1/mean). Mixing sleepers raises CV, so it only lowers n_min.
# Only gaps starting within 4 h of sleep onset, so morning rarely cuts them off; cut-off ones are counted.
# Rule: held if the 95% CI (sleeper bootstrap) of n_min lies above 2, else failed;
# void if over 5% of the gaps that passed 15 min never ended in REM.
import json, random, re

TAL = re.compile(rb"\+(\d+(?:\.\d+)?)\x15(\d+(?:\.\d+)?)\x14(Sleep stage .|Movement time)\x14")
T0, START = 30, 480

def gaps(path):
    """(remaining epochs past T0, ended in REM) for gaps longer than T0"""
    seq = {}
    for t, d, s in TAL.findall(open(path, "rb").read()):
        for k in range(round(float(d) / 30)):
            seq[round(float(t) / 30) + k] = "M" if s.startswith(b"M") else s.decode()[-1]
    s = [seq.get(i, "?") for i in range(min(seq), max(seq) + 1)]
    onset = next(i for i, c in enumerate(s) if c in "1234R")
    out, n, start, prev = [], None, 0, "?"
    for i, c in enumerate(s + ["?"]):
        c = prev if c == "M" else c
        if c in "R?":
            if n and n > T0 and start - onset <= START:
                out.append((n - T0, c == "R"))
            n = 0 if c == "R" else None
        elif n is not None:
            start = i if n == 0 else start
            n += 1
        prev = c
    return out

def nmin(x):
    m = sum(x) / len(x)
    v = sum((a - m) ** 2 for a in x) / (len(x) - 1)
    return 1 / (v / m ** 2 + 1 / m)

def study(tag, seed=0):
    rng, people = random.Random(seed), {}
    for u, _ in DATA:
        f = u.rsplit("/", 1)[1]
        if f.startswith(tag):
            people.setdefault(f[:5], []).extend(gaps("data/" + f))
    P = [[g for g, r in v if r] for v in people.values()]
    x = [g for v in P for g in v]
    cut = sum(not r for v in people.values() for _, r in v)
    boot = sorted(nmin([g for _ in P for g in P[rng.randrange(len(P))]]) for _ in range(4000))
    return {"people": sum(bool(v) for v in P), "gaps": len(x), "never_ended_in_REM": cut,
            "mean_gap_min": round((sum(x) / len(x) + T0) / 2, 1), "longest_min": (max(x) + T0) / 2,
            "n_min": round(nmin(x), 2), "ci": [round(boot[100], 2), round(boot[3899], 2)]}

a, b = study("SC"), study("ST")
v = "void" if a["never_ended_in_REM"] > .05 * (a["gaps"] + a["never_ended_in_REM"]) else \
    "held" if a["ci"][0] > 2 else "failed"
print(json.dumps({"verdict": v, "cassette": a, "telemetry": b}))
