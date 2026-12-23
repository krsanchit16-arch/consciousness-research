DATA = [
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C1.med", "e2eb18606ea218506d66533bf4b5dd06401ba7c68d13b4b30068ec412ac6bee2"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C1.pre", "b37e971a85cea6131cb668cc6b44299bbe4ad6c0b0994c395948cc460c10ffe4"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C2.med", "d3755848457bbe565f9156a26aa88bc77d1a38d45f426744cef2d77daf1fc9c6"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C2.pre", "7c18247c2bfa416ee13859cc610daf1cec89cc3e2dcf6693979d1ba9e1b3c18d"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C3.med", "4e1c08e1c1df9a05973a6f37ed4eb9fd195d238b9ea8e976908eab5e132b759a"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C3.pre", "1aed53c66015ce8f6fbfa934216fc5b454498070741433d0ad0a009b28851b62"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C4.med", "47f654ea4e4b29d91383df17860e49aeea422d325688fc90fb71291a5d721b6c"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C4.pre", "c7c64c6e6b5e2ee227920937c080eef7fdeb1e549579b271bb4b3f42ce44ce5b"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C5.med", "dcc914aa5be4e0fc97b21e42152fdda3cc04832f25720f6628ce466d34b3afd3"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C5.pre", "08d3bed47ecfb290751bd5f3c475b795dd3274f5f7d82508a0bbd5530281d5d8"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C6.med", "a5b8ae4cbf9431beb71a3a0249165cbcc48270688ed0c333d18bf1d4f0aec3d4"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C6.pre", "3fa986e4f6e5f04dec39a45d1b43b35e2adf11961e96ebde5c75257d94378974"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C7.med", "3a1249b90e256e6cb64044d0b41b1d759eca89f3807727fdb176b105859772fb"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C7.pre", "79b2a217dcf33b9b0983038d1a5c72852ea227a8f2b661d8eb17227b33b75373"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C8.med", "c80efae96683ba50c165f03f0689c2bf90e58cdf2e2e595a83225d7a0bfb4bd7"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/chi/C8.pre", "3efaf0b59cce015cc558e271087b5086cd5156f9d6131ae36828f8aba8992910"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/yoga/Y1.med", "35a646bf1d85fc9de291a87790c1de4db21c2cab9058286b4b949f2743428477"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/yoga/Y1.pre", "00761c2ef1aedbb3171de2806b2298d792e86ab5420082eb7e03e35f6dfb386b"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/yoga/Y2.med", "832733f319f758c69993cfa7c8e58bcd2e1102f77f6a5e3246acb55b36725a4b"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/yoga/Y2.pre", "b902dd60caaddab7394acaf86579e352029e1b1f0562f6424aaf52d256ba2269"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/yoga/Y3.med", "a5fc0eab7a5744a5f8c196c022255889857f9e7ef15b97627698ec3d11f575d0"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/yoga/Y3.pre", "567326cfa04ab0452235a3993cdd5fd0d4b8e66e663168f76cea23425d48c021"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/yoga/Y4.med", "af1b0e2639f412f071b64ffc102381620bcfb46c77b6e3ce18bae4a9f38381fa"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/yoga/Y4.pre", "6d7b1ec135d5b746e41b60131c00e339e7013fc09c7ae8dc54ead1089ae9473e"),
]
# Heart-rate spectra = OU + one noise-driven resonance, pre vs during meditation.
# S(f) = D/(f^2+fc^2) + B w^2/((f-f0)^2+w^2); Whittle likelihood; fc is proportional to kappa.
# Synthetic pairs with the real window counts check that a planted kappa change is recovered.
import json, random
from bisect import bisect_left
from math import cos, exp, log, pi, sin, sqrt, sumprod
from statistics import mean, median, stdev

N = 300
rng = random.Random(0)
FR = [k / N for k in range(1, 106)]
HANN = [0.5 - 0.5 * cos(2 * pi * i / N) for i in range(N)]
COS = [[h * cos(2 * pi * f * i) for i, h in enumerate(HANN)] for f in FR]
SIN = [[h * sin(2 * pi * f * i) for i, h in enumerate(HANN)] for f in FR]
LO = [-25, log(1 / 300), -25, 0.03, log(1 / 300)]
HI = [15, log(0.3), 15, 0.33, log(0.05)]

def interp(v, xs, ys):
    i = bisect_left(xs, v)
    if i == 0:
        return ys[0]
    if i == len(xs):
        return ys[-1]
    return ys[i - 1] + (ys[i] - ys[i - 1]) * (v - xs[i - 1]) / (xs[i] - xs[i - 1])

def windows(name):
    d = []
    for line in open("data/" + name):
        p = line.split()
        try:
            t, h = float(p[0]), float(p[1])
        except (ValueError, IndexError):
            continue
        if 30 < h < 200:
            d.append((t, h))
    hs = [h for _, h in d]
    d = [(t, h) for i, (t, h) in enumerate(d)
         if abs(h / median(hs[max(0, i - 5):i + 6]) - 1) < 0.3]
    w, a = [], d[0][0]
    while a + 300 <= d[-1][0]:
        q = [(t, h) for t, h in d if a <= t < a + 300]
        ts = [t for t, _ in q]
        if len(q) >= 150 and max(v - u for u, v in zip(ts, ts[1:])) <= 10:
            hh = [h for _, h in q]
            w.append([interp(a + i, ts, hh) for i in range(N)])
        a += 300
    return w

def ci(d):  # 95% paired t interval, 11 degrees of freedom
    m, e = mean(d), 2.200985 * stdev(d) / sqrt(len(d))
    return [round(v, 3) for v in (m, m - e, m + e)]

def spectrum(ws):
    P = [0.0] * len(FR)
    for x in ws:
        m = mean(x)
        x = [v - m for v in x]
        for i in range(len(FR)):
            P[i] += (sumprod(x, COS[i]) ** 2 + sumprod(x, SIN[i]) ** 2) / len(ws)
    return P

def loss(q, P):
    c = [min(max(v, a), b) for v, a, b in zip(q, LO, HI)]
    D, fc2, B, f0, w2 = exp(c[0]), exp(2 * c[1]), exp(c[2]), c[3], exp(2 * c[4])
    out = 100 * sum((u - v) ** 2 for u, v in zip(q, c))
    for f, p in zip(FR, P):
        s = D / (f * f + fc2) + B * w2 / ((f - f0) ** 2 + w2)
        out += log(s) + p / s
    return out

def simplex(x0, P, steps=600):
    S = [x0] + [[v + (d if i == j else 0) for i, v in enumerate(x0)]
                for j, d in enumerate((1, 0.7, 1, 0.02, 0.5))]
    S = sorted((loss(x, P), x) for x in S)
    for _ in range(steps):
        c = [mean(col) for col in zip(*(x for _, x in S[:-1]))]
        at = lambda k: (lambda x: (loss(x, P), x))([a + k * (a - b) for a, b in zip(c, S[-1][1])])
        r = at(1)
        if r[0] < S[0][0]:
            r = min(r, at(2))
        elif r[0] >= S[-2][0]:
            r = min(r, at(-0.5), at(0.5))
        if r[0] < S[-1][0]:
            S[-1] = r
        else:
            S = [S[0]] + [(loss(y, P), y) for y in
                          ([(a + b) / 2 for a, b in zip(S[0][1], x)] for _, x in S[1:])]
        S.sort()
    return S[0]

def fit(ws):
    P = spectrum(ws)
    k = mean(P)
    P = [p / k for p in P]
    i = max(range(8, 95), key=lambda i: P[i] * FR[i])
    d = log(mean(p * f * f for p, f in zip(P[60:], FR[60:])))
    best = min(simplex([d, log(fc), log(P[i]), FR[i], log(0.01)], P) for fc in (0.01, 0.03, 0.1))[1]
    q = [min(max(v, a), b) for v, a, b in zip(best, LO, HI)]
    ou = sum(exp(q[0]) / (f * f + exp(2 * q[1])) for f in FR)
    res = sum(exp(q[2] + 2 * q[4]) / ((f - q[3]) ** 2 + exp(2 * q[4])) for f in FR)
    edge = q[1] < LO[1] + 0.01 or q[1] > HI[1] - 0.01
    return q[1], q[0] + log(k), res / (ou + res), q[3], edge

def synth(nw, fc, rhythm):
    """OU with D fixed (variance 1 at fc=0.04) plus a resonance of variance `rhythm`."""
    p, g = exp(-2 * pi * fc), exp(-2 * pi * 0.008)
    f0, sd = rng.uniform(0.05, 0.12), sqrt(0.04 / fc)
    ws = []
    for _ in range(nw):
        v, a, b, x = rng.gauss(0, sd), rng.gauss(0, 1), rng.gauss(0, 1), []
        for _ in range(N):
            v = p * v + sd * sqrt(1 - p * p) * rng.gauss(0, 1)
            a, b = (g * (a * cos(2 * pi * f0) - b * sin(2 * pi * f0)) + sqrt(1 - g * g) * rng.gauss(0, 1),
                    g * (a * sin(2 * pi * f0) + b * cos(2 * pi * f0)) + sqrt(1 - g * g) * rng.gauss(0, 1))
            x.append(v + sqrt(rhythm) * a)
        ws.append(x)
    return ws

def change(A, B):
    return {"ln_kappa_ci": ci([b[0] - a[0] for a, b in zip(A, B)]),
            "ln_D_ci": ci([b[1] - a[1] for a, b in zip(A, B)]),
            "kappa_at_bound": sum(r[4] for r in A + B)}

subj = ["C%d" % i for i in range(1, 9)] + ["Y%d" % i for i in range(1, 5)]
W = [(windows(s + ".pre"), windows(s + ".med")) for s in subj]
P, M = [fit(a) for a, _ in W], [fit(b) for _, b in W]
S0 = [fit(synth(len(a), 0.04, 0.1)) for a, _ in W]
half = [fit(synth(len(b), 0.02, 1.0)) for _, b in W]
same = [fit(synth(len(b), 0.04, 1.0)) for _, b in W]
out = {"n": len(subj), "real": change(P, M),
       "planted_ln_half": change(S0, half), "planted_no_change": change(S0, same),
       "fc_hz_median_pre_med": [round(exp(median(r[0] for r in X)), 4) for X in (P, M)],
       "resonance_share_pre_med": [round(median(r[2] for r in X), 3) for X in (P, M)],
       "f0_hz_median_med": round(median(r[3] for r in M), 3)}
print(json.dumps(out))
