"""bc7b15b1: OU split of RR-interval variance, pre vs during meditation (PhysioNet, 8 Chi +
4 Kundalini). ln var = ln D + ln tau with tau from the 2 s autocorrelation; the lowest
autocorrelation at 2-30 s lag is compared with OU surrogates. Paired, 95% t CI."""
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

FS, LAG, WIN = 2, 2, 300  # Hz, s, s

def acf(x):
    x = signal.detrend(x)
    c = np.correlate(x, x, "full")[len(x) - 1:] / np.arange(len(x), 0, -1)
    return x.var(), c[:30 * FS + 1] / c[0]

def fit(x):
    v, r = acf(x)
    tau = -LAG / np.log(np.clip(r[LAG * FS], 0.01, 0.999))
    return np.log(v), np.log(tau), r[LAG * FS:].min()

def record(name, rng):
    t, h = load(name)
    out = []
    for a in np.arange(t[0], t[-1] - WIN + 1e-9, WIN):
        m = (t >= a) & (t < a + WIN)
        if m.sum() < 150 or np.diff(t[m]).max() > 10:
            continue
        out.append(fit(np.interp(np.arange(a, a + WIN, 1 / FS), t[m], 60000 / h[m])))
    lv, lt, dip = np.median(out, axis=0)
    # OU surrogate at the fitted tau, same window and detrending
    phi = np.exp(-1 / (FS * np.exp(lt)))
    e = rng.standard_normal((200, WIN * FS + 400))
    s = signal.lfilter([1], [1, -phi], e, axis=1)[:, 400:]
    return lv, lt, lv - lt, dip, np.median([fit(x)[2] for x in s])

def ci(d):
    m, e = d.mean(), stats.sem(d) * stats.t.ppf(0.975, len(d) - 1)
    return [round(float(v), 3) for v in (m, m - e, m + e)]

rng = np.random.default_rng(0)
subj = ["C%d" % i for i in range(1, 9)] + ["Y%d" % i for i in range(1, 5)]
A = np.array([[record(s + e, rng) for e in (".pre", ".med")] for s in subj])
d = A[:, 1] - A[:, 0]
print(json.dumps({
    "n": len(subj),
    "dlog_var_ci": ci(d[:, 0]), "dlog_tau_ci": ci(d[:, 1]), "dlog_D_ci": ci(d[:, 2]),
    "tau_s_pre_med": [round(float(v), 2) for v in np.exp(np.median(A[:, :, 1], axis=0))],
    "acf_min_pre_med": [round(float(v), 3) for v in A[:, :, 3].mean(axis=0)],
    "ou_acf_min_pre_med": [round(float(v), 3) for v in A[:, :, 4].mean(axis=0)],
    "excess_dip_med_ci": ci(A[:, 1, 3] - A[:, 1, 4]),
    "excess_dip_change_ci": ci(d[:, 3] - d[:, 4])}))
