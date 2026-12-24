
# DATA and read_edf above are phil1's, copied from analyses/7e409590.py. Below: same V, five bands.
# V = var(L+R)/(var L + var R) across trials: 0 shared budget, 1 independent, 2 common gain.
LAP = {"C3": ["FC3", "CP3", "C1", "C5"], "C4": ["FC4", "CP4", "C2", "C6"]}
BANDS = {"theta": (4, 8), "alpha": (8, 13), "beta": (13, 30), "gamma": (30, 45), "total": (4, 45)}
BASIS = {}


def power(x, fs):
    """Hann-windowed power at each bin in 4-45 Hz, as {Hz: power}."""
    m = len(x)
    if (m, fs) not in BASIS:
        w = [.5 - .5 * math.cos(2 * math.pi * i / (m - 1)) for i in range(m)]
        BASIS[m, fs] = [(k * fs / m, [w[i] * math.cos(2 * math.pi * k * i / m) for i in range(m)],
                         [w[i] * math.sin(2 * math.pi * k * i / m) for i in range(m)])
                        for k in range(m // 2) if 4 <= k * fs / m <= 45]
    mu = fmean(x)
    x = [v - mu for v in x]
    return {f: math.sumprod(x, c) ** 2 + math.sumprod(x, s) ** 2 for f, c, s in BASIS[m, fs]}


def V(rows):
    return variance([sum(r) for r in rows]) / sum(variance(c) for c in zip(*rows))


def wilcoxon(d):                                                # exact two-sided signed rank, no ties
    o = sorted(d, key=abs)
    n = len(o)
    W = sum(i + 1 for i, v in enumerate(o) if v > 0)
    c = [1] + [0] * (n * (n + 1) // 2)
    for r in range(1, n + 1):
        for s in range(len(c) - 1, r - 1, -1):
            c[s] += c[s - r]
    W = min(W, n * (n + 1) // 2 - W)
    return min(1.0, 2 * sum(c[:W + 1]) / 2 ** n)


def subject(files):
    rows = {b: [] for b in BANDS}
    for fn in files:
        X, ann, fs = read_edf(fn)
        run = {b: [] for b in BANDS}
        for t, k in ann:
            i0, m = int((t + .5) * fs), int(3 * fs)
            if k == "T0" or i0 + m > len(X["C3"]):
                continue
            P = []
            for c, nb in LAP.items():
                near = [sum(v) / 4 for v in zip(*(X[q][i0:i0 + m] for q in nb))]
                P.append(power([a - b for a, b in zip(X[c][i0:i0 + m], near)], fs))
            for b, (lo, hi) in BANDS.items():
                run[b].append([fmean(p for f, p in q.items() if lo <= f <= hi) for q in P])
        for b, r in run.items():                                # each side to mean 1 within a run
            g = [fmean(c) for c in zip(*r)]
            rows[b] += [[v / q for v, q in zip(x, g)] for x in r]
    return {b: V(r) for b, r in rows.items()}


subs = sorted({Path(u).name[:4] for u, _ in DATA})
R = [subject([f"data/{s}R{r}.edf" for r in ("04", "08", "12")]) for s in subs]
out = {"n_subjects": len(R)}
for b in BANDS:
    v = [r[b] for r in R]
    out[b] = [round(median(v), 4), round(wilcoxon([x - 1 for x in v]), 5), sum(x < 1 for x in v)]
out["verdict"] = "failed" if any(out[b][0] < 1 and out[b][1] < .01 for b in BANDS) else "held"
print(json.dumps(out))
