"""Order (g2) and shared budget (V) in theta, beta, low gamma: ds004100 ECoG."""
DATA = [
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP064/ses-presurgery/ieeg/sub-HUP064_ses-presurgery_task-interictal_acq-ecog_run-02_ieeg.edf",
     "efb570660c9b077cb334a94b1d7d613256409832a301240fe97f5ef4ca1bbe10"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP064/ses-presurgery/ieeg/sub-HUP064_ses-presurgery_task-interictal_acq-ecog_run-02_channels.tsv",
     "306292a8d4f67143bc91600673d342aa3c598b385afb5b9108bb81a30858d7c8"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP065/ses-presurgery/ieeg/sub-HUP065_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "99d3d251ccea2612101111bccdddaff961fd25c2b06f3e1a0de03d9f73ce6590"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP065/ses-presurgery/ieeg/sub-HUP065_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "91a9a12e0b5c4360964102ea89cbea4b84037b84f3cf927132bb00d8dcfde4e0"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP070/ses-presurgery/ieeg/sub-HUP070_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "7363896d8e9407ac0ce32a6d8884568f4dd6a74b48c19552dce470bdac6d13bc"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP070/ses-presurgery/ieeg/sub-HUP070_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "be463f04b92bd587f2fe163d9aa05129b62433788930b2414635af5861430c68"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP074/ses-presurgery/ieeg/sub-HUP074_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "63575fd1d7549093f4496119020b489fba72f64e61913a59873f3c4ce69773ea"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP074/ses-presurgery/ieeg/sub-HUP074_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "a286b0f626f39c6b90e4667a2a0c5e3666571c116e8ad6e8de4da56cd652a92b"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP075/ses-presurgery/ieeg/sub-HUP075_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "1dde51fca87729bfffa53009e3b7bd7dd5013027023b4bc0710cb47a8b46b5a0"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP075/ses-presurgery/ieeg/sub-HUP075_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "60152d1ba299d538396a55c8b48719d4bd5e319f873d64a8934225aa2d8a2110"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP080/ses-presurgery/ieeg/sub-HUP080_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "4df4b7b4399ed91b8ddc8a48b12121baf44f0afa9455ded2c7c24f23077d0cb5"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP080/ses-presurgery/ieeg/sub-HUP080_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "18c1ea5b64434a133a980cb90ad58c1437cd10e8e89ba9bc4fabef78df592f04"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP082/ses-presurgery/ieeg/sub-HUP082_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "9a67f34e8d4d2c4f8e43c60f43ffcedc2af644928f0453545db9bba5bdad329a"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP082/ses-presurgery/ieeg/sub-HUP082_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "a05d6ed5b4210857e722ffc4aac3f3b806e7a28b4c372bcfcefc596541be8bdc"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP086/ses-presurgery/ieeg/sub-HUP086_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "7312bd3dbd28c0814a88878775a70226e60f7ff580d9c59636fc347189e5bd29"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP086/ses-presurgery/ieeg/sub-HUP086_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "2c7e6df74c3e44a0cbbe95973067c5c33ad6925cde9b8736c96e6ff99f07b051"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP087/ses-presurgery/ieeg/sub-HUP087_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "2a2e9f74fa22d10e9e4030301fec2fa77af947a45ecf519d5d511cc7b81aaa19"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP087/ses-presurgery/ieeg/sub-HUP087_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "79a36702c45e5360c48a39ea7c6d97de5a1d0c4967fc87cb2f0a4fcc2ea233f0"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP088/ses-presurgery/ieeg/sub-HUP088_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "fa6aa0904edbbc1fc863577eb66c8ba1cd92798031714da638853b5a23c9d076"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP088/ses-presurgery/ieeg/sub-HUP088_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "48e749a0657bc17ba4d3862818e915f4e3e372ba4fed3b21c89eac9453ff4af3"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP089/ses-presurgery/ieeg/sub-HUP089_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "4bf4e0f5724abf8c46dbfbb024d52b4b22e56e1ec20ca4f049d5864918dd30b5"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP089/ses-presurgery/ieeg/sub-HUP089_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "01fbd180b7020122ecbde3f2f579c56d6405e599a5000a550d4fa2d27451e23d"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP094/ses-presurgery/ieeg/sub-HUP094_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "012abd3b941f5a87f40d8fdbf62147f163f10ce7b6b8fa46f9562732ffc1fc1d"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP094/ses-presurgery/ieeg/sub-HUP094_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "f937aa02f288f29b5f559403389912e0778bdc7a14c9466f70dced482650a61a"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP097/ses-presurgery/ieeg/sub-HUP097_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "ea0ece6c1a059b7624d244c529826f5e1b770e9094a36e4c4fa32fa975b6ea57"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP097/ses-presurgery/ieeg/sub-HUP097_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "e88551a1caa23b610213b823e5870e53bcd9b8ab5142516445779b3cbd990053"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP105/ses-presurgery/ieeg/sub-HUP105_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "d3bff8d8b90041d050be45e45a068fcc398916afef94c66ffeb5c27027d26b81"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP105/ses-presurgery/ieeg/sub-HUP105_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "65fe6cab1603a1afabc9b91033ccb9104e66b93253bf8ec63775d60793052fff"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP106/ses-presurgery/ieeg/sub-HUP106_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "f7bad76a2a351566d6487b3adcba77e4695c732deb41dd551f2a44b302efac5d"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP106/ses-presurgery/ieeg/sub-HUP106_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "c39ea98398183b94dda09b72d876de50057abca278ec0041cf7a0ffd3d79398a"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP107/ses-presurgery/ieeg/sub-HUP107_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "ca5b613d31e5084ca7f050d152e218f95ed790c946e7b41121d07a33ea8a3834"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP107/ses-presurgery/ieeg/sub-HUP107_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "51e34acb3bc2ef3349f72293f3c6ff1cf33d4b365808fc0feff362f81c33e5fa"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP111/ses-presurgery/ieeg/sub-HUP111_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "2c6a42b24c03c98485523f4e3549058f0979c554c8abeee3b748a0fe8ee215c3"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP111/ses-presurgery/ieeg/sub-HUP111_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "9c1f96dc74fae621498eee428654f09bd48e3c79ab20fb03d4faa82a0a930e20"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP114/ses-presurgery/ieeg/sub-HUP114_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "f927744643e9fca88c24de6cb88e78821804ba790549d4ba1a777cf37777192b"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP114/ses-presurgery/ieeg/sub-HUP114_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "5b74b9aade9e491ae9bddd4b1e7dbc2f6d4c11198185b1d5f41122111f49be11"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP123/ses-presurgery/ieeg/sub-HUP123_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "5ca97b3e36dce815a9d3e9744c439af829121c3549d0885ac53993248bf54e5f"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP123/ses-presurgery/ieeg/sub-HUP123_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "3a5e880a9d8cb2f9e80a8ae80ce237303437f87cd027d69218cdbc565d2f0f4b"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP126/ses-presurgery/ieeg/sub-HUP126_ses-presurgery_task-interictal_acq-ecog_run-01_ieeg.edf",
     "d230b3cdf2d1100ccf8b68563862ebd806f0e10301cc52ccd727ba4052dec8dd"),
    ("https://s3.amazonaws.com/openneuro.org/ds004100/sub-HUP126/ses-presurgery/ieeg/sub-HUP126_ses-presurgery_task-interictal_acq-ecog_run-01_channels.tsv",
     "0e8afb9388a9de1a7425cefe64d149e807e4a85fc760918f12be80760d10d073"),
]
import cmath, csv, json, math, random
from array import array
from multiprocessing import Pool
from statistics import mean, median, pvariance

def read(path):
    """Clean ECoG electrodes (good, not seizure-onset, not resected), block-averaged to ~128 Hz, common-average ref."""
    raw = open(path, "rb").read()
    hb, nrec, ns = int(raw[184:192]), int(raw[236:244]), int(raw[252:256])
    f = lambda off, w: [raw[256 + ns * off + i * w: 256 + ns * off + (i + 1) * w].decode("latin1").strip() for i in range(ns)]
    lab, spr = f(0, 16), [int(v) for v in f(216, 8)]
    pmin, pmax, dmin, dmax = ([float(v) for v in f(o, 8)] for o in (104, 112, 120, 128))
    tsv = csv.DictReader(open(path.replace("_ieeg.edf", "_channels.tsv"), encoding="utf-8"), delimiter="\t")
    ok = {r["name"].strip() for r in tsv if r["status"] == "good" and r["status_description"] == "n/a"}
    d, tot = array("h", raw[hb:hb + 2 * nrec * sum(spr)]), sum(spr)
    out = []
    for i in range(ns):
        if lab[i] not in ok or "Annot" in lab[i]:
            continue
        s, v = sum(spr[:i]), array("h")
        for r in range(nrec):
            v.extend(d[r * tot + s: r * tot + s + spr[i]])
        fs0 = spr[i] / float(raw[244:252]); q = round(fs0 / 128)
        g = (pmax[i] - pmin[i]) / (dmax[i] - dmin[i]) / q
        x = [g * a for a in map(sum, zip(*[v[k::q] for k in range(q)]))]
        m = mean(x); x = [a - m for a in x]
        if any(x):
            out.append(x)
    car = [sum(c) / len(out) for c in zip(*out)]
    return [[a - b for a, b in zip(x, car)] for x in out], fs0 / q

FILES = ["data/" + u.split("/")[-1] for u, _ in DATA if u.endswith(".edf")]

TW = {n: [cmath.exp(-2j * math.pi * k / n) for k in range(n // 2)] for n in (2 ** j for j in range(1, 15))}

def fft(x):
    n = len(x)
    if n == 1:
        return x
    a, b = fft(x[::2]), fft(x[1::2])
    t = [w * v for w, v in zip(TW[n], b)]
    return [p + q for p, q in zip(a, t)] + [p - q for p, q in zip(a, t)]

BANDS = {"theta": (4, 8), "beta": (13, 30), "low_gamma": (30, 45)}
N, M, NS = 8192, 2048, 10                               # ~64 s for g2; V uses the whole 5 min

def g2(c):
    rho = [abs(v) ** 2 for v in fft(c + [0j] * (M - len(c)))][32:-32]
    return mean(v * v for v in rho) / mean(rho) ** 2

def gap(X, k, rng):                                     # X: spectrum, k: (lo, hi) bins
    c = X[k[0]:k[1]]
    return g2(c) - mean(g2([cmath.rect(abs(v), rng.uniform(0, 2 * math.pi)) for v in c]) for _ in range(NS))

def V(p):
    return pvariance([sum(c) for c in zip(*p)]) / sum(pvariance(v) for v in p)

def person(path):
    rng = random.Random(path)
    X, fs = read(path)
    n = round(fs)
    hann = [.5 * (1 - math.cos(2 * math.pi * t / n)) for t in range(n)]
    pw = {b: [] for b in BANDS}; gp = {b: [] for b in BANDS}
    for x in X:
        S = fft([complex(v) for v in x[:N]])
        for b, (lo, hi) in BANDS.items():
            gp[b].append(gap(S, (round(lo * N / fs), round(hi * N / fs)), rng))
        rows = []
        for i in range(0, len(x) - n + 1, n):           # 1-s bins, zero-padded to 256: 0.5 Hz grid
            rows.append([abs(v) ** 2 for v in fft([complex(a * w) for a, w in zip(x[i:i + n], hann)] + [0j] * (256 - n))[:128]])
        for b, (lo, hi) in BANDS.items():
            p = [sum(r[round(lo * 256 / fs):round(hi * 256 / fs) + 1]) for r in rows]
            m = mean(p); pw[b].append([v / m for v in p])
    sh = [rng.sample(v, len(v)) for v in pw["beta"]]
    tot = [mean(c) for c in zip(*sh)]
    return {b: (V(pw[b]), median(gp[b])) for b in BANDS}, V([[v / (.5 + .5 * t) for v, t in zip(r, tot)] for r in sh])

def planted(seed):                                      # ordered rhythm at each band's centre + equal-power noise
    rng = random.Random(seed); out = []
    for lo, hi in BANDS.values():
        def run(o, sub=4, fs=128):
            z, dt, y = 1 + 0j, 1 / fs / sub, []
            rot, sd = cmath.exp(1j * math.pi * (lo + hi) * dt), math.sqrt(dt) * .7
            for i in range(sub * N):
                z = (z + (5 * (1 - abs(z) ** 2) if o else -5) * z * dt + sd * complex(rng.gauss(0, 1), rng.gauss(0, 1))) * rot
                if i % sub == 0:
                    y.append(z.real)
            return y
        o, d = run(True), run(False)
        r = math.sqrt(pvariance(o) / pvariance(d))
        out.append(gap(fft([complex(a + r * b) for a, b in zip(o, d)]), (round(lo * N / 128), round(hi * N / 128)), rng))
    return out

if __name__ == "__main__":
    with Pool() as pool:
        pl = [round(mean(v), 3) for v in zip(*pool.map(planted, range(8)))]
        R = pool.map(person, FILES, chunksize=1)
    n, rng, res, hit = len(R), random.Random(1), {}, []
    for b in BANDS:
        v, g = [r[0][b][0] for r in R], [r[0][b][1] for r in R]
        lo = sum(x < 1 for x in v)
        p = min(1.0, 2 * sum(math.comb(n, i) for i in range(max(lo, n - lo), n + 1)) / 2 ** n)
        bs = sorted(mean(rng.choices(g, k=n)) for _ in range(10000))
        res[b] = {"V_median": round(median(v), 3), "V_min": round(min(v), 3), "people_V_below_1": lo, "sign_p": round(p, 6),
                  "g2_gap": round(mean(g), 3), "gap_ci99_lo": round(bs[50], 3), "gap_ci99_hi": round(bs[9949], 3), "people_gap_negative": sum(x < 0 for x in g)}
        if (median(v) < 1 and lo > n / 2 and p < .01) or bs[9949] < 0:
            hit.append(b)
    pb = median(r[1] for r in R)
    print(json.dumps({"n_people": n, "bands": res, "planted_order_gap": dict(zip(BANDS, pl)), "planted_budget_V": round(pb, 3),
        "n_qualifying": len(hit), "verdict": "void" if max(pl) >= -.1 or pb >= .9 else "failed" if hit else "held"}))
