"""usage: ecog_bands_build.py CLAIM_ID -> analyses/CLAIM_ID.{py,json}. Reuses the reader and FFT of ecog_build.py."""
import pathlib, re, subprocess, sys, json

src = pathlib.Path("experiments/ecog_build.py").read_text()
HEAD = re.search(r"HEAD = '''(.*?)'''", src, re.S)[1].replace("\\\\t", "\\t").replace("fs0 / 64", "fs0 / 128").replace("~64 Hz", "~128 Hz")
FFT = re.search(r"(TW = .*?)\ndef g2", src, re.S)[1]
BODY = '''
BANDS = {"theta": (4, 8), "beta": (13, 30), "low_gamma": (30, 45)}
N, M, NS = 8192, 2048, 10                               # ~64 s for g2; V uses the whole 5 min

def g2(c):
    rho = [abs(v) ** 2 for v in fft(c + [0j] * (M - len(c)))][32:-32]
    return mean(v * v for v in rho) / mean(rho) ** 2

def gap(X, k, rng):                                     # X: spectrum, k: (lo, hi) bins
    c = X[k[0]:k[1]]
    return g2(c) - mean(g2([cmath.rect(abs(v), rng.uniform(0, 2 * math.pi)) for v in c]) for _ in range(NS))

def V(p):
    return pvariance([sum(c) for c in zip(*p)]) / sum(pvariance(v) for v in p)

def person(path):
    rng = random.Random(path)
    X, fs = read(path)
    n = round(fs)
    hann = [.5 * (1 - math.cos(2 * math.pi * t / n)) for t in range(n)]
    pw = {b: [] for b in BANDS}; gp = {b: [] for b in BANDS}
    for x in X:
        S = fft([complex(v) for v in x[:N]])
        for b, (lo, hi) in BANDS.items():
            gp[b].append(gap(S, (round(lo * N / fs), round(hi * N / fs)), rng))
        rows = []
        for i in range(0, len(x) - n + 1, n):           # 1-s bins, zero-padded to 256: 0.5 Hz grid
            rows.append([abs(v) ** 2 for v in fft([complex(a * w) for a, w in zip(x[i:i + n], hann)] + [0j] * (256 - n))[:128]])
        for b, (lo, hi) in BANDS.items():
            p = [sum(r[round(lo * 256 / fs):round(hi * 256 / fs) + 1]) for r in rows]
            m = mean(p); pw[b].append([v / m for v in p])
    sh = [rng.sample(v, len(v)) for v in pw["beta"]]
    tot = [mean(c) for c in zip(*sh)]
    return {b: (V(pw[b]), median(gp[b])) for b in BANDS}, V([[v / (.5 + .5 * t) for v, t in zip(r, tot)] for r in sh])

def planted(seed):                                      # ordered rhythm at each band's centre + equal-power noise
    rng = random.Random(seed); out = []
    for lo, hi in BANDS.values():
        def run(o, sub=4, fs=128):
            z, dt, y = 1 + 0j, 1 / fs / sub, []
            rot, sd = cmath.exp(1j * math.pi * (lo + hi) * dt), math.sqrt(dt) * .7
            for i in range(sub * N):
                z = (z + (5 * (1 - abs(z) ** 2) if o else -5) * z * dt + sd * complex(rng.gauss(0, 1), rng.gauss(0, 1))) * rot
                if i % sub == 0:
                    y.append(z.real)
            return y
        o, d = run(True), run(False)
        r = math.sqrt(pvariance(o) / pvariance(d))
        out.append(gap(fft([complex(a + r * b) for a, b in zip(o, d)]), (round(lo * N / 128), round(hi * N / 128)), rng))
    return out

if __name__ == "__main__":
    with Pool() as pool:
        pl = [round(mean(v), 3) for v in zip(*pool.map(planted, range(8)))]
        R = pool.map(person, FILES, chunksize=1)
    n, rng, res, hit = len(R), random.Random(1), {}, []
    for b in BANDS:
        v, g = [r[0][b][0] for r in R], [r[0][b][1] for r in R]
        lo = sum(x < 1 for x in v)
        p = min(1.0, 2 * sum(math.comb(n, i) for i in range(max(lo, n - lo), n + 1)) / 2 ** n)
        bs = sorted(mean(rng.choices(g, k=n)) for _ in range(10000))
        res[b] = {"V_median": round(median(v), 3), "V_min": round(min(v), 3), "people_V_below_1": lo, "sign_p": round(p, 6),
                  "g2_gap": round(mean(g), 3), "gap_ci99_lo": round(bs[50], 3), "gap_ci99_hi": round(bs[9949], 3), "people_gap_negative": sum(x < 0 for x in g)}
        if (median(v) < 1 and lo > n / 2 and p < .01) or bs[9949] < 0:
            hit.append(b)
    pb = median(r[1] for r in R)
    print(json.dumps({"n_people": n, "bands": res, "planted_order_gap": dict(zip(BANDS, pl)), "planted_budget_V": round(pb, 3),
        "n_qualifying": len(hit), "verdict": "void" if max(pl) >= -.1 or pb >= .9 else "failed" if hit else "held"}))
'''
cid = sys.argv[1]
data = json.load(open("experiments/ecog_data.json"))
decl = "DATA = [\n" + "".join(f'    ("{u}",\n     "{h}"),\n' for u, h in data) + "]\n"
A = pathlib.Path("analyses")
(A / f"{cid}.py").write_text('"""Order (g2) and shared budget (V) in theta, beta, low gamma: ds004100 ECoG."""\n' + decl + HEAD + "\n" + FFT + BODY)
r = subprocess.run([sys.executable, str((A / f"{cid}.py").resolve())], cwd="experiments/ecog_run", capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr[-1000:])
(A / f"{cid}.json").write_text(r.stdout)
print(r.stdout)
