import json, math, os, sys
from array import array

SITES = "Fp1 Fp2 F7 F3 Fz F4 F8 T7 C3 Cz C4 T8 P7 P3 Pz P4 P8 O1 O2".split()
FS, WIN = 160, 2                      # Hz, s
DIR = os.environ.get("EDF_DIR", "data")


def edf(path):
    b = open(path, "rb").read()
    ns = int(b[252:256])
    nrec = int(b[236:244])
    f = lambda off, w: [b[256 + off * ns + i * w:256 + off * ns + (i + 1) * w].decode("latin1").strip() for i in range(ns)]
    lab = [x.strip(".").lower() for x in f(0, 16)]
    spr = [int(x) for x in f(216, 8)]
    pos, out = int(b[184:192]), {s.lower(): array("h") for s in SITES}
    for _ in range(nrec):
        for l, n in zip(lab, spr):
            if l in out:
                out[l].frombytes(b[pos:pos + 2 * n])
            pos += 2 * n
    return [list(map(float, out[s.lower()])) for s in SITES]


def lz76(s):
    i, c, n = 0, 0, len(s)
    while i < n:
        k = 1
        while i + k <= n and s[i:i + k] in s[:i + k - 1]:
            k += 1
        c += 1
        i += k
    return c


def solve(A, y):
    n = len(y)
    M = [r[:] + [v] for r, v in zip(A, y)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i] / M[i][i]
                M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def z(v):
    m = sum(v) / len(v)
    s = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
    return [(x - m) / s for x in v]


def corr(a, b):
    return math.sumprod(z(a), z(b)) / (len(a) - 1)


def ols(y, cols):
    X = [[1.0] * len(y)] + cols
    return solve([[math.sumprod(a, b) for b in X] for a in X], [math.sumprod(a, y) for a in X])


K = 40                                # 0.5 s Hann kernel at 80 Hz, centred on 10 Hz
H = [0.5 - 0.5 * math.cos(2 * math.pi * (k + 0.5) / K) for k in range(K)]
SH = sum(H)
KC = [2 * h * math.cos(2 * math.pi * 10 * (k - K / 2) / 80) / SH for k, h in enumerate(H)]
KS = [2 * h * math.sin(2 * math.pi * 10 * (k - K / 2) / 80) / SH for k, h in enumerate(H)]
N60 = -2 * math.cos(2 * math.pi * 60 / FS)


def person(path):
    x = edf(path)
    n = len(x[0])
    car = [sum(c) / len(x) for c in zip(*x)]
    ph, resid, apow, hf = [], [], [], []
    for ch in x:
        d = [a - m for a, m in zip(ch, car)]
        d = [d[i] + N60 * d[i - 1] + d[i - 2] for i in range(2, n)]     # null at 60 Hz mains
        y = [(d[i] + d[i + 1]) / 2 for i in range(0, len(d) - 1, 2)]    # 80 Hz
        h = [(d[i] - d[i + 1]) / 2 for i in range(0, len(d) - 1, 2)]    # high-pass: muscle
        m = len(y) - K
        c = [math.sumprod(KC, y[i:i + K]) for i in range(m)]
        s = [math.sumprod(KS, y[i:i + K]) for i in range(m)]
        ph.append([(a / (math.hypot(a, b) or 1), b / (math.hypot(a, b) or 1)) for a, b in zip(c[::4], s[::4])])
        resid.append([y[i + K // 2] - c[i] for i in range(m)])
        apow.append([a * a + b * b for a, b in zip(c, s)])
        hf.append([v * v for v in h[K // 2:K // 2 + m]])
    W = 80 * WIN
    nw = len(apow[0]) // W
    lock, la, lb, lz, ap, mu, za, zb = [], [], [], [], [], [], [], []
    half = lambda i: i % 2
    for w in range(nw):
        P = [p[w * W // 4:(w + 1) * W // 4] for p in ph]
        C = [[a for a, _ in p] for p in P]
        S = [[b for _, b in p] for p in P]
        tot, ta, tb = [], [], []
        for i in range(len(P)):
            for j in range(i):
                v = abs(math.sumprod(S[i], C[j]) - math.sumprod(C[i], S[j])) / len(C[0])
                tot.append(v)
                if half(i) == half(j):
                    (ta if half(i) else tb).append(v)
        lock.append(sum(tot) / len(tot)); la.append(sum(ta) / len(ta)); lb.append(sum(tb) / len(tb))
        q = []
        for r in resid:
            g = r[w * W:(w + 1) * W]
            med = sorted(g)[W // 2]
            q.append(lz76("".join("1" if v > med else "0" for v in g)))
        lz.append(sum(q) / len(q)); za.append(sum(q[::2])); zb.append(sum(q[1::2]))
        ap.append(sum(math.log(sum(a[w * W:(w + 1) * W]) + 1e-9) for a in apow) / len(apow))
        mu.append(sum(math.log(sum(a[w * W:(w + 1) * W]) + 1e-9) for a in hf) / len(hf))
    zl = z(lz)
    b = ols(z(lock), [zl, [v * v for v in zl], z(ap), z(mu), z([float(i) for i in range(nw)])])
    return {"lin": b[1], "quad": b[2], "alpha": b[3], "muscle": b[4], "raw": corr(lock, lz),
            "rel": corr(la, lb), "lzrel": corr(za, zb), "nw": nw, "lock": sum(lock) / nw, "lz": sum(lz) / nw}


def ci(v):
    n = len(v)
    m = sum(v) / n
    se = math.sqrt(sum((x - m) ** 2 for x in v) / (n - 1) / n)
    return [round(m, 4), round(m - 1.983 * se, 4), round(m + 1.983 * se, 4)]


def main():
    rows = [person(os.path.join(DIR, u.split("/")[-1])) for u, _ in DATA]
    r = {k: ci([p[k] for p in rows]) for k in ("lin", "quad", "alpha", "muscle", "raw", "rel", "lzrel")}
    if r["rel"][1] <= 0:
        verdict = "void"
    else:
        verdict = "held" if r["lin"][2] < 0 and not r["quad"][2] < 0 else "failed"
    print(json.dumps({
        "n_people": len(rows), "windows_min": min(p["nw"] for p in rows),
        "lz_slope_ci": r["lin"], "lz2_slope_ci": r["quad"], "alpha_slope_ci": r["alpha"],
        "muscle_slope_ci": r["muscle"], "raw_corr_ci": r["raw"], "split_half_r_ci": r["rel"],
        "posthoc_lz_split_half_r_ci": r["lzrel"],  # added after the verdict was seen; not in the rule
        "people_slope_negative": sum(p["lin"] < 0 for p in rows),
        "between_people_corr": round(corr([p["lock"] for p in rows], [p["lz"] for p in rows]), 4),
        "mean_lock": round(sum(p["lock"] for p in rows) / len(rows), 4),
        "verdict": verdict}))


main()
