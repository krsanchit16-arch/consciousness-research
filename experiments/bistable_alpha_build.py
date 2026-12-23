"""python3 experiments/bistable_alpha_build.py CLAIM_ID : bistable vs varying-gain envelope law,
eegmmidb S041-S080 run 2. Reuses the EDF reader and FFT text of analyses/e8f3e372.py."""
import hashlib, pathlib, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent.parent
CID = sys.argv[1]
BASE = "https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/"
old = (ROOT / "analyses/e8f3e372.py").read_text()
SHARED = old[old.index("import cmath"):old.index("def g2(")]
BODY = r'''def envelope(x):
    m = mean(x)
    X = fft([complex(v - m) for v in x])
    P = [abs(c) ** 2 for c in X[:N // 2]]
    w = round(0.25 / DF)
    sm = lambda k: mean(P[k - w:k + w + 1]) * k
    k0 = max(range(round(7.5 / DF), round(12.5 / DF) + 1), key=sm)
    flank = mean(P[k] * k for lo, hi in ((5, 6), (14, 16)) for k in range(round(lo / DF), round(hi / DF)))
    z = [0j] * M
    for j in range(-HALF, HALF + 1):
        z[j % M] = X[k0 + j]
    rho = [abs(v) ** 2 for v in fft(z, 1)][10:-10]
    m = mean(rho)
    return sm(k0) / flank, [max(v / m, 1e-6) for v in rho]

def fit_bistable(x, kfree=True):
    """EM: p Exp(m1) + (1-p) Gamma(k, mean m2), k in [1, 50]. Returns log density."""
    best = None
    for hi in (1.0, 2.0, 3.5):
        p, m1, m2, k = 0.5, 0.3, hi, 3.0 if kfree else 1.0
        for _ in range(60):
            c = k * math.log(k / m2) - math.lgamma(k)
            r = []
            for v in x:
                a = p / m1 * math.exp(-v / m1)
                b = (1 - p) * math.exp(c + (k - 1) * math.log(v) - k * v / m2)
                r.append(a / (a + b) if a + b > 0 else 0.0)
            s1 = sum(r); s2 = len(x) - s1
            p = min(0.95, max(0.05, s1 / len(x)))
            m1 = max(0.02, sum(a * v for a, v in zip(r, x)) / max(s1, 1e-9))
            m2 = max(0.02, sum((1 - a) * v for a, v in zip(r, x)) / max(s2, 1e-9))
            if kfree:
                s = math.log(m2) - sum((1 - a) * math.log(v) for a, v in zip(r, x)) / max(s2, 1e-9)
                s = max(s, 1e-3)
                k = min(50.0, max(1.0, (3 - s + math.sqrt((s - 3) ** 2 + 24 * s)) / (12 * s)))
        c = k * math.log(k / m2) - math.lgamma(k)
        ld = (lambda v, p=p, m1=m1, m2=m2, k=k, c=c: math.log(max(1e-300,
              p / m1 * math.exp(-v / m1) + (1 - p) * math.exp(c + (k - 1) * math.log(v) - k * v / m2))))
        L = sum(map(ld, x))
        if best is None or L > best[0]:
            best = (L, ld, k)
    return best[1], best[2]

def fit_lomax(x):
    best = None
    for i in range(80):
        lam = math.exp(-2 + 0.12 * i)
        al = len(x) / sum(math.log1p(v / lam) for v in x)
        L = len(x) * math.log(al / lam) - (al + 1) * sum(math.log1p(v / lam) for v in x)
        if best is None or L > best[0]:
            best = (L, lam, al)
    _, lam, al = best
    return lambda v: math.log(al / lam) - (al + 1) * math.log1p(v / lam)

def compare(rho):
    """Held-out log-likelihood gain per sample: bistable minus Lomax, bistable minus two exponentials."""
    A = [v for i, v in enumerate(rho) if (i // 50) % 2 == 0]
    B = [v for i, v in enumerate(rho) if (i // 50) % 2 == 1]
    d, e, ks = [], [], []
    for tr, te in ((A, B), (B, A)):
        g, k = fit_bistable(tr)
        g2, _ = fit_bistable(tr, False)
        h = fit_lomax(tr)
        d.append(mean(g(v) - h(v) for v in te))
        e.append(mean(g(v) - g2(v) for v in te))
        ks.append(k)
    return mean(d), mean(e), mean(ks)

def synth(rng, bistable):
    z, u, dt, out = 0.5 + 0j, 0.0, 1 / FS / 4, []
    rot, sd = cmath.exp(2j * math.pi * 10 * dt), math.sqrt(dt)
    for i in range(4 * (N + 800)):
        q = abs(z) ** 2
        g = 6 * (-1 + 4.4 * q - 3.4 * q * q) if bistable else -5
        z = (z + g * z * dt + 0.9 * sd * complex(rng.gauss(0, 0.7), rng.gauss(0, 0.7))) * rot
        u += -u * dt / 2 + 0.6 * sd * rng.gauss(0, 1)      # slow log-gain, time constant 2 s
        if i % 4 == 0:
            out.append(z.real * (1 if bistable else math.exp(u)))
    return out[-N:]

def ci(d):
    m, e = mean(d), stdev(d) / math.sqrt(len(d)) * 2.05
    return [round(v, 4) for v in (m, m - e, m + e)]

rng = random.Random(2)
ctl = {b: [compare(envelope(synth(rng, b))[1])[0] for _ in range(20)] for b in (True, False)}
R = [envelope(read_oz("data/" + u.split("/")[-1])) for u, _ in DATA]
C = [compare(r[1]) for r in R if r[0] >= 2]
g2s = [mean(v * v for v in r[1]) for r in R if r[0] >= 2]
print(json.dumps({
    "control_bistable_ci": ci(ctl[True]), "control_varying_gain_ci": ci(ctl[False]),
    "n_all": len(R), "n_alpha": len(C), "mean_g2": round(mean(g2s), 3),
    "gain_vs_lomax_ci": ci([c[0] for c in C]), "n_bistable_wins": sum(c[0] > 0 for c in C),
    "gain_vs_two_exp_ci": ci([c[1] for c in C]), "median_k": round(median(c[2] for c in C), 2),
    "median_gain_vs_lomax": round(median(c[0] for c in C), 4)}))
'''
sums = dict(reversed(l.split()) for l in open(ROOT / "sources/data/eegmmidb_sums.txt"))
want = ["S%03d/S%03dR02.edf" % (i, i) for i in range(41, 81)]
def get(p):
    f = ROOT / "sources/data" / p.split("/")[-1]
    if not f.exists():
        subprocess.run([sys.executable, "fetch.py", BASE + p], cwd=ROOT, check=True, capture_output=True, timeout=120)
    assert hashlib.sha256(f.read_bytes()).hexdigest() == sums[p], p
    return f
with ThreadPoolExecutor(6) as ex:
    files = list(ex.map(get, want))
out = ROOT / "analyses" / (CID + ".py")
out.write_text('"""%s: bistable vs varying-gain law for the Oz alpha envelope, eegmmidb eyes closed."""\nDATA = [\n' % CID
               + "".join('    ("%s", "%s"),\n' % (BASE + p, sums[p]) for p in want) + "]\n" + SHARED + BODY)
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
