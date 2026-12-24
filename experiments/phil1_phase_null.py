"""Build and check two analyses: is the left-right link in one brain more than two similar halves?
usage: phil1_phase_null.py ID_U ID_CROSS   (both predictions already posted; stdlib only)
ID_U: run 2, S021-S109, verdict on lagged U.  ID_CROSS: run 1, S001-S020, verdict on left-right |Im coh|."""
import json, re, subprocess, sys, tempfile
from pathlib import Path

BODY = '''KEY = "%s"
NROT = 199
rng = random.Random(1)


def top(A):
    """largest |eigenvalue| / n of a real antisymmetric A, from trace((A A^T)^4096) by repeated squaring."""
    n, lg = len(A), 0.0
    B = [[math.sumprod(r, q) for q in A] for r in A]
    for k in range(13):
        t = sum(B[i][i] for i in range(n))
        lg += math.log(t) / 2 ** k
        B = [[v / t for v in r] for r in B]
        if k < 12:
            B = [[math.sumprod(r, q) for q in B] for r in B]
    return math.exp((lg - math.log(2) / 4096) / 2) / n             # eigenvalues come in +- pairs


def test(L, R):
    """observed, null median, share of null draws beaten; only the left-right phase is randomised."""
    nb = len(L[0]) // NWIN
    dot = lambda x, y: sum(a * b.conjugate() for a, b in zip(x, y))
    ll, rr = [[[dot(x, y).imag for y in H] for x in H] for H in (L, R)]
    W = [[[dot(x[w * nb:(w + 1) * nb], y[w * nb:(w + 1) * nb]) for w in range(NWIN)] for y in R] for x in L]
    W = [[([c.imag for c in e], [c.real for c in e]) for e in row] for row in W]
    out = []
    for d in range(NROT + 1):
        ph = [2 * math.pi * rng.random() if d else 0.0 for _ in range(NWIN)]
        c, s = [math.cos(v) for v in ph], [math.sin(v) for v in ph]
        X = [[math.sumprod(im, c) + math.sumprod(re, s) for im, re in row] for row in W]
        M = [ll[i] + X[i] for i in range(8)] + [[-X[i][j] for i in range(8)] + rr[j] for j in range(8)]
        out.append((top(M), fmean(abs(v) for r in X for v in r)))
    o, nul = out[0], out[1:]
    return [(o[k], median(v[k] for v in nul), fmean(v[k] < o[k] for v in nul)) for k in (0, 1)]


P = [load("data/" + u.split("/")[-1]) for u, _ in DATA]
n = len(P)
own = [test(p[:8], p[8:]) for p in P]
spl = [test(P[i][:8], P[(i + 1) %% n][8:]) for i in range(n)]
sd = (((NROT + 1) ** 2 - 1) / 12) ** .5 / NROT / n ** .5         # share beaten is uniform under the null
res = {"n": n}
for k, name in enumerate(("lagged_U", "cross_imag")):
    z = [(fmean(t[k][2] for t in T) - .5) / sd for T in (own, spl)]
    res[name] = {"observed": round(median(t[k][0] for t in own), 4),
                 "phase_null": round(median(t[k][1] for t in own), 4),
                 "share_beaten": round(fmean(t[k][2] for t in own), 3),
                 "z": round(z[0], 2), "spliced_z": round(z[1], 2)}
r = res[KEY]
res["verdict"] = "void" if abs(r["spliced_z"]) > 2.58 else "held" if r["z"] > 2.58 else "failed"
print(json.dumps(res))
'''
sh = lambda *a, **k: subprocess.run([sys.executable, *a], capture_output=True, text=True, **k)
sums = {l.split()[1].split("/")[-1]: l.split()[0]
        for l in Path("sources/data/eegmmidb_sha.txt").read_text().splitlines() if l.endswith(".edf")}
src = Path("analyses/7bf2d752.py").read_text()
code = src[src.index("import json, math"):src.index("def cohmat")].replace("def load(", "NWIN = 29\n\n\ndef load(", 1)
allp = re.findall(r"S(\d{3})R02\.edf", src)

for ID, key, ppl, run in [(sys.argv[1], "lagged_U", allp, "R02"),
                          (sys.argv[2], "cross_imag", ["%03d" % i for i in range(1, 21)], "R01")]:
    names = [f"S{p}{run}.edf" for p in ppl]
    urls = [f"https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/{m[:4]}/{m}" for m in names]
    data = "DATA = [\n" + "".join(f'    ("{u}", "{sums[m]}"),\n' for u, m in zip(urls, names)) + "]\n"
    out = Path(f"analyses/{ID}.py")
    out.write_text(f'"""{ID}: {key} of one brain against a null that randomises only left-right phase."""\n'
                   + data + code + BODY % key)
    with tempfile.TemporaryDirectory() as t:
        Path(t, "data").mkdir()
        for u, m in zip(urls, names):
            f = Path("sources/data", m)
            if not f.exists():
                g = sh("fetch.py", u, m)
                if not f.exists():
                    sys.exit(f"fetch failed {m}: {(g.stdout + g.stderr)[-300:]}")
            Path(t, "data", m).symlink_to(f.resolve())
        r = sh(str(out.resolve()), cwd=t)
    if r.returncode:
        sys.exit(r.stderr[-600:])
    Path(f"analyses/{ID}.json").write_text(json.dumps(json.loads(r.stdout)))
    print(ID, r.stdout)
    r = sh("replicate.py", "check", ID)
    print("CHECK", (r.stdout + r.stderr)[-300:], flush=True)
