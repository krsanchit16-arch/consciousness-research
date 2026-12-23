"""python3 experiments/g2_alpha_build.py CLAIM_ID : fetch eegmmidb S001-S040 run 2 (eyes closed),
check published hashes, write analyses/CLAIM_ID.{py,json}, run replicate.py check."""
import hashlib, pathlib, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent.parent
CID = sys.argv[1]
BASE = "https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/"
BODY = r'''
import cmath, json, math, random
from array import array
from statistics import mean, median, stdev

N, FS, M = 8192, 160, 512          # 51.2 s of EEG; envelope resampled at 10 Hz
DF = FS / N
HALF = round(2 / DF)               # band = peak +- 2 Hz
NSURR = 200

def fft(x, sign=-1):
    n = len(x)
    if n == 1:
        return x
    a, b = fft(x[::2], sign), fft(x[1::2], sign)
    t = [cmath.exp(sign * 2j * math.pi * k / n) * b[k] for k in range(n // 2)]
    return [p + q for p, q in zip(a, t)] + [p - q for p, q in zip(a, t)]

def read_oz(path):
    raw = open(path, "rb").read()
    ns, nrec = int(raw[252:256]), int(raw[236:244])
    f = lambda off, w: [raw[256 + ns * off + i * w: 256 + ns * off + (i + 1) * w].decode("latin1").strip()
                        for i in range(ns)]
    labels, spr = f(0, 16), [int(v) for v in f(216, 8)]
    eeg = [i for i in range(ns) if "Annot" not in labels[i]]
    assert len(eeg) == 64 and {spr[i] for i in eeg} == {FS}
    oz = next(i for i in eeg if labels[i].strip(".").lower() == "oz")
    d = array("h", raw[256 * (ns + 1): 256 * (ns + 1) + 2 * sum(spr) * nrec])
    start = [sum(spr[:i]) for i in range(ns)]
    out = []
    for r in range(nrec):
        b = r * sum(spr)
        ch = {i: d[b + start[i]: b + start[i] + FS] for i in eeg}
        car = [sum(c) / 64 for c in zip(*ch.values())]
        out += [p - q for p, q in zip(ch[oz], car)]
    return out[FS: FS + N]

def g2(coef):
    """coef: complex spectrum on 2*HALF+1 bins -> global g2 and mean g2 within 5-s windows."""
    z = [0j] * M
    for j, c in enumerate(coef):
        z[(j - HALF) % M] = c
    rho = [abs(v) ** 2 for v in fft(z, 1)][10:-10]      # drop 1 s at each edge
    f = lambda r: mean(v * v for v in r) / mean(r) ** 2
    return f(rho), mean(f(rho[i:i + 50]) for i in range(0, len(rho) - 49, 50))

def analyse(x, rng):
    m = mean(x)
    X = fft([complex(v - m) for v in x])
    P = [abs(c) ** 2 for c in X[:N // 2]]
    w = round(0.25 / DF)
    sm = lambda k: mean(P[k - w:k + w + 1]) * k         # x f flattens the 1/f background
    k0 = max(range(round(7.5 / DF), round(12.5 / DF) + 1), key=sm)
    flank = mean(P[k] * k for lo, hi in ((5, 6), (14, 16)) for k in range(round(lo / DF), round(hi / DF)))
    amp = [abs(c) for c in X[k0 - HALF:k0 + HALF + 1]]
    real = g2(X[k0 - HALF:k0 + HALF + 1])
    s = [g2([cmath.rect(a, rng.uniform(0, 2 * math.pi)) for a in amp]) for _ in range(NSURR)]
    return {"f0": k0 * DF, "ratio": sm(k0) / flank, "g2": real[0], "g2s": mean(v[0] for v in s),
            "gap": real[0] - mean(v[0] for v in s), "gap5s": real[1] - mean(v[1] for v in s),
            "above": sum(v[0] >= real[0] for v in s) / NSURR}

def synth(rng, ordered):                               # Stuart-Landau (ordered) or damped noise
    z, dt, out = 1 + 0j, 1 / FS / 4, []
    rot, sd = cmath.exp(2j * math.pi * 10 * dt), math.sqrt(dt)
    for i in range(4 * (N + 800)):
        g = 5 * (1 - abs(z) ** 2) if ordered else -5
        z = (z + g * z * dt + sd * complex(rng.gauss(0, 0.7), rng.gauss(0, 0.7))) * rot
        if i % 4 == 0:
            out.append(z.real)
    return out[-N:]

def ci(d):
    m, e = mean(d), stdev(d) / math.sqrt(len(d)) * 2.05  # t(.975), df about 25-39
    return [round(v, 3) for v in (m, m - e, m + e)]

rng = random.Random(1)
ctl = {o: [analyse(synth(rng, o), rng)["gap"] for _ in range(12)] for o in (True, False)}
R = [analyse(read_oz("data/" + u.split("/")[-1]), rng) for u, _ in DATA]
A = [r for r in R if r["ratio"] >= 2]                  # alpha peak present
print(json.dumps({
    "control_gap_ordered": round(mean(ctl[True]), 3), "control_gap_damped": round(mean(ctl[False]), 3),
    "n_all": len(R), "n_alpha": len(A), "median_peak_hz": round(median(r["f0"] for r in A), 2),
    "mean_g2": round(mean(r["g2"] for r in A), 3), "mean_g2_surrogate": round(mean(r["g2s"] for r in A), 3),
    "gap_ci": ci([r["gap"] for r in A]), "gap_5s_ci": ci([r["gap5s"] for r in A]),
    "gap_all_ci": ci([r["gap"] for r in R]),
    "n_gap_negative": sum(r["gap"] < 0 for r in A),
    "n_sig_below": sum(r["above"] >= 0.975 for r in A), "n_sig_above": sum(r["above"] <= 0.025 for r in A)}))
'''
sums = dict(reversed(l.split()) for l in open(ROOT / "sources/data/eegmmidb_sums.txt"))
want = ["S%03d/S%03dR02.edf" % (i, i) for i in range(1, 41)]
def get(p):
    f = ROOT / "sources/data" / p.split("/")[-1]
    if not f.exists():
        subprocess.run([sys.executable, "fetch.py", BASE + p], cwd=ROOT, check=True, capture_output=True, timeout=120)
    assert hashlib.sha256(f.read_bytes()).hexdigest() == sums[p], p
    return f
with ThreadPoolExecutor(6) as ex:
    files = list(ex.map(get, want))
out = ROOT / "analyses" / (CID + ".py")
out.write_text('"""%s: g2 of the Oz alpha envelope vs phase-random surrogates, eegmmidb eyes closed."""\nDATA = [\n' % CID
               + "".join('    ("%s", "%s"),\n' % (BASE + p, sums[p]) for p in want) + "]" + BODY)
with tempfile.TemporaryDirectory() as d:
    (pathlib.Path(d) / "data").mkdir()
    for f in files:
        shutil.copy(f, pathlib.Path(d) / "data")
    r = subprocess.run([sys.executable, "-I", str(out)], cwd=d, capture_output=True, text=True, timeout=500)
print(r.stdout, r.stderr[-600:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    c = subprocess.run([sys.executable, "replicate.py", "check", CID], cwd=ROOT, capture_output=True, text=True)
    print((c.stdout + c.stderr)[-600:])
