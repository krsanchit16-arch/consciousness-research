"""Writes analyses/5551cbcf.py: net circulation among wake, NREM and REM (detailed-balance test)."""
BASE = "https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/"
rows = sorted((n, h) for h, n in (l.split() for l in open("sources/data/sleepedfx_sums.txt"))
              if n.endswith("Hypnogram.edf"))
data = "DATA = [\n" + "".join('    ("%s%s", "%s"),\n' % (BASE, n, h) for n, h in rows) + "]\n"
body = r'''import json, math, os, random, re

def runs(path, shortest):
    """State sequence (W, N, R) from the last wake before sleep to the first wake after it.
    Unscored epochs are skipped; runs under `shortest` epochs are absorbed into the previous run."""
    raw = open(path, "rb").read()
    raw = raw[int(raw[184:192]):]
    seq = []
    for on, dur, lab in re.findall(rb"\+([\d.]+)\x15([\d.]+)\x14([^\x14\x00]+)\x14", raw):
        c = {"W": "W", "R": "R", "1": "N", "2": "N", "3": "N", "4": "N"}.get(lab.decode().split()[-1])
        if c:
            seq += [c] * int(round(float(dur) / 30))
    sl = [i for i, c in enumerate(seq) if c != "W"]
    out = []
    for c in seq[sl[0]:sl[-1] + 1]:
        if out and out[-1][0] == c:
            out[-1][1] += 1
        else:
            out.append([c, 1])
    s = ["W"]
    for c, n in out:
        if n >= shortest and c != s[-1]:
            s.append(c)
    return s + ["W"] * (s[-1] != "W")

def count(s):
    n = {a + b: 0 for a in "WNR" for b in "WNR" if a != b}
    for a, b in zip(s, s[1:]):
        n[a + b] += 1
    # the path is closed, so all three edges must carry the same net current
    assert n["NR"] - n["RN"] == n["RW"] - n["WR"] == n["WN"] - n["NW"]
    return n

def analyse(tag, shortest, rng):
    people = {}
    for u, _ in DATA:
        f = os.path.basename(u)
        if f.startswith(tag):
            people.setdefault(f[:5], []).append(count(runs("data/" + f, shortest)))
    J = [sum(n["NR"] - n["RN"] for n in v) / len(v) for v in people.values()]
    boot = sorted(sum(J[rng.randrange(len(J))] for _ in J) / len(J) for _ in range(4000))
    m = sum(J) / len(J)
    flips = sum(abs(sum(x * rng.choice((-1, 1)) for x in J)) >= abs(sum(J)) - 1e-9 for _ in range(4000))
    nights = [n for v in people.values() for n in v]
    t = {k: sum(n[k] for n in nights) for k in nights[0]}
    f, b = t["NR"] * t["RW"] * t["WN"], t["RN"] * t["WR"] * t["NW"]
    tot = (t["NR"] - t["RN"]) / len(nights)
    return {"people": len(J), "nights": len(nights), "transitions": t, "J_per_night": round(m, 2),
            "J_ci": [round(boot[100], 2), round(boot[3899], 2)], "p_time_reversal": round((flips + 1) / 4001, 5),
            "people_J_pos_zero_neg": [sum(x > 0 for x in J), sum(x == 0 for x in J), sum(x < 0 for x in J)],
            "entropy_kB_per_night": round(tot * math.log(f / b), 2) if f and b else None}

rng = random.Random(0)
print(json.dumps({name + "_" + lab: analyse(tag, k, rng)
                  for name, tag in (("cassette", "SC"), ("telemetry", "ST"))
                  for lab, k in (("all", 1), ("runs_ge_2min", 4))}))
'''
doc = '''"""5551cbcf: detailed balance test. J = net loops NREM -> REM -> wake -> NREM per night.
Equilibrium predicts mean J = 0. CI resamples people; p from reversing each person's nights at random.
entropy: J ln(product of forward / product of backward counts), embedded three-state Markov estimate."""
'''
open("analyses/5551cbcf.py", "w").write(doc + data + body)
print(len(rows))
