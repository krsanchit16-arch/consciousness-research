# Held-out test of the free-walk exponent on Sleep-EDF telemetry nights: fetch, build, run, write json.
import os, re, subprocess, sys, tempfile
cid = re.search(r"\b[0-9a-f]{8}\b", open("experiments/phys1_half_id.txt").read()).group()
ents = re.findall(r'"(https?://[^"]+sleep-telemetry/ST[^"]+)",\s*"([0-9a-f]{64})"', open("analyses/f4b2c6aa.py").read())
parser = open("experiments/phys1_wake_body.py").read().split("def table")[0].split("import json", 1)[1]
BODY = '''
# S(t) ~ t^-alpha for wake bouts after sleep, aged 1-60 min; own sleeper = resampling unit.
def ll(bs, a):
    L = 0.0
    for n, seen in bs:
        L += log((n - 1) ** -a - n ** -a) if seen and n <= 120 else -a * log(min(n, 120))
    return L
AL = [round(.01 * i, 2) for i in range(5, 200)]
by = defaultdict(list)
for u, _ in DATA:
    f = u.rsplit("/", 1)[1]
    by[f[3:5]] += [(n, s) for k, n, s in bouts("data/" + f) if k == "W" and n >= 2]
cs = [[ll(g, a) for a in AL] for g in by.values()]
def best(c):
    t = [sum(v) for v in zip(*c)]
    return AL[t.index(max(t))]
bs = sorted(best(rng.choices(cs, k=len(cs))) for _ in range(NB))
lo, hi = bs[int(.025 * NB)], bs[int(.975 * NB)]
print(json.dumps({"sleepers": len(cs), "bouts": sum(map(len, by.values())), "alpha": best(cs),
    "ci95": [lo, hi], "verdict": "held" if .35 <= lo <= .5 <= hi <= .65 else "failed"}))
'''
open(f"analyses/{cid}.py", "w").write(
    "# Night-wake survival in 22 new sleepers: does it fall as t^-1/2, as a free walk's return time does?\n"
    "DATA = [\n" + "".join(f'    ("{u}", "{s}"),\n' for u, s in ents) + "]\nimport json" + parser + BODY)
with tempfile.TemporaryDirectory() as d:
    os.mkdir(d + "/data")
    for u, _ in ents:
        f = u.rsplit("/", 1)[1]
        if not os.path.exists("sources/data/tel_" + f):
            subprocess.run([sys.executable, "fetch.py", u, "tel_" + f], capture_output=True)
        os.symlink(os.path.abspath("sources/data/tel_" + f), d + "/data/" + f)
    r = subprocess.run([sys.executable, os.path.abspath(f"analyses/{cid}.py")], cwd=d, capture_output=True, text=True)
if r.returncode:
    sys.exit(cid + r.stderr[-300:])
open(f"analyses/{cid}.json", "w").write(r.stdout)
print(cid, r.stdout)
