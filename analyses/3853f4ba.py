"""Test of 3853f4ba on PhysioNet 'meditation' (Peng 1999): 8 Chi + 4 Kundalini, pre vs during.
Set-point = mean HR. HRV = median SDNN over 5-min windows. Rhythm vs noise, 0.025-0.35 Hz (Welch,
128 s Hann, 50% overlap): share of power within +-0.015 Hz of the peak, and the power left
outside it (broadband, the proxy for D). Paired across people, 95% t CI. Stdlib only."""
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
