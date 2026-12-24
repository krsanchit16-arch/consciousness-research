"""Writes analyses/5cb1844d.py, reusing the declared Sleep-EDF cassette files of 5551cbcf."""
data = [l for l in open("analyses/5551cbcf.py") if l.startswith('    ("https') and "/SC4" in l]
HEAD = '''"""5cb1844d: does REM length predict the NREM that follows it, beyond sleeper type and time of night?
REM period = REM epochs with gaps under 15 min merged; NREM interval = NREM epochs between two periods.
excess = Spearman r within a night minus r with y taken from the same sleeper's other night, same cycle.
fwd: REM_i -> next NREM. back: NREM before REM_i -> REM_i. Last REM of a night is cut by waking: unused in both.
CI resamples sleepers."""
DATA = [
'''
BODY = ''']
import json, os, re
import numpy as np
from scipy.stats import spearmanr

def night(path, shortest):
    """REM period lengths and the NREM lengths between them, in minutes."""
    raw = open(path, "rb").read()
    raw = raw[int(raw[184:192]):]
    s = ""
    for on, dur, lab in re.findall(rb"\\+([\\d.]+)\\x15([\\d.]+)\\x14([^\\x14\\x00]+)\\x14", raw):
        c = {"W": "W", "R": "R", "1": "N", "2": "N", "3": "N", "4": "N"}.get(lab.decode().split()[-1])
        if c:
            s += c * int(round(float(dur) / 30))
    per = []
    for m in re.finditer("R+", s):
        if per and m.start() - per[-1][1] < 30:
            per[-1][1] = m.end()
        else:
            per.append([m.start(), m.end()])
    per = [p for p in per if s[p[0]:p[1]].count("R") >= shortest]
    return ([s[a:b].count("R") / 2 for a, b in per],
            [s[p[1]:q[0]].count("N") / 2 for p, q in zip(per, per[1:])])

def pairs(R, N, way):
    """{cycle: (x, y)}"""
    if way == "fwd":
        return {i: (R[i], N[i]) for i in range(len(N))}
    return {i: (N[i - 1], R[i]) for i in range(1, len(N))}

def rows(shortest, way, plant=0):
    people = {}
    for u, _ in DATA:
        f = os.path.basename(u)
        people.setdefault(f[:5], []).append(pairs(*night("data/" + f, shortest), way))
    out = []
    for v in people.values():
        if len(v) == 2:
            t = [(a[i][0], a[i][1] + plant * a[i][0], b[i][1] + plant * b[i][0])
                 for a, b in (v, v[::-1]) for i in a if i in b]
            out.append(np.array(t).reshape(-1, 3))
    return out

def rs(rw, idx):
    d = np.concatenate([rw[i] for i in idx])
    a, b = spearmanr(d[:, 0], d[:, 1])[0], spearmanr(d[:, 0], d[:, 2])[0]
    return a, b, a - b

def analyse(shortest):
    F, B = rows(shortest, "fwd"), rows(shortest, "back")
    n = len(F)
    rng = np.random.default_rng(0)
    f, b = rs(F, range(n)), rs(B, range(n))
    bt = []
    for _ in range(2000):
        i = rng.integers(0, n, n)
        x, y = rs(F, i)[2], rs(B, i)[2]
        bt.append((x, y, x - y))
    ci = np.percentile(bt, [2.5, 97.5], axis=0).round(3).T.tolist()
    return {"sleepers": n, "pairs_fwd": sum(map(len, F)), "pairs_back": sum(map(len, B)),
            "fwd_same_other_excess": [round(float(v), 3) for v in f], "fwd_excess_ci": ci[0],
            "back_same_other_excess": [round(float(v), 3) for v in b], "back_excess_ci": ci[1],
            "gap": round(float(f[2] - b[2]), 3), "gap_ci": ci[2],
            "planted_fwd_excess": round(float(rs(rows(shortest, "fwd", 1), range(n))[2]), 3)}

main = analyse(1)
main["verdict"] = "held" if main["fwd_excess_ci"][0] > 0 and main["gap_ci"][0] > 0 else "failed"
main["sensitivity_rem_ge_5min"] = analyse(10)
print(json.dumps(main))
'''
open("analyses/5cb1844d.py", "w").write(HEAD + "".join(data) + BODY)
print(len(data))
