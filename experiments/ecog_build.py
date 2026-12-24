"""usage: ecog_build.py CLAIM_ID order|budget -> writes analyses/CLAIM_ID.py and .json, prints the result.
Stdlib only: numpy is not importable by the interpreter that runs the replicator."""
import json, pathlib, subprocess, sys

HEAD = '''import cmath, csv, json, math, random
from array import array
from multiprocessing import Pool
from statistics import mean, median, pvariance

def read(path):
    """Clean ECoG electrodes (good, not seizure-onset, not resected), block-averaged to ~64 Hz, common-average ref."""
    raw = open(path, "rb").read()
    hb, nrec, ns = int(raw[184:192]), int(raw[236:244]), int(raw[252:256])
    f = lambda off, w: [raw[256 + ns * off + i * w: 256 + ns * off + (i + 1) * w].decode("latin1").strip() for i in range(ns)]
    lab, spr = f(0, 16), [int(v) for v in f(216, 8)]
    pmin, pmax, dmin, dmax = ([float(v) for v in f(o, 8)] for o in (104, 112, 120, 128))
    tsv = csv.DictReader(open(path.replace("_ieeg.edf", "_channels.tsv"), encoding="utf-8"), delimiter="\\t")
    ok = {r["name"].strip() for r in tsv if r["status"] == "good" and r["status_description"] == "n/a"}
    d, tot = array("h", raw[hb:hb + 2 * nrec * sum(spr)]), sum(spr)
    out = []
    for i in range(ns):
        if lab[i] not in ok or "Annot" in lab[i]:
            continue
        s, v = sum(spr[:i]), array("h")
        for r in range(nrec):
            v.extend(d[r * tot + s: r * tot + s + spr[i]])
        fs0 = spr[i] / float(raw[244:252]); q = round(fs0 / 64)
        g = (pmax[i] - pmin[i]) / (dmax[i] - dmin[i]) / q
        x = [g * a for a in map(sum, zip(*[v[k::q] for k in range(q)]))]
        m = mean(x); x = [a - m for a in x]
        if any(x):
            out.append(x)
    car = [sum(c) / len(out) for c in zip(*out)]
    return [[a - b for a, b in zip(x, car)] for x in out], fs0 / q

FILES = ["data/" + u.split("/")[-1] for u, _ in DATA if u.endswith(".edf")]
'''

ORDER = '''"""Is cortical alpha ordered? Envelope g2 minus phase-random surrogates, ds004100 ECoG."""
@HEAD@
N, M, NS = 16384, 1024, 40                              # ~256 s of signal; envelope at ~4 Hz (its band is 4 Hz wide)
TW = {n: [cmath.exp(-2j * math.pi * k / n) for k in range(n // 2)] for n in (2 ** j for j in range(1, 15))}

def fft(x):
    n = len(x)
    if n == 1:
        return x
    a, b = fft(x[::2]), fft(x[1::2])
    t = [w * v for w, v in zip(TW[n], b)]
    return [p + q for p, q in zip(a, t)] + [p - q for p, q in zip(a, t)]

def g2(c, w):
    """c: complex band spectrum -> global g2, and median g2 within 5-s windows of w points"""
    rho = [abs(v) ** 2 for v in fft(c + [0j] * (M - len(c)))][5:-5]
    f = lambda r: mean(v * v for v in r) / mean(r) ** 2
    return f(rho), median(f(rho[i:i + w]) for i in range(0, len(rho) - w + 1, w))

def gaps(x, fs, rng):
    df = fs / N
    P0 = fft([complex(v) for v in x[:N]])
    P = [abs(c) ** 2 * k * df for k, c in enumerate(P0[:N // 2])]      # x f flattens the 1/f background
    w = round(0.25 / df)
    k0 = max(range(round(7.5 / df), round(12.5 / df) + 1), key=lambda k: sum(P[k - w:k + w + 1]))
    fl = mean(P[round(5 / df):round(6 / df)] + P[round(14 / df):round(16 / df)])
    h = min(round(2 / df), M // 2 - 1)
    c, w5 = P0[k0 - h:k0 + h + 1], round(5 * M * df)
    a = g2(c, w5)
    s = [g2([cmath.rect(abs(v), rng.uniform(0, 2 * math.pi)) for v in c], w5) for _ in range(NS)]
    return dict(ratio=mean(P[k0 - w:k0 + w + 1]) / fl, g2=a[0], gap=a[0] - mean(v[0] for v in s),
                gap5=a[1] - mean(v[1] for v in s), below=all(a[0] < v[0] for v in s))

def synth(ordered, rng, fs=64, sub=4):                  # Stuart-Landau (ordered) or damped noise
    z, dt, out = 1 + 0j, 1 / fs / sub, []
    rot, sd = cmath.exp(2j * math.pi * 10 * dt), math.sqrt(dt) * .7
    for i in range(sub * N):
        z = (z + (5 * (1 - abs(z) ** 2) if ordered else -5) * z * dt + sd * complex(rng.gauss(0, 1), rng.gauss(0, 1))) * rot
        if i % sub == 0:
            out.append(z.real)
    return out

def control(seed):
    rng = random.Random(seed)
    o, d = synth(True, rng), synth(False, rng)
    r = math.sqrt(pvariance(o) / pvariance(d))
    return [gaps(v, 64, rng)["gap"] for v in (o, d, [a + r * b for a, b in zip(o, d)])]

def person(p):
    rng = random.Random(p)
    X, fs = read(p)
    return [gaps(x, fs, rng) for x in X]

def ci(v):
    rng = random.Random(1)
    b = sorted(mean(rng.choices(v, k=len(v))) for _ in range(10000))
    return [round(q, 3) for q in (mean(v), b[250], b[9749])]

if __name__ == "__main__":
    with Pool() as pool:
        ctl = [round(mean(v), 3) for v in zip(*pool.map(control, range(12)))]
        ALL = pool.map(person, FILES, chunksize=1)
    PK = [r for r in ([e for e in R if e["ratio"] >= 2] for R in ALL) if r]
    G = [median(e["gap"] for e in R) for R in PK]
    c, nel = ci(G), sum(map(len, PK))
    print(json.dumps({"control_gap_ordered": ctl[0], "control_gap_damped": ctl[1], "control_gap_ordered_plus_equal_noise": ctl[2],
        "n_people": len(FILES), "n_people_with_peak": len(PK), "n_electrodes": sum(map(len, ALL)), "n_electrodes_with_peak": nel,
        "mean_g2": round(mean(median(e["g2"] for e in R) for R in PK), 3), "gap_ci": c,
        "gap_5s_ci": ci([median(e["gap5"] for e in R) for R in PK]),
        "gap_all_electrodes_ci": ci([median(e["gap"] for e in R) for R in ALL]),
        "people_gap_negative": sum(v < 0 for v in G),
        "share_electrodes_below_all_surrogates": round(sum(e["below"] for R in PK for e in R) / nel, 3),
        "chance_share": round(1 / (NS + 1), 3),
        "verdict": "void" if len(PK) < 8 else "held" if c[2] < 0 else "failed"}))
'''

BUDGET = '''"""Is alpha-band power a conserved budget across cortex? V = var(sum)/sum(var), ds004100 ECoG."""
@HEAD@
def V(p):
    return pvariance([sum(c) for c in zip(*p)]) / sum(pvariance(v) for v in p)

def person(path):
    rng = random.Random(path)
    X, fs = read(path)
    n = round(fs)                                       # 1-s bins, Hann window, DFT at 7..13 Hz
    W = [[.5 * (1 - math.cos(2 * math.pi * t / n)) * cmath.exp(-2j * math.pi * f * t / fs) for t in range(n)] for f in range(7, 14)]
    A = []
    for x in X:
        p = [sum(abs(sum(map(lambda a, b: a * b, w, x[i:i + n]))) ** 2 for w in W) for i in range(0, len(x) - n + 1, n)]
        m = mean(p); A.append([v / m for v in p])
    sh = [rng.sample(v, len(v)) for v in A]
    tot = [mean(c) for c in zip(*sh)]
    return dict(alpha=V(A), alpha_log=V([[math.log(v) for v in r] for r in A]), shuffled=V(sh),
                planted=V([[v / (.5 + .5 * t) for v, t in zip(r, tot)] for r in sh]), electrodes=len(A))

if __name__ == "__main__":
    with Pool() as pool:
        R = pool.map(person, FILES, chunksize=1)
    a, n = [r["alpha"] for r in R], len(R)
    below = sum(v < 1 for v in a)
    p = min(1.0, 2 * sum(math.comb(n, i) for i in range(max(below, n - below), n + 1)) / 2 ** n)
    med = {k: round(median(r[k] for r in R), 3) for k in R[0]}
    print(json.dumps({"n_people": n, "median": med, "V_min": round(min(a), 3), "V_max": round(max(a), 3),
        "people_V_below_1": below, "people_logV_below_1": sum(r["alpha_log"] < 1 for r in R), "sign_p": round(p, 6),
        "verdict": "void" if n < 8 else "held" if med["alpha"] < 1 and below > n / 2 and p < .05 else "failed"}))
'''

cid, kind = sys.argv[1:]
data = json.load(open("experiments/ecog_data.json"))
decl = "DATA = [\n" + "".join(f'    ("{u}",\n     "{h}"),\n' for u, h in data) + "]\n"
doc, rest = (ORDER if kind == "order" else BUDGET).split("@HEAD@\n")
A = pathlib.Path("analyses")
(A / f"{cid}.py").write_text(doc + decl + HEAD + rest)
W = pathlib.Path("experiments/ecog_run"); W.mkdir(exist_ok=True)
if not (W / "data").exists():
    (W / "data").symlink_to(pathlib.Path("sources/data").resolve())
r = subprocess.run([sys.executable, str((A / f"{cid}.py").resolve())], cwd=W, capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr[-1200:])
(A / f"{cid}.json").write_text(r.stdout)
print(r.stdout)
