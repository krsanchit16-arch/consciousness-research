"""python3 experiments/nrem_memory_build.py CLAIM_ID : does NREM depth survive a brief waking?
Same Sleep-EDF hypnograms as analyses/1d185073.py (already in sources/data)."""
import pathlib, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
CID = sys.argv[1]
src = (ROOT / "analyses/1d185073.py").read_text()
head = src[src.index("DATA = ["):src.index("import json")]
BODY = r'''import json, random, re
from statistics import median
LONG, EARLY = 20, 10                                   # epochs of 30 s: 10 min, 5 min
GAPS = {"short": (1, 4), "long": (5, 120)}

def pairs(path):
    """(previous NREM bout length, wake gap, ended within EARLY) for NREM-wake-NREM sequences."""
    st, raw = [], open(path, "rb").read()
    for d, s in re.findall(rb"\+\d+\x15(\d+)\x14(?:Sleep stage |Movement tim)(.)", raw):
        st += [s.decode()] * (int(d) // 30)
    runs = []
    for s in st:
        g = "N" if s in "1234" else s
        if g == "e" and runs:
            g = runs[-1][0]                            # movement time stays in the current run
        if runs and runs[-1][0] == g:
            runs[-1][1] += 1
        else:
            runs.append([g, 1])
    out = []
    for a, w, b, nxt in zip(runs, runs[1:], runs[2:], runs[3:] + [["?", 0]]):
        if a[0] == "N" and w[0] == "W" and b[0] == "N" and (nxt[0] in "WR" or b[1] > EARLY):
            out.append((a[1], w[1], b[1] <= EARLY))
    return out

def rr(S, gap):
    """Mantel-Haenszel risk ratio, long vs short previous bout, stratified by sleeper."""
    lo, hi = GAPS[gap]
    num = den = 0.0
    for p in S:
        L = [e for n, w, e in p if lo <= w <= hi and n >= LONG]
        s = [e for n, w, e in p if lo <= w <= hi and n < LONG]
        if L and s:
            num += sum(L) * len(s) / (len(L) + len(s))
            den += sum(s) * len(L) / (len(L) + len(s))
    return num / den if den else float("nan")

S = [pairs("data/" + u.split("/")[-1]) for u, _ in DATA]
rng = random.Random(0)
boot = []
for _ in range(3000):
    b = [S[rng.randrange(len(S))] for _ in S]
    x, y = rr(b, "short"), rr(b, "long")
    if x == x and y == y and y > 0:
        boot.append((x, y, x / y))
def ci(i, point):
    v = sorted(t[i] for t in boot)
    return [round(q, 3) for q in (point, v[int(0.025 * len(v))], v[int(0.975 * len(v))])]
a, b = rr(S, "short"), rr(S, "long")
allp = [x for p in S for x in p]
cells = {}
for g, (lo, hi) in GAPS.items():
    for nm, f in (("prev_long", lambda n: n >= LONG), ("prev_short", lambda n: n < LONG)):
        e = [x[2] for x in allp if lo <= x[1] <= hi and f(x[0])]
        cells[g + "_gap_" + nm] = [sum(e), len(e)]
print(json.dumps({"sleepers": len(S), "pairs": len(allp), "median_gap_epochs": median(x[1] for x in allp),
    "rr_short_gap": ci(0, a), "rr_long_gap": ci(1, b), "ratio_short_over_long": ci(2, a / b),
    "boot_ok": len(boot), "ended_early_of_n": cells}))
'''
out = ROOT / "analyses" / (CID + ".py")
out.write_text('"""%s: does NREM depth carry over a brief waking?"""\n' % CID + head + BODY)
with tempfile.TemporaryDirectory() as d:
    (pathlib.Path(d) / "data").mkdir()
    for url in re.findall(r'"(https[^"]+)"', head):
        shutil.copy(ROOT / "sources/data" / url.split("/")[-1], pathlib.Path(d) / "data")
    r = subprocess.run([sys.executable, "-I", str(out)], cwd=d, capture_output=True, text=True, timeout=300)
print(r.stdout, r.stderr[-600:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    c = subprocess.run([sys.executable, "replicate.py", "check", CID], cwd=ROOT, capture_output=True, text=True)
    print((c.stdout + c.stderr)[-600:])
