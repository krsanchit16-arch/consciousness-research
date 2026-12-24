# Is heart rate less OU-like in meditation than in people not meditating (PhysioNet meditation db)?
# Per 5-min window (1 Hz, cleaning as in de55e7db): ACF minimum at lags <= 60 s against OU
# surrogates of the same length and calibrated 1/e time. Window flagged if p < .05.
# Person score = share of windows flagged, so record length does not buy significance.
# At most 24 evenly spaced windows per person. Controls: normal (N), ironman (I).
import json
import numpy as np
from scipy.signal import lfilter
from scipy.stats import mannwhitneyu

N, LAG, E, NS = 300, 60, np.exp(-1), 2000
rng = np.random.default_rng(0)


def tau_min(X):
    X = X - X.mean(1, keepdims=True)
    P = np.abs(np.fft.rfft(X, 2 * N, axis=1)) ** 2
    c = np.fft.irfft(P, axis=1)[:, :LAG + 1]
    c = c / c[:, :1]
    below = c < E
    k = np.where(below.any(1), below.argmax(1), LAG)
    i = np.arange(len(c))
    tau = np.where(below.any(1), k - 1 + (c[i, k - 1] - E) / (c[i, k - 1] - c[i, k]), LAG)
    return tau, c.min(1)


GRID = 0.5 * 160 ** (np.arange(49) / 48)
CAL, MINS = [], []
for g in GRID:
    p = np.exp(-1 / g)
    x0 = rng.normal(size=(NS, 1))
    x = lfilter([np.sqrt(1 - p * p)], [1, -p], rng.normal(size=(NS, N)), axis=1, zi=p * x0)[0]
    t, m = tau_min(x)
    CAL.append(np.median(t))
    MINS.append(m)
CAL = np.maximum.accumulate(CAL)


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
    d = np.array(d)
    h = d[:, 1]
    keep = [abs(h[i] / np.median(h[max(0, i - 5):i + 6]) - 1) < 0.3 for i in range(len(h))]
    t, h = d[keep].T
    w = []
    a = d[0, 0]
    while a + N <= d[-1, 0]:
        s = (t >= a) & (t < a + N)
        if s.sum() >= 150 and np.diff(t[s]).max() <= 10:
            w.append(np.interp(a + np.arange(N), t[s], h[s]))
        a += N
    if len(w) > 24:
        w = [w[i] for i in np.linspace(0, len(w) - 1, 24).astype(int)]
    return np.array(w)


def person(name):
    w = windows(name)
    if not len(w):
        return None
    tau, mn = tau_min(w)
    g = [np.abs(CAL - t).argmin() for t in tau]
    p = np.array([(1 + (MINS[k] <= m).sum()) / (NS + 1) for k, m in zip(g, mn)])
    y = (w - w.mean(1, keepdims=True)) / w.std(1, keepdims=True)
    P = np.abs(np.fft.rfft(y, axis=1)) ** 2
    pk = (9 + P[:, 9:136].argmax(1)) / N       # strongest rhythm, .03-.45 Hz
    return {"share": (p < 0.05).mean(), "n": len(w), "flag": p < 0.05, "pk": pk}


names = [u.rsplit("/", 1)[1] for u, _ in DATA]
G = {"med": [n for n in names if n.endswith(".med")], "pre": [n for n in names if n.endswith(".pre")],
     "normal": [n for n in names if n[0] == "N"], "ironman": [n for n in names if n[0] == "I"]}
R = {k: [r for r in map(person, v) if r] for k, v in G.items()}
C = [r for r in R["normal"] + R["ironman"] if r["n"] >= 3]
m, c = (np.array([r["share"] for r in x]) for x in (R["med"], C))
U, pv = mannwhitneyu(m, c, alternative="greater")
b = [np.median(rng.choice(m, len(m))) - np.median(rng.choice(c, len(c))) for _ in range(4000)]
out = {"p_one_sided": round(float(pv), 4), "auc": round(float(U) / len(m) / len(c), 3),
       "median_diff": round(float(np.median(m) - np.median(c)), 3),
       "median_diff_ci": [round(float(v), 3) for v in np.percentile(b, [2.5, 97.5])],
       "n_med": len(m), "n_controls": len(c), "control_median": round(float(np.median(c)), 3)}
for k, v in R.items():
    f = np.concatenate([r["flag"] for r in v])
    pk = np.concatenate([r["pk"] for r in v])
    slow = (pk >= 0.04) & (pk <= 0.15)
    out[k] = {"people": len(v), "windows": len(f), "share_median": round(float(np.median([r["share"] for r in v])), 3),
              "share_iqr": [round(float(q), 3) for q in np.percentile([r["share"] for r in v], [25, 75])],
              "slow_peak_windows": int(slow.sum()), "flagged_slow": int(f[slow].sum()),
              "flagged_other": int(f[~slow].sum()), "peak_hz_median": round(float(np.median(pk)), 3)}
out["verdict"] = "void" if len(c) < 15 else "held" if pv < 0.05 and np.median(c) < 0.5 else "failed"
print(json.dumps(out))
