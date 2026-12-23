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
