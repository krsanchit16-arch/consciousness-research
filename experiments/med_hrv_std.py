"""Rebuild analyses/3853f4ba.py with a stdlib-only body (same DATA list), run it on the
hash-checked local records, and save its output as analyses/3853f4ba.json."""
import hashlib, pathlib, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "analyses/3853f4ba.py"
DOC = '''"""Test of 3853f4ba on PhysioNet 'meditation' (Peng 1999): 8 Chi + 4 Kundalini, pre vs during.
Set-point = mean HR. HRV = median SDNN over 5-min windows. Rhythm vs noise, 0.025-0.35 Hz (Welch,
128 s Hann, 50% overlap): share of power within +-0.015 Hz of the peak, and the power left
outside it (broadband, the proxy for D). Paired across people, 95% t CI. Stdlib only."""
'''
BODY = '''
import json, math
from bisect import bisect_right
from itertools import product
from statistics import mean, median, stdev, pstdev

NP, FS = 512, 4
KS = range(4, 45)  # bins k/128 Hz inside 0.025-0.35
HANN = [0.5 - 0.5 * math.cos(2 * math.pi * i / NP) for i in range(NP)]
COS = [[math.cos(2 * math.pi * k * i / NP) for i in range(NP)] for k in KS]
SIN = [[math.sin(2 * math.pi * k * i / NP) for i in range(NP)] for k in KS]

def load(name):
    rows = []
    for line in open("data/" + name):
        p = line.split()
        try:
            rows.append((float(p[0]), float(p[1])))
        except (ValueError, IndexError):
            pass
    rows = [r for r in rows if 30 < r[1] < 200]
    pad = [0.0] * 5 + [h for _, h in rows] + [0.0] * 5
    return [r for i, r in enumerate(rows)
            if abs(r[1] / (sorted(pad[i:i + 11])[5] or 1e-9) - 1) < 0.3]

def spectrum(t, rr, a):
    x = []
    for i in range(300 * FS):
        s = a + i / FS
        j = bisect_right(t, s)
        if j == 0 or j == len(t):
            x.append(rr[0] if j == 0 else rr[-1])
        else:
            x.append(rr[j-1] + (rr[j] - rr[j-1]) * (s - t[j-1]) / (t[j] - t[j-1]))
    n, mx = len(x), mean(x)
    c = (n - 1) / 2
    slope = sum((i - c) * v for i, v in enumerate(x)) / sum((i - c) ** 2 for i in range(n))
    x = [v - mx - slope * (i - c) for i, v in enumerate(x)]
    P = [0.0] * len(KS)
    for st in range(0, n - NP + 1, NP // 2):
        seg = x[st:st + NP]
        m = mean(seg)
        seg = [(v - m) * w for v, w in zip(seg, HANN)]
        for q in range(len(KS)):
            P[q] += (sum(map(float.__mul__, seg, COS[q])) ** 2
                     + sum(map(float.__mul__, seg, SIN[q])) ** 2)
    return P

def measures(name):
    d = load(name)
    sd, conc, peak, rest = [], [], [], []
    a = d[0][0]
    while a <= d[-1][0] - 300 + 1e-9:
        w = [r for r in d if a <= r[0] < a + 300]
        t = [r[0] for r in w]
        if len(w) >= 150 and max(v - u for u, v in zip(t, t[1:])) <= 10:
            rr = [60000 / r[1] for r in w]
            P = spectrum(t, rr, a)
            q = P.index(max(P))
            near, tot = sum(P[max(q - 1, 0):q + 2]), sum(P)
            sd.append(pstdev(rr))
            conc.append(near / tot)
            rest.append(tot - near)
            peak.append(KS[q] / 128)
        a += 300
    return [mean(r[1] for r in d), median(sd), median(conc), median(peak), median(rest), len(sd)]

T975 = {12: 2.200985, 8: 2.364624, 4: 3.182446}
def ci(d):
    m, e = mean(d), stdev(d) / math.sqrt(len(d)) * T975[len(d)]
    return [round(v, 3) for v in (m, m - e, m + e)]

def wilcoxon(d):  # exact two-sided
    order = sorted(range(len(d)), key=lambda i: abs(d[i]))
    w = sum(r + 1 for r, i in enumerate(order) if d[i] > 0)
    tot = len(d) * (len(d) + 1) // 2
    lo = min(w, tot - w)
    hits = sum(sum((r + 1) * b for r, b in enumerate(s)) <= lo for s in product((0, 1), repeat=len(d)))
    return round(min(1, 2 * hits / 2 ** len(d)), 4)

subj = ["C%d" % i for i in range(1, 9)] + ["Y%d" % i for i in range(1, 5)]
pre = [measures(s + ".pre") for s in subj]
med = [measures(s + ".med") for s in subj]
diff = lambda k: [m[k] - p[k] for p, m in zip(pre, med)]
logr = lambda k: [math.log(m[k] / p[k]) for p, m in zip(pre, med)]
hr, lr, lb, dc = diff(0), logr(1), logr(4), diff(2)
print(json.dumps({
    "n": len(subj),
    "hr_change_bpm_ci": ci(hr),
    "log_sdnn_ratio_ci": ci(lr),
    "sdnn_up_count": sum(v > 0 for v in lr),
    "sdnn_wilcoxon_p": wilcoxon(lr),
    "log_offpeak_power_ratio_ci": ci(lb),
    "offpeak_wilcoxon_p": wilcoxon(lb),
    "peak_share_pre_med": [round(mean(v[2] for v in g), 3) for g in (pre, med)],
    "peak_share_change_ci": ci(dc),
    "peak_share_wilcoxon_p": wilcoxon(dc),
    "peak_hz_pre_med": [round(median(v[3] for v in g), 3) for g in (pre, med)],
    "chi_log_sdnn_ci": ci(lr[:8]), "yoga_log_sdnn_ci": ci(lr[8:]),
    "min_windows": min(v[5] for v in pre + med)}))
'''
src = OUT.read_text()
data = src[src.index("DATA = ["):src.index("\n]") + 2]
OUT.write_text(DOC + data + BODY)
with tempfile.TemporaryDirectory() as d:
    (pathlib.Path(d) / "data").mkdir()
    pairs = re.findall(r'/([CY]\d\.(?:pre|med))", "(\w+)"', data)
    for name, sha in pairs:
        f = ROOT / "sources/data" / ("med_" + name)
        assert hashlib.sha256(f.read_bytes()).hexdigest() == sha, name
        shutil.copy(f, pathlib.Path(d) / "data" / name)
    r = subprocess.run([sys.executable, "-I", str(OUT)], cwd=d, capture_output=True, text=True)
print(len(pairs), "files\n", r.stdout, r.stderr[-600:])
if r.returncode == 0:
    (ROOT / "analyses/3853f4ba.json").write_text(r.stdout)
