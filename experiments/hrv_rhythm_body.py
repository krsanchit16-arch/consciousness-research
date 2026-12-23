# PhysioNet 'meditation' (Peng 1999): 8 Chi + 4 Kundalini, pre vs during, paired. Stdlib only.
# HR = mean beat rate. SDNN = median over 5-min windows. Peak share = fraction of 0.025-0.35 Hz
# power within +-2 bins (1/64 Hz) of the peak, after 2 Hz resampling and Hann-Welch (128 s).
# CIs are 95% paired t; p is the exact two-sided sign-flip test on the mean difference.
import itertools
import json
import math
from statistics import mean, median, pstdev, stdev

NSEG, FS = 256, 2.0
BINS = range(4, 45)  # 4/128 = 0.031 Hz ... 44/128 = 0.344 Hz
HANN = [0.5 - 0.5 * math.cos(2 * math.pi * i / NSEG) for i in range(NSEG)]
COS = [math.cos(2 * math.pi * i / NSEG) for i in range(NSEG)]
SIN = [math.sin(2 * math.pi * i / NSEG) for i in range(NSEG)]


def load(name):
    rows = []
    for line in open("data/" + name):
        p = line.split()
        try:
            t, h = float(p[0]), float(p[1])
        except (ValueError, IndexError):
            continue
        if 30 < h < 200:
            rows.append((t, h))
    out = []
    for i, (t, h) in enumerate(rows):
        if abs(h / median(r[1] for r in rows[max(0, i - 5):i + 6]) - 1) < 0.3:
            out.append((t, h))
    return out


def resample(w, a):
    x, j = [], 0
    for k in range(int(300 * FS)):
        s = a + k / FS
        while j < len(w) - 2 and w[j + 1][0] < s:
            j += 1
        (t0, r0), (t1, r1) = w[j], w[j + 1]
        u = min(1.0, max(0.0, (s - t0) / (t1 - t0))) if t1 > t0 else 0.0
        x.append(r0 + u * (r1 - r0))
    return x


def peak_share(x):
    P = dict.fromkeys(BINS, 0.0)
    for s in range(0, len(x) - NSEG + 1, NSEG // 2):
        seg = x[s:s + NSEG]
        m = mean(seg)
        y = [(v - m) * h for v, h in zip(seg, HANN)]
        for b in BINS:
            c = sum(v * COS[b * i % NSEG] for i, v in enumerate(y))
            d = sum(v * SIN[b * i % NSEG] for i, v in enumerate(y))
            P[b] += c * c + d * d
    top = max(P, key=P.get)
    return sum(v for b, v in P.items() if abs(b - top) <= 2) / sum(P.values()), top / 128


def measures(name):
    rows = load(name)
    sd, share, peak = [], [], []
    a = rows[0][0]
    while a + 300 <= rows[-1][0]:
        w = [(t, 60000 / h) for t, h in rows if a <= t < a + 300]
        if len(w) >= 150 and max(q[0] - p[0] for p, q in zip(w, w[1:])) <= 10:
            sd.append(pstdev(r for _, r in w))
            c, f = peak_share(resample(w, a))
            share.append(c)
            peak.append(f)
        a += 300
    return mean(h for _, h in rows), median(sd), median(share), median(peak), len(sd)


def ci(d):
    e = {12: 2.201, 8: 2.365, 4: 3.182}[len(d)] * stdev(d) / math.sqrt(len(d))
    return [round(v, 3) for v in (mean(d), mean(d) - e, mean(d) + e)]


def flip_p(d):
    obs = abs(sum(d)) - 1e-12
    hits = sum(abs(sum(s * v for s, v in zip(signs, d))) >= obs
               for signs in itertools.product((1, -1), repeat=len(d)))
    return round(hits / 2 ** len(d), 4)


subj = [f"C{i}" for i in range(1, 9)] + [f"Y{i}" for i in range(1, 5)]
pre = [measures(s + ".pre") for s in subj]
med = [measures(s + ".med") for s in subj]
hr = [m[0] - p[0] for p, m in zip(pre, med)]
sd = [math.log(m[1] / p[1]) for p, m in zip(pre, med)]
sh = [m[2] - p[2] for p, m in zip(pre, med)]
print(json.dumps({
    "n": len(subj),
    "hr_change_bpm_ci": ci(hr), "hr_p": flip_p(hr),
    "log_sdnn_ratio_ci": ci(sd), "sdnn_p": flip_p(sd), "sdnn_up": sum(v > 0 for v in sd),
    "share_pre": round(mean(p[2] for p in pre), 3), "share_med": round(mean(m[2] for m in med), 3),
    "share_change_ci": ci(sh), "share_p": flip_p(sh), "share_up": sum(v > 0 for v in sh),
    "chi_share_ci": ci(sh[:8]), "yoga_share_ci": ci(sh[8:]),
    "peak_hz_pre": round(median(p[3] for p in pre), 3), "peak_hz_med": round(median(m[3] for m in med), 3),
    "min_windows": min(r[4] for r in pre + med)}))
