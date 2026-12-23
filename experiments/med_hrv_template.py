"""Test of 3853f4ba on PhysioNet 'meditation' (Peng 1999): 8 Chi + 4 Kundalini, pre vs during.
Set-point = mean HR. HRV = median SDNN over 5-min windows. Noise vs rhythm = share of
0.025-0.35 Hz power within +-0.015 Hz of its peak (same windows). Paired, 95% t CI."""
DATA = []
import json
import numpy as np
from scipy import signal, stats

def load(name):
    rows = []
    for line in open("data/" + name):
        p = line.split()
        try:
            rows.append((float(p[0]), float(p[1])))
        except (ValueError, IndexError):
            pass
    t, h = np.array(rows).T
    ok = (h > 30) & (h < 200)
    t, h = t[ok], h[ok]
    ok = abs(h / signal.medfilt(h, 11) - 1) < 0.3
    return t[ok], h[ok]

def measures(name):
    t, h = load(name)
    sd, conc, peak = [], [], []
    for a in np.arange(t[0], t[-1] - 300 + 1e-9, 300):
        m = (t >= a) & (t < a + 300)
        if m.sum() < 150 or np.diff(t[m]).max() > 10:
            continue
        rr = 60000 / h[m]
        sd.append(rr.std())
        x = np.interp(np.arange(a, a + 300, 0.25), t[m], rr)
        f, P = signal.welch(signal.detrend(x), 4, nperseg=512)
        b = (f >= 0.025) & (f <= 0.35)
        fp = f[b][P[b].argmax()]
        peak.append(fp)
        conc.append(P[b & (abs(f - fp) <= 0.015)].sum() / P[b].sum())
    return [h.mean(), np.median(sd), np.median(conc), np.median(peak), len(sd)]

def ci(d):
    m, e = d.mean(), stats.sem(d) * stats.t.ppf(0.975, len(d) - 1)
    return [round(float(v), 3) for v in (m, m - e, m + e)]

subj = ["C%d" % i for i in range(1, 9)] + ["Y%d" % i for i in range(1, 5)]
A = np.array([[measures(s + e) for e in (".pre", ".med")] for s in subj])
pre, med = A[:, 0], A[:, 1]
lr = np.log(med[:, 1] / pre[:, 1])
print(json.dumps({
    "n": len(subj),
    "hr_change_bpm_ci": ci(med[:, 0] - pre[:, 0]),
    "log_sdnn_ratio_ci": ci(lr),
    "sdnn_up_count": int((lr > 0).sum()),
    "sdnn_wilcoxon_p": round(float(stats.wilcoxon(lr).pvalue), 4),
    "peak_share_pre_med": [round(float(v), 3) for v in (pre[:, 2].mean(), med[:, 2].mean())],
    "peak_share_change_ci": ci(med[:, 2] - pre[:, 2]),
    "peak_hz_pre_med": [round(float(v), 3) for v in (np.median(pre[:, 3]), np.median(med[:, 3]))],
    "chi_log_sdnn_ci": ci(lr[:8]), "yoga_log_sdnn_ci": ci(lr[8:]),
    "min_windows": int(A[:, :, 4].min())}))
