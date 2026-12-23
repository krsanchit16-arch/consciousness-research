"""Stdlib port of med_hrv_template.py (numpy absent here): same windows, filters and measures.
Writes analyses/3853f4ba.{py,json} from local hash-checked files, then runs replicate.py check."""
import pathlib, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
BODY = r'''
import json, math
from itertools import product
from operator import mul
from statistics import mean, median, pstdev, stdev

T975 = {11: 2.200985, 7: 2.364624, 3: 3.182446}  # t quantiles by df
NP, FS = 512, 4
HANN = [0.5 - 0.5 * math.cos(2 * math.pi * i / NP) for i in range(NP)]
BINS = [k for k in range(NP) if 0.025 <= k * FS / NP <= 0.35]
COS = {k: [w * math.cos(2 * math.pi * k * i / NP) for i, w in enumerate(HANN)] for k in BINS}
SIN = {k: [w * math.sin(2 * math.pi * k * i / NP) for i, w in enumerate(HANN)] for k in BINS}

def load(name):
    rows = []
    for line in open("data/" + name):
        p = line.split()
        try:
            r = float(p[0]), float(p[1])
        except (ValueError, IndexError):
            continue
        if 30 < r[1] < 200:
            rows.append(r)
    pad = [0.0] * 5 + [h for _, h in rows] + [0.0] * 5
    med = [sorted(pad[i:i + 11])[5] for i in range(len(rows))]
    return [r for r, m in zip(rows, med) if m > 0 and abs(r[1] / m - 1) < 0.3]

def spectrum(tt, rr, a):
    x, j = [], 0
    for i in range(300 * FS):
        s = a + i / FS
        while j < len(tt) - 2 and tt[j + 1] < s:
            j += 1
        u = min(1.0, max(0.0, (s - tt[j]) / (tt[j + 1] - tt[j])))
        x.append(rr[j] + u * (rr[j + 1] - rr[j]))
    n, mx = len(x), mean(x)
    c = (n - 1) / 2
    b = sum((i - c) * (v - mx) for i, v in enumerate(x)) / sum((i - c) ** 2 for i in range(n))
    x = [v - mx - b * (i - c) for i, v in enumerate(x)]
    P = dict.fromkeys(BINS, 0.0)
    for s in range(0, n - NP + 1, NP // 2):
        seg = x[s:s + NP]
        ms = mean(seg)
        seg = [v - ms for v in seg]
        for k in BINS:
            P[k] += sum(map(mul, seg, COS[k])) ** 2 + sum(map(mul, seg, SIN[k])) ** 2
    return P

def measures(name):
    d = load(name)
    sd, conc, peak = [], [], []
    a = d[0][0]
    while a + 300 <= d[-1][0]:
        w = [r for r in d if a <= r[0] < a + 300]
        tt = [r[0] for r in w]
        if len(w) >= 150 and max(q - p for p, q in zip(tt, tt[1:])) <= 10:
            rr = [60000 / r[1] for r in w]
            sd.append(pstdev(rr))
            P = spectrum(tt, rr, a)
            kp = max(BINS, key=P.get)
            peak.append(kp * FS / NP)
            conc.append(sum(P[k] for k in BINS if abs(k - kp) * FS / NP <= 0.015) / sum(P.values()))
        a += 300
    return [mean(r[1] for r in d), median(sd), median(conc), median(peak), len(sd)]

def ci(d):
    m, e = mean(d), stdev(d) / math.sqrt(len(d)) * T975[len(d) - 1]
    return [round(v, 3) for v in (m, m - e, m + e)]

def wilcoxon(d):  # exact two-sided signed-rank
    rank = {i: r + 1 for r, i in enumerate(sorted(range(len(d)), key=lambda i: abs(d[i])))}
    n, tot = len(d), len(d) * (len(d) + 1) / 2
    w = sum(rank[i] for i in range(n) if d[i] > 0)
    w = min(w, tot - w)
    hits = sum(sum((r + 1) * s for r, s in enumerate(g)) <= w for g in product((0, 1), repeat=n))
    return round(min(1.0, 2 * hits / 2 ** n), 4)

subj = ["C%d" % i for i in range(1, 9)] + ["Y%d" % i for i in range(1, 5)]
pre = [measures(s + ".pre") for s in subj]
med = [measures(s + ".med") for s in subj]
dhr = [m[0] - p[0] for p, m in zip(pre, med)]
lr = [math.log(m[1] / p[1]) for p, m in zip(pre, med)]
dc = [m[2] - p[2] for p, m in zip(pre, med)]
print(json.dumps({
    "n": len(subj),
    "hr_change_bpm_ci": ci(dhr), "hr_wilcoxon_p": wilcoxon(dhr),
    "chi_hr_ci": ci(dhr[:8]), "yoga_hr_ci": ci(dhr[8:]),
    "log_sdnn_ratio_ci": ci(lr), "sdnn_up_count": sum(v > 0 for v in lr),
    "sdnn_wilcoxon_p": wilcoxon(lr),
    "chi_log_sdnn_ci": ci(lr[:8]), "yoga_log_sdnn_ci": ci(lr[8:]),
    "peak_share_pre_med": [round(mean(r[2] for r in g), 3) for g in (pre, med)],
    "peak_share_change_ci": ci(dc), "peak_share_wilcoxon_p": wilcoxon(dc),
    "peak_hz_pre_med": [round(median(r[3] for r in g), 3) for g in (pre, med)],
    "min_windows": min(r[4] for r in pre + med)}))
'''
out = ROOT / "analyses/3853f4ba.py"
head = out.read_text().split("\n]\n")[0] + "\n]\n"
out.write_text(head + BODY.lstrip("\n"))
with tempfile.TemporaryDirectory() as d:
    (pathlib.Path(d) / "data").mkdir()
    for f in (ROOT / "sources/data").glob("med_[CY]*"):
        shutil.copy(f, pathlib.Path(d) / "data" / f.name[4:])
    r = subprocess.run([sys.executable, "-I", str(out)], cwd=d, capture_output=True, text=True, timeout=300)
print(r.stdout, r.stderr[-500:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    c = subprocess.run([sys.executable, "replicate.py", "check", "3853f4ba"], cwd=ROOT,
                       capture_output=True, text=True)
    print((c.stdout + c.stderr)[-700:])
