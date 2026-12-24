"""Build and check the recorder-skew control for 3b4d836e / ea7fdba2.  usage: phil1_skew.py ID (already posted)"""
import json, subprocess, sys, tempfile
from pathlib import Path

ID = sys.argv[1]
s = Path("analyses/3b4d836e.py").read_text()
s = s.replace("3b4d836e: lagged_U", f"{ID}: recorder skew removed; lagged_U", 1)
s = s[:s.index("def load(path)")] + '''NROT, SKEW = 99, 1 / 160                                          # planted skew: up to one sample
rng = random.Random(1)
SITES = list(LEFT.items()) + list(RIGHT.items())


def load(path):
    """channel -> alpha coefficients, window by window"""
    X, _, fs = read_edf(path)
    m = int(2 * fs)
    B = basis(m, fs)
    need = {c for k, v in SITES for c in [k] + v}
    return {c: [v for i in range(NWIN) for v in coefs(X[c][i * m:(i + 1) * m], B)] for c in sorted(need)}


def sites(ch):
    out = []
    for c, nb in SITES:
        z = [a - (p + q + r + t) / 4 for a, p, q, r, t in zip(ch[c], *(ch[k] for k in nb))]
        s = math.sqrt(sum(abs(v) ** 2 for v in z))
        out.append([v / s for v in z])
    return out


def plant(ch):
    """same zero-lag coherence, no true lag (data + its time mirror), then a random fixed delay per channel"""
    out = {}
    for c, z in ch.items():
        d, nb = rng.random() * SKEW, len(z) // NWIN
        turn = [complex(math.cos(w), -math.sin(w)) for w in (2 * math.pi * (8 + k / 2) * d for k in range(nb))]
        out[c] = [v * turn[i % nb] for i, v in enumerate(z + [v.conjugate() for v in z])]
    return out


def solve(G, b):
    n, M = len(b), [r + [v] for r, v in zip(G, b)]
    for i in range(n):                                            # G is positive definite once site 0 is pinned
        for j in range(i + 1, n):
            f = M[j][i] / M[i][i]
            M[j] = [q - f * p for p, q in zip(M[i], M[j])]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (M[i][n] - math.sumprod(M[i][i + 1:n], x[i + 1:])) / M[i][i]
    return x


def residual(I, R):
    """left-right part of I after removing the best I_ij = (a_i - a_j) R_ij, one delay per site"""
    n = len(I)
    Q = [[0.0 if i == j else R[i][j] ** 2 for j in range(n)] for i in range(n)]
    G = [[sum(Q[i]) if i == j else -Q[i][j] for j in range(1, n)] for i in range(1, n)]
    a = [0.0] + solve(G, [math.sumprod(I[i], R[i]) for i in range(1, n)])
    X = [[I[i][j] - (a[i] - a[j]) * R[i][j] for j in range(8, 16)] for i in range(8)]
    return (fmean(abs(v) for r in X for v in r),
            fmean(abs(X[i][j] + X[j][i]) / 2 for i in range(8) for j in range(i, 8)))


def test(Z, nw):
    """observed, null median, share beaten; the null randomises left-right phase and is refitted every draw"""
    nb = len(Z[0]) // nw
    dot = lambda x, y: sum(a * b.conjugate() for a, b in zip(x, y))
    C = [[dot(x, y) if (i < 8) == (j < 8) else 0j for j, y in enumerate(Z)] for i, x in enumerate(Z)]
    W = [[[dot(x[w * nb:(w + 1) * nb], y[w * nb:(w + 1) * nb]) for w in range(nw)] for y in Z[8:]] for x in Z[:8]]
    W = [[([c.real for c in e], [c.imag for c in e]) for e in row] for row in W]
    out = []
    for d in range(NROT + 1):
        ph = [2 * math.pi * rng.random() if d else 0.0 for _ in range(nw)]
        c, s = [math.cos(v) for v in ph], [math.sin(v) for v in ph]
        for i in range(8):
            for j in range(8):
                re, im = W[i][j]
                v = complex(math.sumprod(re, c) - math.sumprod(im, s), math.sumprod(im, c) + math.sumprod(re, s))
                C[i][j + 8], C[j + 8][i] = v, v.conjugate()
        out.append(residual([[v.imag for v in r] for r in C], [[v.real for v in r] for r in C]))
    o, nul = out[0], out[1:]
    return [(o[k], median(v[k] for v in nul), fmean(v[k] < o[k] for v in nul)) for k in (0, 1)]


own, fake = [], []
for u, _ in DATA:
    ch = load("data/" + u.split("/")[-1])
    own.append(test(sites(ch), NWIN))
    fake.append(test(sites(plant(ch)), 2 * NWIN))
n = len(own)
sd = (((NROT + 1) ** 2 - 1) / 12) ** .5 / NROT / n ** .5
res = {"n": n}
for k, name in enumerate(("cross_imag", "one_side_leads")):
    for tag, T in (("", own), ("planted_", fake)):
        res[tag + name] = {"observed": round(median(t[k][0] for t in T), 4),
                           "phase_null": round(median(t[k][1] for t in T), 4),
                           "z": round((fmean(t[k][2] for t in T) - .5) / sd, 2)}
res["verdict"] = ("void" if res["planted_cross_imag"]["z"] > 2.58 else
                  "held" if res["cross_imag"]["z"] > 2.58 else "failed")
print(json.dumps(res))
'''
out = Path(f"analyses/{ID}.py")
out.write_text(s)
run = lambda *c, **k: subprocess.run([sys.executable, *c], capture_output=True, text=True, **k)
with tempfile.TemporaryDirectory() as t:
    Path(t, "data").symlink_to(Path("sources/data").resolve())
    r = run(str(out.resolve()), cwd=t)
if r.returncode:
    sys.exit(r.stderr[-600:])
Path(f"analyses/{ID}.json").write_text(json.dumps(json.loads(r.stdout)))
print(r.stdout, flush=True)
r = run("replicate.py", "check", ID)
print("CHECK", (r.stdout + r.stderr)[-300:])
