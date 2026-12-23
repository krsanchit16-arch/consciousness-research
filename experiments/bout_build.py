"""Write analyses/1d185073.py (DATA = first night of every Sleep-EDF cassette subject), run it, save json."""
import json, re, shutil, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import replicate as rp

BASE = "https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/"
first = {}
for l in sorted(open(ROOT / "sources/data/sleepedf_sums.txt"), key=lambda l: l.split()[-1]):
    h, n = l.split()
    if m := re.fullmatch(r"sleep-cassette/SC4(\d\d)\d\w\w-Hypnogram\.edf", n):
        first.setdefault(m[1], (BASE + n, h))
data = list(first.values())

BODY = '''
import json, math, random, re
KS = [0.3 + 0.04 * i for i in range(46)]

def bouts(path):
    """(epochs, ended) for each run of N1-N4; ended=0 if cut by an unscored epoch."""
    st, raw = [], open(path, "rb").read()
    for d, s in re.findall(rb"\\+\\d+\\x15(\\d+)\\x14(?:Sleep stage |Movement tim)(.)", raw):
        st += [s.decode()] * (int(d) // 30)
    out, n = [], 0
    for s in st + ["?"]:
        if s in "1234" or (s == "e" and n):   # movement time does not end a bout
            n += 1
        elif n:
            out.append((n, int(s in "WR")))
            n = 0
    return out

def profile(b):
    """Log-likelihood on the grid KS, discrete Weibull S(t)=exp(-lam t^k), lam maximised out."""
    cnt = {}
    for x in b:
        cnt[x] = cnt.get(x, 0) + 1
    res = []
    for k in KS:
        rows = [((n - 1) ** k, n ** k, e, c) for (n, e), c in cnt.items()]
        def ll(u):
            lam, s = math.exp(u), 0.0
            for a, z, e, c in rows:
                s += c * (-lam * a + math.log(max(-math.expm1(-lam * (z - a)), 1e-300)) if e else -lam * z)
            return s
        lo, hi = -12.0, 2.0
        g = 0.6180339887
        x1, x2 = hi - g * (hi - lo), lo + g * (hi - lo)
        f1, f2 = ll(x1), ll(x2)
        for _ in range(22):
            if f1 < f2:
                lo, x1, f1 = x1, x2, f2
                x2 = lo + g * (hi - lo); f2 = ll(x2)
            else:
                hi, x2, f2 = x2, x1, f1
                x1 = hi - g * (hi - lo); f1 = ll(x1)
        res.append(max(f1, f2))
    return res

def khat(ps):
    t = [sum(c) for c in zip(*ps)]
    i = min(max(t.index(max(t)), 1), len(KS) - 2)
    a, b, c = t[i - 1:i + 2]
    return KS[i] + 0.04 * 0.5 * (a - c) / (a - 2 * b + c)

rng = random.Random(0)
B = [b for b in (bouts("data/" + u.split("/")[-1]) for u, _ in DATA) if sum(e for _, e in b) >= 5]
P = [profile(b) for b in B]
boot = sorted(khat([P[rng.randrange(len(P))] for _ in P]) for _ in range(1000))
null = []
for _ in range(4):   # memoryless bouts, same counts and per-subject exit rates: what k comes back?
    S = []
    for b in B:
        h = sum(e for _, e in b) / sum(n for n, _ in b)
        S.append(profile([(1 + int(math.log(1 - rng.random()) / math.log(1 - h)), 1) for _ in b]))
    null.append(khat(S))
allb = [x for b in B for x in b]
haz = {}
for lo, hi in ((1, 2), (3, 10), (11, 40), (41, 9999)):
    risk = sum(max(0, min(n, hi) - lo + 1) for n, _ in allb)
    haz["%d-%d" % (lo, hi)] = round(sum(e for n, e in allb if lo <= n <= hi) / risk, 4)
print(json.dumps({"subjects": len(B), "bouts": len(allb), "k_stratified": round(khat(P), 3),
    "k_ci95": [round(boot[24], 3), round(boot[974], 3)], "k_pooled": round(khat([profile(allb)]), 3),
    "k_under_memoryless_null": [round(v, 3) for v in null], "exit_hazard_per_30s_by_epoch": haz}))
'''
head = '''"""Test of 1d185073: hazard of leaving NREM. A bout = N1-N4 epochs until W or REM. Discrete
Weibull shape k shared by all subjects, separate scale per subject (mixing subjects would push
k down). 95% CI by subject bootstrap. Predicted: CI above 1. Memoryless escape: k=1."""
'''
script = rp.ANALYSES / "1d185073.py"
script.write_text(head + "DATA = [\n" + "".join(f'    ("{u}", "{h}"),\n' for u, h in data) + "]" + BODY)
with ThreadPoolExecutor(8) as ex:
    got = list(ex.map(lambda d: rp.obtain(*d), data))
if bad := [w for _, w in got if w]:
    sys.exit(bad[0])
work = Path(tempfile.mkdtemp())
(work / "data").mkdir()
for (u, _), (f, _) in zip(data, got):
    (work / "data" / u.split("/")[-1]).symlink_to(f)
shutil.copy(script, work / "analysis.py")
out, why = rp.run_once(script, work, {"PATH": "/usr/bin:/bin", "HOME": str(work), "PYTHONHASHSEED": "0"})
shutil.rmtree(work)
if why:
    sys.exit(why)
(rp.ANALYSES / "1d185073.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out))
