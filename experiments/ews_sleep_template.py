"""Test of 1fbefb92 (critical slowing before layer jumps) on PhysioNet Sleep-EDF, one night per
subject. Design fixed before any recording was opened.
Jumps: W->sleep and N2->(W or REM). Pre-jump state constant for 330 s, new state held >= 60 s.
Signal: log band power in 1-s bins (Pz-Oz alpha 8-12 Hz; Fpz-Cz delta 0.5-4 Hz).
Indicator: lag-1 autocorrelation and log variance after linear detrending, late window
[-180,-30] s minus early [-330,-180] s (30 s guard = scoring resolution).
Control: same statistic at points in the same state with no change for 300 s after, within
60 min of sleep. Effect = jump minus control per subject; mean and 95% t CI over subjects.
Prediction: both indicators rise (CI above 0)."""
DATA = @DATA@
import json, re
import numpy as np
from scipy import signal, stats

def load(psg, hyp):
    raw = open("data/" + psg, "rb").read()
    ns, nrec = int(raw[252:256]), int(raw[236:244])
    def field(off, w):
        a = 256 + off * ns
        return [raw[a + i * w:a + (i + 1) * w].decode("latin1").strip() for i in range(ns)]
    lab, spr = field(0, 16), [int(v) for v in field(216, 8)]
    dur, start = float(raw[244:252]), int(raw[184:192])
    rec = np.frombuffer(raw[start:start + 2 * sum(spr) * nrec], "<i2").reshape(nrec, -1)
    out = []
    for name, lo, hi in (("EEG Pz-Oz", 8, 12), ("EEG Fpz-Cz", 0.5, 4)):
        i = lab.index(name)
        o = sum(spr[:i])
        x = rec[:, o:o + spr[i]].astype(float).ravel()
        fs = int(round(spr[i] / dur))
        y = signal.sosfiltfilt(signal.butter(4, [lo, hi], "band", fs=fs, output="sos"), x)
        y = y[:len(y) // fs * fs].reshape(-1, fs)
        out.append(np.log((y ** 2).mean(1) + 1e-3))
    st = np.full(len(out[0]), "?")
    txt = open("data/" + hyp, "rb").read()
    for a, d, s in re.findall(rb"\+(\d+)\x15(\d+)\x14Sleep stage (.)\x14", txt):
        st[int(a):int(a) + int(d)] = s.decode()
    return out, st

def indicators(x):
    x = signal.detrend(x)
    return np.array([np.corrcoef(x[:-1], x[1:])[0, 1], np.log(x.var() + 1e-12)])

def stat(x, t):
    return indicators(x[t - 180:t - 30]) - indicators(x[t - 330:t - 180])

def subject(psg, hyp):
    sigs, st = load(psg, hyp)
    asleep = np.flatnonzero(np.isin(st, list("1234R")))
    lo, hi = max(asleep[0] - 3600, 330), min(asleep[-1] + 3600, len(st) - 300)
    res = {}
    for key, pre, post in (("sleep_onset", "W", "1234R"), ("n2_exit", "2", "WR")):
        jumps, ctrl = [], []
        for t in range(lo // 30 * 30 + 30, hi, 30):
            if not (st[t - 330:t] == pre).all():
                continue
            if np.isin(st[t:t + 60], list(post)).all():
                jumps.append(t)
            elif (st[t:t + 300] == pre).all():
                ctrl.append(t)
        if jumps and len(ctrl) >= 3:
            res[key] = (len(jumps), len(ctrl), np.array(
                [np.mean([stat(x, t) for t in jumps], 0) - np.mean([stat(x, t) for t in ctrl], 0)
                 for x in sigs]),
                np.array([np.mean([x[t + 30:t + 60].mean() - x[t - 60:t - 30].mean() for t in jumps])
                          for x in sigs]))
    return res

def ci(d):
    m, e = d.mean(), stats.sem(d) * stats.t.ppf(0.975, len(d) - 1)
    return [round(float(v), 4) for v in (m, m - e, m + e)]

names = [u.split("/")[-1] for u, _ in DATA]
R = [subject(names[i], names[i + 1]) for i in range(0, len(names), 2)]
out = {"recordings": len(R)}
for key in ("sleep_onset", "n2_exit"):
    r = [q[key] for q in R if key in q]
    out[key + "_subjects"] = len(r)
    out[key + "_jumps"] = sum(q[0] for q in r)
    out[key + "_controls"] = sum(q[1] for q in r)
    E, L = np.array([q[2] for q in r]), np.array([q[3] for q in r])
    for i, band in enumerate(("alpha", "delta")):
        out[f"{key}_{band}_dAC1_ci"] = ci(E[:, i, 0])
        out[f"{key}_{band}_dlogvar_ci"] = ci(E[:, i, 1])
        out[f"{key}_{band}_level_shift_ci"] = ci(L[:, i])
print(json.dumps(out))
