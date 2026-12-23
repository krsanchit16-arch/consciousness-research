"""Stdlib port of ews_sleep_template.py: writes analyses/1fbefb92.py, runs it once, saves the json."""
import json, shutil, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import replicate as rp

script = rp.ANALYSES / "1fbefb92.py"
data, why = rp.declared_data(script.read_text())
if why:
    sys.exit(why)
HEAD = '''"""Test of 1fbefb92 (critical slowing before layer jumps), Sleep-EDF, 20 sleepers, one night each.
Windows, controls and rule fixed before any recording was opened; later ported to stdlib, still
unopened (1-s Hann DFT power instead of a Butterworth filter, bootstrap instead of t intervals).
Jumps: W->sleep and N2->(W or REM); old state constant 330 s, new state held 60 s.
Signal: log power in 1-s bins, Pz-Oz 8-12 Hz and Fpz-Cz 1-4 Hz.
Indicators: lag-1 autocorrelation and log variance after linear detrending, window [-180,-30] s
minus [-330,-180] s. Control: same statistic in the same state with no change for 300 s after.
Effect = jump minus control per sleeper; mean, 95% CI by sleeper bootstrap.
Primary: alpha at sleep onset, delta at N2 exit. Predicted: both indicators' CIs above 0."""
'''
BODY = '''
import array, json, math, random, re

N = 100
HANN = [0.5 - 0.5 * math.cos(2 * math.pi * i / N) for i in range(N)]
BASIS = {f: [[h * g(2 * math.pi * f * i / N) for i, h in enumerate(HANN)] for g in (math.cos, math.sin)]
         for f in (1, 2, 3, 4, 8, 9, 10, 11, 12)}
BANDS = (("alpha", "EEG Pz-Oz", (8, 9, 10, 11, 12)), ("delta", "EEG Fpz-Cz", (1, 2, 3, 4)))

def mean(v):
    return sum(v) / len(v)

def read(psg, hyp):
    raw = open("data/" + psg, "rb").read()
    ns, nrec, start = int(raw[252:256]), int(raw[236:244]), int(raw[184:192])
    fld = lambda off, w: [raw[256 + off * ns + i * w:256 + off * ns + (i + 1) * w].decode("latin1").strip()
                          for i in range(ns)]
    lab, spr, secs = fld(0, 16), [int(v) for v in fld(216, 8)], int(float(raw[244:252]))
    rec, sig = 2 * sum(spr), []
    for _, name, _ in BANDS:
        i = lab.index(name)
        assert spr[i] == N * secs
        o, a = start + 2 * sum(spr[:i]), array.array("h")
        for r in range(nrec):
            a.frombytes(raw[o + r * rec:o + r * rec + 2 * spr[i]])
        sig.append(a)
    st = ["?"] * (nrec * secs)
    for a, d, s in re.findall(rb"\\+(\\d+)\\x15(\\d+)\\x14Sleep stage (.)\\x14", open("data/" + hyp, "rb").read()):
        for i in range(int(a), min(int(a) + int(d), len(st))):
            st[i] = s.decode()
    return sig, "".join(st)

def power(sig, freqs, lo, hi):
    out = {}
    for t in range(lo, hi):
        x = list(map(float, sig[t * N:t * N + N]))
        out[t] = math.log(sum(math.sumprod(x, b) ** 2 for f in freqs for b in BASIS[f]) + 1.0)
    return out

def indicators(x):
    n, m = len(x), mean(x)
    c = (n - 1) / 2
    b = sum((i - c) * (v - m) for i, v in enumerate(x)) / (n * (n * n - 1) / 12)
    r = [v - m - b * (i - c) for i, v in enumerate(x)]
    v = math.sumprod(r, r)
    return math.sumprod(r[:-1], r[1:]) / v, math.log(v / n)

def stat(p, t):
    a, b = (indicators([p[i] for i in range(t + u, t + u + 150)]) for u in (-180, -330))
    return a[0] - b[0], a[1] - b[1]

def subject(psg, hyp):
    sig, st = read(psg, hyp)
    sl = [i for i, s in enumerate(st) if s in "1234R"]
    lo, hi = max(sl[0] - 3600, 330), min(sl[-1] + 3600, len(st) - 300)
    P = [power(s, b[2], lo - 330, hi + 60) for s, b in zip(sig, BANDS)]
    res = {}
    for key, pre, post in (("sleep_onset", "W", "1234R"), ("n2_exit", "2", "WR")):
        jumps, ctrl = [], []
        for t in range(lo // 30 * 30 + 30, hi, 30):
            if st[t - 330:t] != pre * 330:
                continue
            if all(s in post for s in st[t:t + 60]):
                jumps.append(t)
            elif st[t:t + 300] == pre * 300:
                ctrl.append(t)
        if jumps and len(ctrl) >= 3:
            row = []
            for p in P:
                J, C = [stat(p, t) for t in jumps], [stat(p, t) for t in ctrl]
                row.append([mean([j[k] for j in J]) - mean([c[k] for c in C]) for k in (0, 1)] + [mean(
                    [mean([p[i] for i in range(t + 30, t + 60)]) - mean([p[i] for i in range(t - 60, t - 30)])
                     for t in jumps])])
            res[key] = (len(jumps), len(ctrl), row)
    return res

rng = random.Random(0)
def ci(v):
    b = sorted(mean([v[rng.randrange(len(v))] for _ in v]) for _ in range(4000))
    return [round(x, 4) for x in (mean(v), b[99], b[3899])]

names = [u.split("/")[-1] for u, _ in DATA]
R = [subject(names[i], names[i + 1]) for i in range(0, len(names), 2)]
out = {"recordings": len(R)}
for key in ("sleep_onset", "n2_exit"):
    r = [q[key] for q in R if key in q]
    out[key] = {"sleepers": len(r), "jumps": sum(q[0] for q in r), "controls": sum(q[1] for q in r)}
    for i, b in enumerate(BANDS):
        for k, lab in enumerate(("dAC1", "dlogvar", "level_shift")):
            out[key][b[0] + "_" + lab] = ci([q[2][i][k] for q in r])
print(json.dumps(out))
'''
script.write_text(HEAD + "DATA = [\n" + "".join(f'    ("{u}", "{h}"),\n' for u, h in data) + "]" + BODY)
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
(rp.ANALYSES / "1fbefb92.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out))
