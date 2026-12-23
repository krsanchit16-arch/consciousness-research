DATA = [
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M1", "f11874e37cf09034691628d502844446e4b38c0644fdbf0d2fc28dc8bd4bdcbd"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M10", "f12360daa789a9710dbf80afb36ae9b40b4362a151833621c922e23764b70775"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M11", "e536f9615a2b11f1bd0cbdd6cbda170c4cc7463ef8baa823e4b40e2318c5a06c"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M12", "6aa9504d04e45333831654188a64ad02f46be8b8dcb4adf648bc2a54be7c4e6f"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M13", "5b8fff7184c9af9c99b0a772a1f1b581f12afca4d901295beefb6de717fb7c4a"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M14", "ec8dd93bb3bdeb6e0106179f9c8ac91be65b9da68f1285380f9c5960c35e8b3e"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M2", "5fd223c594488aed20ed0f796c502757d3081aba179bcb04f3f9d9ced36b6739"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M3", "a56232265fe951982f07842547fb95444f072840e8188d5c88970406175f1b2f"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M4", "db0ff5dc2f5addcc3116cd0ccdfd8455e57c497b7b2082fd6f60f47afd384201"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M5", "cbf3cac4a83887f32bd101701596b23124fbe512807a341f996c060634632919"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M6", "9817776f2588a945bc7b4acf665bb4548fc5e89c60a84190887e39e54213bad1"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M7", "51bea93d8f2696fa89247915e911f218df746cd8c3eee5fa5b0ab74a08be8351"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M8", "f74dbb88b13f0dd323e90143c1e22620e4370a0d5804b0a7bd86eb261c8a8c7f"),
    ("https://physionet-open.s3.amazonaws.com/meditation/1.0.0/data/metron/M9", "090e9a29686a6382fc541a6d4ea8ebac724a63dcf2a5e56f147ee7b6398a0be2"),
]
# Does heart rate around its set-point behave as an Ornstein-Uhlenbeck (OU) process?
# P5 reads kappa ~ 1/tau_c and T ~ var/tau_c, which holds only for OU (exponential ACF).
# Statistic: median over 5-min windows (1 Hz) of the ACF minimum at lags <= 60 s, compared
# with OU surrogates of the same length, window count and (calibrated) 1/e time. Stdlib only.
import json, random
from bisect import bisect_left
from math import exp, log, sqrt, sumprod
from statistics import mean, median, stdev

N, LAG, NS, E = 300, 60, 200, exp(-1)
rng = random.Random(0)

def tau_min(x):
    m = sum(x) / N
    x = [v - m for v in x]
    c0 = sumprod(x, x)
    c = [1.0] + [sumprod(x[:N - k], x[k:]) / c0 for k in range(1, LAG + 1)]
    k = next((i for i, v in enumerate(c) if v < E), None)
    tau = LAG if k is None else k - 1 + (c[k - 1] - E) / (c[k - 1] - c[k])
    return tau, min(c)

def ou(tau):
    p = exp(-1 / tau)
    s = sqrt(1 - p * p)
    v = rng.gauss(0, 1)
    x = [v]
    for _ in range(N - 1):
        v = p * v + s * rng.gauss(0, 1)
        x.append(v)
    return x

GRID = [0.5 * 160 ** (i / 24) for i in range(25)]
CAL = []
for g in GRID:
    c = median(tau_min(ou(g))[0] for _ in range(300))
    CAL.append(max(c, CAL[-1]) if CAL else c)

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

def record(name):
    w = windows(name)
    r = [tau_min(x) for x in w]
    tau, mn = median(a for a, _ in r), median(b for _, b in r)
    true = interp(tau, CAL, GRID)
    s = [median(tau_min(ou(true))[1] for _ in w) for _ in range(NS)]
    p = (1 + sum(v <= mn for v in s)) / (NS + 1)
    var = median(stdev(x) ** 2 for x in w)
    return tau, var, mn, median(s), p, len(w)


def peak_hz(name):
    # strongest cosine component of the 5-min windows between 0.03 and 0.45 Hz
    from math import cos, pi, sin
    w = windows(name)
    best = (0, 0)
    for k in range(9, 136):
        c = [cos(2 * pi * k * i / N) for i in range(N)]
        s = [sin(2 * pi * k * i / N) for i in range(N)]
        p = 0
        for x in w:
            m = sum(x) / N
            y = [v - m for v in x]
            p += (sumprod(y, c) ** 2 + sumprod(y, s) ** 2) / sumprod(y, y)
        best = max(best, (p, k / N))
    return best[1]

names = [u.rsplit("/", 1)[1] for u, _ in DATA]
X = [record(n) for n in names]
print(json.dumps({"n": len(X), "beyond_OU_p05": sum(r[4] < 0.05 for r in X),
    "windows_per_person": sorted(r[5] for r in X),
    "acf_min_median": round(median(r[2] for r in X), 3),
    "OU_acf_min_median": round(median(r[3] for r in X), 3),
    "tau_s_median": round(median(r[0] for r in X), 2),
    "p_values": sorted(round(r[4], 3) for r in X),
    "peak_hz": sorted(round(peak_hz(n), 3) for n in names)}))
