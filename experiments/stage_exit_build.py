"""Write analyses/848834c2.py (same DATA as 1d185073), run it once, save the json."""
import json, shutil, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import replicate as rp

data, why = rp.declared_data((rp.ANALYSES / "1d185073.py").read_text())
if why:
    sys.exit(why)
BODY = '''
import json, random, re

def epochs(path):
    """(stage, late, half, run, exit) per NREM epoch. late: bout age > 5 min. run: epochs so far
    in the current stage. exit: next epoch is W or REM. Epochs before an unscored one are dropped."""
    st, raw = [], open(path, "rb").read()
    for d, s in re.findall(rb"\\+\\d+\\x15(\\d+)\\x14(?:Sleep stage |Movement tim)(.)", raw):
        st += [s.decode().replace("4", "3")] * (int(d) // 30)
    st = [s for s in st if s != "e"]   # movement time does not end a bout
    sl = [i for i, s in enumerate(st) if s in "123R"]
    mid = (sl[0] + sl[-1]) / 2
    out, age, run = [], 0, 0
    for i, s in enumerate(st[:-1]):
        if s not in "123":
            age = run = 0
            continue
        run = run + 1 if i and st[i - 1] == s else 1
        age += 1
        if st[i + 1] != "?":
            out.append((s, age > 10, i > mid, run, st[i + 1] in "WR"))
    return out

def terms(ep, stages, minrun):
    """One sleeper's Mantel-Haenszel numerator, denominator, and [exits, epochs] early/late."""
    num = den = 0.0
    tot = [0, 0, 0, 0]
    for half in (False, True):
        c = [0, 0, 0, 0]
        for s, late, h, run, x in ep:
            if s in stages and h == half and run >= minrun:
                c[2 * late] += x
                c[2 * late + 1] += 1
        n = c[1] + c[3]
        if n:
            num += c[2] * c[1] / n
            den += c[0] * c[3] / n
        tot = [a + b for a, b in zip(tot, c)]
    return num, den, tot

rng = random.Random(0)
E = [epochs("data/" + u.split("/")[-1]) for u, _ in DATA]
out = {"subjects": len(E)}
for key, stages, minrun in (("all_NREM", "123", 1), ("N1", "1", 1), ("N2_primary", "2", 1),
                            ("N2_at_least_2min_into_stage", "2", 4), ("N3", "3", 1)):
    T = [terms(e, stages, minrun) for e in E]
    rr = lambda ts: sum(t[0] for t in ts) / max(sum(t[1] for t in ts), 1e-9)
    boot = sorted(rr([T[rng.randrange(len(T))] for _ in T]) for _ in range(2000))
    tot = [sum(t[2][i] for t in T) for i in range(4)]
    out[key] = {"rate_ratio": round(rr(T), 3), "ci95": [round(boot[49], 3), round(boot[1949], 3)],
                "exits_epochs_early": tot[:2], "exits_epochs_late": tot[2:]}
print(json.dumps(out))
'''
head = '''"""Test of 848834c2: given the current stage, does the rate of leaving NREM (to W or REM) depend
on bout age (>5 min vs <=5 min)? Mantel-Haenszel ratio over sleeper x half-night strata, 95% CI by
sleeper bootstrap. Primary: N2. CI inside 0.8-1.25: stage explains it. Wholly below 0.8: memory
beyond stage. The other rows are secondary."""
'''
script = rp.ANALYSES / "848834c2.py"
script.write_text(head + "DATA = [\n" + "".join(f'    ("{u}", "{h}"),\n' for u, h in data) + "]" + BODY)
work = Path(tempfile.mkdtemp())
(work / "data").mkdir()
for u, h in data:
    f, why = rp.obtain(u, h)
    if why:
        sys.exit(why)
    (work / "data" / u.split("/")[-1]).symlink_to(f)
shutil.copy(script, work / "analysis.py")
out, why = rp.run_once(script, work, {"PATH": "/usr/bin:/bin", "HOME": str(work), "PYTHONHASHSEED": "0"})
shutil.rmtree(work)
if why:
    sys.exit(why)
(rp.ANALYSES / "848834c2.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out))
print(rp.check("848834c2"))
