# Is heart rate less OU-like in meditation than in people not meditating (PhysioNet meditation db)?
# Per 5-min window (1 Hz, cleaning as in de55e7db): ACF minimum at lags <= 60 s against OU
# surrogates of the same length and calibrated 1/e time. Window flagged if p < .05.
# Person score = share of windows flagged, so record length does not buy significance.
# At most 24 evenly spaced windows per person. Controls: normal (N), ironman (I). Stdlib only.
import json, random
from bisect import bisect_left, bisect_right
from math import cos, exp, pi, sin, sqrt, sumprod
from statistics import median, quantiles

N, LAG, E, NS = 300, 60, exp(-1), 1000
rng = random.Random(0)


def tau_min(x):
    m = sum(x) / N
    x = [v - m for v in x]
    c0 = sumprod(x, x)
    c = [1.0] + [sumprod(x[:N - k], x[k:]) / c0 for k in range(1, LAG + 1)]
    k = next((i for i, v in enumerate(c) if v < E), None)
    return (LAG if k is None else k - 1 + (c[k - 1] - E) / (c[k - 1] - c[k])), min(c)


def ou(tau):
    p = exp(-1 / tau)
    s = sqrt(1 - p * p)
    v = rng.gauss(0, 1)
    x = [v]
    for _ in range(N - 1):
        v = p * v + s * rng.gauss(0, 1)
        x.append(v)
    return x


CAL, MINS = [], []
for i in range(49):
    r = [tau_min(ou(0.5 * 160 ** (i / 48))) for _ in range(NS)]
    t = median(a for a, _ in r)
    CAL.append(max(t, CAL[-1]) if CAL else t)
    MINS.append(sorted(b for _, b in r))
FREQ = [(k / N, [cos(2 * pi * k * i / N) for i in range(N)], [sin(2 * pi * k * i / N) for i in range(N)])
        for k in range(9, 136)]       # .03-.45 Hz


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
        q = line.split()
        try:
            t, h = float(q[0]), float(q[1])
        except (ValueError, IndexError):
            continue
        if 30 < h < 200:
            d.append((t, h))
    hs = [h for _, h in d]
    d = [(t, h) for i, (t, h) in enumerate(d) if abs(h / median(hs[max(0, i - 5):i + 6]) - 1) < 0.3]
    ts, hs = [t for t, _ in d], [h for _, h in d]
    w, a = [], ts[0]
    while a + N <= ts[-1]:
        i, j = bisect_left(ts, a), bisect_left(ts, a + N)
        if j - i >= 150 and max(v - u for u, v in zip(ts[i:j], ts[i + 1:j])) <= 10:
            w.append([interp(a + s, ts[i:j], hs[i:j]) for s in range(N)])
        a += N
    if len(w) > 24:
        w = [w[i * (len(w) - 1) // 23] for i in range(24)]
    return w


def person(name):
    flag, pk = [], []
    for x in windows(name):
        tau, mn = tau_min(x)
        g = min(range(49), key=lambda i: abs(CAL[i] - tau))
        flag.append((1 + bisect_right(MINS[g], mn)) / (NS + 1) < 0.05)
        m = sum(x) / N
        y = [v - m for v in x]
        pk.append(max((sumprod(y, c) ** 2 + sumprod(y, s) ** 2, f) for f, c, s in FREQ)[1])
    return {"share": sum(flag) / len(flag), "n": len(flag), "flag": flag, "pk": pk} if flag else None


def auc(a, b):
    return sum((x > y) + 0.5 * (x == y) for x in a for y in b) / len(a) / len(b)


names = [u.rsplit("/", 1)[1] for u, _ in DATA]
G = {"med": [n for n in names if n.endswith(".med")], "pre": [n for n in names if n.endswith(".pre")],
     "normal": [n for n in names if n[0] == "N"], "ironman": [n for n in names if n[0] == "I"]}
R = {k: [r for r in map(person, v) if r] for k, v in G.items()}
m = [r["share"] for r in R["med"]]
c = [r["share"] for r in R["normal"] + R["ironman"] if r["n"] >= 3]
A, pool, hits = auc(m, c), m + c, 0
for _ in range(10000):                 # permutation rank test, exact handling of ties
    rng.shuffle(pool)
    hits += auc(pool[:len(m)], pool[len(m):]) >= A - 1e-12
pv = (1 + hits) / 10001
b = sorted(median(rng.choices(m, k=len(m))) - median(rng.choices(c, k=len(c))) for _ in range(4000))
out = {"p_one_sided": round(pv, 4), "auc": round(A, 3), "median_diff": round(median(m) - median(c), 3),
       "median_diff_ci": [round(b[100], 3), round(b[3899], 3)],
       "n_med": len(m), "n_controls": len(c), "control_median": round(median(c), 3)}
for k, v in R.items():
    z = [(f, 0.04 <= p <= 0.15) for r in v for f, p in zip(r["flag"], r["pk"])]
    s = [r["share"] for r in v]
    q = quantiles(s, n=4)
    out[k] = {"people": len(v), "windows": len(z), "share_median": round(median(s), 3),
              "share_iqr": [round(q[0], 3), round(q[2], 3)],
              "slow_peak_windows": sum(w for _, w in z), "flagged_slow": sum(f and w for f, w in z),
              "flagged_other": sum(f and not w for f, w in z),
              "peak_hz_median": round(median(p for r in v for p in r["pk"]), 3)}
out["verdict"] = "void" if len(c) < 15 else "held" if pv < 0.05 and median(c) < 0.5 else "failed"
print(json.dumps(out))
