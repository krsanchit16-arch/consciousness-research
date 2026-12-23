"""python3 experiments/unity_ceiling_build.py CLAIM_ID : noise ceiling for phil1's unity number U.
Reuses the reader, montage and eigenvalue text of analyses/0e3f4470.py unchanged."""
import pathlib, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
CID = sys.argv[1]
mine = (ROOT / "analyses/e8f3e372.py").read_text()
head = mine[mine.index("DATA = ["):mine.index("]\n", mine.index("DATA = [")) + 2]
phil = (ROOT / "analyses/0e3f4470.py").read_text()
SHARED = phil[phil.index("import json"):phil.index("def main():")]
BODY = r'''FL = {}


def flank_basis(m, fs):
    if (m, fs) not in FL:
        w = [.5 - .5 * math.cos(2 * math.pi * i / (m - 1)) for i in range(m)]
        ks = [k for k in range(m // 2) if 4.5 <= k * fs / m <= 6.5 or 15 <= k * fs / m <= 20]
        FL[m, fs] = [(k * fs / m, [[w[i] * fn(2 * math.pi * k * i / m) for i in range(m)]
                                   for fn in (math.cos, math.sin)]) for k in ks]
    return FL[m, fs]


def shares(path):
    """Per site: share of 8-13 Hz power above a 1/f line fitted (log-log) to 4.5-6.5 and 15-20 Hz."""
    X, _, fs = read_edf(path)
    m = int(2 * fs)
    fb, ab = flank_basis(m, fs), basis(m, fs)
    fa = [k * fs / m for k in range(m // 2) if 8 <= k * fs / m <= 13]
    out = []
    for side in (LEFT, RIGHT):
        for c, nb in side.items():
            lap = [a - (p + q + r + s) / 4 for a, p, q, r, s in zip(X[c], *(X[n] for n in nb))]
            seg = [lap[i * m:(i + 1) * m] for i in range(NWIN)]
            pf = [fmean(abs(z) ** 2 for z in col) for col in zip(*(coefs(s, [b for _, b in fb]) for s in seg))]
            pa = [fmean(abs(z) ** 2 for z in col) for col in zip(*(coefs(s, ab) for s in seg))]
            x, y = [math.log(f) for f, _ in fb], [math.log(p) for p in pf]
            mx, my = fmean(x), fmean(y)
            b = sum((u - mx) * (v - my) for u, v in zip(x, y)) / sum((u - mx) ** 2 for u in x)
            bg = sum(math.exp(my + b * (math.log(f) - mx)) for f in fa)
            out.append(min(1.0, max(0.1, 1 - bg / sum(pa))))
    return out


def corrected(M, r):
    n = len(M)
    C = [[1 + 0j if i == j else M[i][j] / math.sqrt(r[i] * r[j]) for j in range(n)] for i in range(n)]
    return [[z / max(1.0, abs(z)) for z in row] for row in C]


paths = ["data/" + u.split("/")[-1] for u, _ in DATA]
rows, keep = [], []
for p in paths:
    r, M = shares(p), cohmat(load(p))
    n = len(r)
    ceil = [[1 + 0j if i == j else complex(math.sqrt(r[i] * r[j])) for j in range(n)] for i in range(n)]
    rows.append((median(r), top_share(M), top_share(ceil), top_share(corrected(M, r))))
    keep.append((r, p))
# Added after seeing the first results: chance level of corrected U. Shifting each site by a
# different number of windows destroys coherence between sites; splicing joins two people's halves.
nulls = []
for (r, p), x in zip(keep, rows):
    Z = load(p)
    b = len(Z[0]) // NWIN
    M = cohmat([z[b * i:] + z[:b * i] for i, z in enumerate(Z)])
    nulls.append((x[0], x[3], top_share(corrected(M, r))))
cl = [(r, load(p)) for (r, p), x in zip(keep, rows) if x[0] >= .5]
spl = []
for i, (r, Z) in enumerate(cl):
    r2, Z2 = cl[(i + 1) % len(cl)]
    spl.append(top_share(corrected(cohmat(Z[:8] + Z2[8:]), r[:8] + r2[8:])))
R = lambda v: round(v, 3)
q = lambda j, S: [R(median(x[j] for x in S)), R(min(x[j] for x in S)), R(max(x[j] for x in S))]
clean = [x for x in rows if x[0] >= .5]
print(json.dumps({"n": len(rows), "null_shifted_all": R(median(v[2] for v in nulls)),
    "clean_real": [R(v[1]) for v in nulls if v[0] >= .5],
    "clean_shifted": [R(v[2]) for v in nulls if v[0] >= .5], "clean_spliced": [R(v) for v in spl], "signal_share_med_min_max": q(0, rows), "U_raw": q(1, rows),
    "U_noise_ceiling": q(2, rows), "U_corrected": q(3, rows),
    "corrected_over_half": sum(x[3] > .5 for x in rows), "ceiling_over_half": sum(x[2] > .5 for x in rows),
    "n_signal_share_over_half": len(clean), "U_corrected_in_those": q(3, clean),
    "corrected_over_half_in_those": sum(x[3] > .5 for x in clean),
    "U_corrected_new_people_S021_S040": q(3, rows[20:])}))
'''
out = ROOT / "analyses" / (CID + ".py")
out.write_text('"""%s: noise ceiling and noise-corrected unity number U."""\n' % CID + head + SHARED + BODY)
with tempfile.TemporaryDirectory() as d:
    (pathlib.Path(d) / "data").mkdir()
    for url in re.findall(r'"(https[^"]+)"', head):
        shutil.copy(ROOT / "sources/data" / url.split("/")[-1], pathlib.Path(d) / "data")
    r = subprocess.run([sys.executable, "-I", str(out)], cwd=d, capture_output=True, text=True, timeout=500)
print(r.stdout, r.stderr[-600:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    c = subprocess.run([sys.executable, "replicate.py", "check", CID], cwd=ROOT, capture_output=True, text=True)
    print((c.stdout + c.stderr)[-600:])
