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

def ci(d):  # 95% paired t interval, 11 degrees of freedom
    m, e = mean(d), 2.200985 * stdev(d) / sqrt(len(d))
    return [round(v, 3) for v in (m, m - e, m + e)]

subj = ["C%d" % i for i in range(1, 9)] + ["Y%d" % i for i in range(1, 5)]
P = [record(s + ".pre") for s in subj]
M = [record(s + ".med") for s in subj]
out = {"n": len(subj), "min_windows": min(r[5] for r in P + M)}
for k, X in (("pre", P), ("med", M)):
    out[k] = {"records_beyond_OU_p05": sum(r[4] < 0.05 for r in X),
              "acf_min_median": round(median(r[2] for r in X), 3),
              "OU_acf_min_median": round(median(r[3] for r in X), 3),
              "tau_s_median": round(median(r[0] for r in X), 2)}
Z = list(zip(P, M))
out["undershoot_excess_change_ci"] = ci([(m[2] - m[3]) - (p[2] - p[3]) for p, m in Z])
out["ln_tau_change_ci"] = ci([log(m[0] / p[0]) for p, m in Z])
out["ln_var_change_ci"] = ci([log(m[1] / p[1]) for p, m in Z])
out["ln_var_over_tau_change_ci"] = ci([log(m[1] / m[0]) - log(p[1] / p[0]) for p, m in Z])
print(json.dumps(out))
