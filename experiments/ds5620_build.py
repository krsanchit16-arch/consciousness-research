"""usage: ds5620_build.py CLAIM_ID -> analyses/CLAIM_ID.{py,json}: front-back lagged phase locking, awake vs propofol."""
import json, pathlib, subprocess, sys

BODY = r'''import cmath, json, math, os, random, re
from array import array
from multiprocessing import Pool
from statistics import mean, median

FRONT, BACK = "Fp1 Fp2 F7 F3 Fz F4 F8".split(), "P7 P3 Pz P4 P8 O1 Oz O2".split()
SITES = FRONT + "T7 C3 Cz C4 T8".split() + BACK
FS, Q, SEC, W, STEP = 125, 40, 60, 250, 125             # block-average 5000 -> 125 Hz; 2-s Hann windows, 1-s steps
BANDS = {"all_1_30": (1, 30), "delta": (1, 4), "theta": (4, 8), "alpha": (8, 13), "beta": (13, 30)}
F = [k / 2 for k in range(2, 61)]                       # 1..30 Hz
HANN = [.5 - .5 * math.cos(2 * math.pi * t / W) for t in range(W)]
KC = [[h * math.cos(2 * math.pi * f * t / FS) for t, h in enumerate(HANN)] for f in F]
KS = [[-h * math.sin(2 * math.pi * f * t / FS) for t, h in enumerate(HANN)] for f in F]

def read(eeg):                                          # last 60 s, average reference over SITES
    hdr = open(eeg[:-4] + ".vhdr", encoding="utf-8", errors="replace").read()
    assert "SamplingInterval=200.0" in hdr and "IEEE_FLOAT_32" in hdr and "MULTIPLEXED" in hdr
    ch = {m[1]: int(m[0]) - 1 for m in re.findall(r"^Ch(\d+)=([^,]*),", hdr, re.M)}
    nc = int(re.search(r"NumberOfChannels=(\d+)", hdr)[1])
    n = os.path.getsize(eeg) // (4 * nc)
    take = min(n, SEC * FS * Q)
    d = array("f")
    with open(eeg, "rb") as g:
        g.seek(4 * nc * (n - take))
        d.fromfile(g, nc * take)
    X = {}
    for s in SITES:
        if s in ch:
            v = d[ch[s]::nc]
            X[s] = [a / Q for a in map(sum, zip(*[v[k::Q] for k in range(Q)]))]
    ref = [mean(c) for c in zip(*X.values())]
    return {s: [a - b for a, b in zip(x, ref)] for s, x in X.items()}

def lz76(s):
    i, c, n = 0, 0, len(s)
    while i < n:
        k = 1
        while i + k <= n and s[i:i + k] in s[:i + k - 1]:
            k += 1
        c += 1; i += k
    return c

def state(eeg):
    rng = random.Random(os.path.basename(eeg))
    X = read(eeg)
    nw = (len(X["Pz"]) - W) // STEP + 1
    U = {}                                              # unit phase per site, frequency, window
    P = {}
    for s, x in X.items():
        if s not in FRONT + BACK:
            continue
        U[s], pw = [], []
        seg = []
        for w in range(nw):
            y = x[w * STEP:w * STEP + W]; m = mean(y)
            seg.append([a - m for a in y])
        for c, k in zip(KC, KS):
            z = [complex(math.sumprod(c, y), math.sumprod(k, y)) for y in seg]
            U[s].append([v / (abs(v) or 1) for v in z]); pw.append(mean(abs(v) ** 2 for v in z))
        P[s] = pw
    im = [[] for _ in F]; re_ = [[] for _ in F]; null = [[] for _ in F]
    for a in FRONT:
        for b in BACK:
            if a in U and b in U:
                sh = list(range(nw)); rng.shuffle(sh)
                for i in range(len(F)):
                    x, y = U[a][i], U[b][i]
                    c = sum(p * q.conjugate() for p, q in zip(x, y)) / nw
                    im[i].append(abs(c.imag)); re_[i].append(abs(c))
                    null[i].append(abs(sum((x[w] * y[sh[w]].conjugate()).imag for w in range(nw)) / nw))
    band = lambda T, lo, hi: mean(mean(T[i]) for i, f in enumerate(F) if lo <= f <= hi)
    lz = []
    for s, x in X.items():
        for w in range(0, len(x) - 1249, 1250):
            y = x[w:w + 1250]; m = median(y)
            lz.append(lz76("".join("1" if v > m else "0" for v in y)) * math.log2(1250) / 1250)
    pf = [mean(P[s][i] for s in FRONT if s in P) for i in range(len(F))]
    out = {"L_" + b: band(im, *r) for b, r in BANDS.items()}
    out |= {"floor": band(null, 1, 30), "plv": band(re_, 1, 30), "lz": mean(lz), "nw": nw, "pairs": len(im[0]),
            "front_alpha_db": 10 * math.log10(mean(p for p, f in zip(pf, F) if 8 <= f <= 13))}
    return out

def ci(v):
    rng = random.Random(1)
    b = sorted(mean(rng.choices(v, k=len(v))) for _ in range(10000))
    return [round(x, 4) for x in (mean(v), b[250], b[9749])]

if __name__ == "__main__":
    E = ["data/" + u.split("/")[-1] for u, _ in DATA if u.endswith(".eeg")]
    A, S = [e for e in E if "awake" in e], [e for e in E if "sed2" in e]
    with Pool() as pool:
        R = pool.map(state, A + S, chunksize=1)
    A, S = R[:len(A)], R[len(A):]
    keys = [k for k in A[0] if k not in ("nw", "pairs")]
    D = {k: [s[k] - a[k] for a, s in zip(A, S)] for k in keys}
    res = {k: {"awake": round(mean(a[k] for a in A), 4), "sedated": round(mean(s[k] for s in S), 4), "change_ci": ci(D[k]),
               "people_down": sum(d < 0 for d in D[k])} for k in keys}
    print(json.dumps({"n_people": len(A), "windows_min": min(r["nw"] for r in R), "windows_max": max(r["nw"] for r in R),
        "pairs_min": min(r["pairs"] for r in R), "results": res,
        "verdict": "void" if res["lz"]["change_ci"][2] >= 0 else "held" if res["L_all_1_30"]["change_ci"][2] < 0 else "failed"}))
'''
cid = sys.argv[1]
data = json.load(open("experiments/ds5620_data.json"))
decl = "DATA = [\n" + "".join(f'    ("{u}",\n     "{h}"),\n' for u, h in data) + "]\n"
A = pathlib.Path("analyses")
(A / f"{cid}.py").write_text('"""Front-back lagged phase locking, awake vs propofol sedation: OpenNeuro ds005620."""\n' + decl + BODY)
r = subprocess.run([sys.executable, str((A / f"{cid}.py").resolve())], cwd="experiments/ecog_run", capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr[-1000:])
(A / f"{cid}.json").write_text(r.stdout)
print(r.stdout)
