# Does the exit of a NREM bout (REM or wake) depend on how long the bout lasted?
# Primary: bouts whose last epoch is N2, Mantel-Haenszel odds ratio of exit to REM, bout > 5 min
# vs <= 5 min, strata = sleeper x night x clock hour of the exit. 95% CI: bootstrap over sleepers.
# Rule (set before running): failed if CI excludes 1; else void if hi/lo > 4; else held.
import json, random, re
from math import isfinite

TAL = re.compile(rb"\+(\d+(?:\.\d+)?)\x15(\d+(?:\.\d+)?)\x14(Sleep stage .|Movement time)\x14")
NREM = "1234"

def exits(path):
    """(hour of exit since recording start, bout epochs, last stage, last-stage run, to_rem)"""
    seq = {}
    for t, d, s in TAL.findall(open(path, "rb").read()):
        for k in range(round(float(d) / 30)):
            seq[round(float(t) / 30) + k] = "M" if s.startswith(b"M") else s.decode()[-1]
    out, n, run, prev = [], 0, 0, None
    for i in range(min(seq), max(seq) + 1):
        c = seq.get(i, "?")
        c = (prev or "?") if c == "M" else c   # movement time keeps the current state
        if c in NREM:
            n = n + 1 if (prev or "?") in NREM else 1
            run = run + 1 if c == prev else 1
        elif prev is not None and prev in NREM and c in "WR":
            out.append((i // 120, n, prev, run, c == "R"))
        prev = c
    return out

def table(rows, long, blocks=True):
    t = {}
    for night, (h, n, st, run, rem) in rows:
        c = t.setdefault((night, h if blocks else 0), [0, 0, 0, 0])
        c[(0 if long(n, run) else 2) + (0 if rem else 1)] += 1
    num = sum(a * d / (a + b + c + d) for a, b, c, d in t.values())
    den = sum(b * c / (a + b + c + d) for a, b, c, d in t.values())
    return num, den

def ratio(parts):
    n, d = sum(p[0] for p in parts), sum(p[1] for p in parts)
    return n / d if d else float("inf")

def study(people, keep, long, blocks=True, seed=0):
    rng = random.Random(seed)
    P = [[r for r in v if keep(r[1][2])] for v in people.values()]
    T = [table(v, long, blocks) for v in P]
    boot = sorted(ratio([T[rng.randrange(len(T))] for _ in T]) for _ in range(4000))
    raw = {k: [sum(1 for v in P for _, r in v if long(r[1], r[3]) == k and r[4]),
               sum(1 for v in P for _, r in v if long(r[1], r[3]) == k)] for k in (True, False)}
    # null: shuffle destinations inside each stratum
    null = []
    for _ in range(200):
        parts = []
        for v in P:
            g = {}
            for night, r in v:
                g.setdefault((night, r[0] if blocks else 0), []).append(r)
            rows = []
            for (night, _h), rs in g.items():
                dest = [r[4] for r in rs]
                rng.shuffle(dest)
                rows += [(night, r[:4] + (x,)) for r, x in zip(rs, dest)]
            parts.append(table(rows, long, blocks))
        null.append(ratio(parts))
    null.sort()
    f = lambda x: round(x, 2) if isfinite(x) else None
    return {"OR": f(ratio(T)), "ci": [f(boot[100]), f(boot[3899])],
            "to_REM_long": raw[True], "to_REM_short": raw[False],
            "shuffle_null_95": [f(null[5]), f(null[194])]}

def group(tag):
    people = {}
    for u, _ in DATA:
        f = u.rsplit("/", 1)[1]
        if f.startswith(tag):
            people.setdefault(f[:5], []).extend((f, e) for e in exits("data/" + f))
    return people

SC, ST = group("SC"), group("ST")
bout = lambda n, run: n > 10
n2 = lambda s: s == "2"
main = study(SC, n2, bout)
lo, hi = main["ci"]
verdict = "failed" if (hi is not None and hi < 1) or lo > 1 else "void" if hi is None or hi / lo > 4 else "held"
print(json.dumps({
    "verdict": verdict, "people": len(SC), "nights": len({r[0] for v in SC.values() for r in v}),
    "primary_N2_exits": main,
    "whole_night_strata": study(SC, n2, bout, False),
    "all_NREM_exits": study(SC, lambda s: True, bout),
    "N2_run_length_instead_of_bout": study(SC, n2, lambda n, run: run > 10),
    "bout_cut_2min": study(SC, n2, lambda n, run: n > 4),
    "bout_cut_15min": study(SC, n2, lambda n, run: n > 30),
    "telemetry_repeat": study(ST, n2, bout), "telemetry_people": len(ST)}))
