"""Is cortical alpha ordered? Envelope g2 minus phase-random surrogates, ds004100 ECoG."""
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
    """Clean ECoG electrodes (good, not seizure-onset, not resected), block-averaged to ~64 Hz, common-average ref."""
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
        fs0 = spr[i] / float(raw[244:252]); q = round(fs0 / 64)
        g = (pmax[i] - pmin[i]) / (dmax[i] - dmin[i]) / q
        x = [g * a for a in map(sum, zip(*[v[k::q] for k in range(q)]))]
        m = mean(x); x = [a - m for a in x]
        if any(x):
            out.append(x)
    car = [sum(c) / len(out) for c in zip(*out)]
    return [[a - b for a, b in zip(x, car)] for x in out], fs0 / q

FILES = ["data/" + u.split("/")[-1] for u, _ in DATA if u.endswith(".edf")]
N, M, NS = 16384, 1024, 40                              # ~256 s of signal; envelope at ~4 Hz (its band is 4 Hz wide)
TW = {n: [cmath.exp(-2j * math.pi * k / n) for k in range(n // 2)] for n in (2 ** j for j in range(1, 15))}

def fft(x):
    n = len(x)
    if n == 1:
        return x
    a, b = fft(x[::2]), fft(x[1::2])
    t = [w * v for w, v in zip(TW[n], b)]
    return [p + q for p, q in zip(a, t)] + [p - q for p, q in zip(a, t)]

def g2(c, w):
    """c: complex band spectrum -> global g2, and median g2 within 5-s windows of w points"""
    rho = [abs(v) ** 2 for v in fft(c + [0j] * (M - len(c)))][5:-5]
    f = lambda r: mean(v * v for v in r) / mean(r) ** 2
    return f(rho), median(f(rho[i:i + w]) for i in range(0, len(rho) - w + 1, w))

def gaps(x, fs, rng):
    df = fs / N
    P0 = fft([complex(v) for v in x[:N]])
    P = [abs(c) ** 2 * k * df for k, c in enumerate(P0[:N // 2])]      # x f flattens the 1/f background
    w = round(0.25 / df)
    k0 = max(range(round(7.5 / df), round(12.5 / df) + 1), key=lambda k: sum(P[k - w:k + w + 1]))
    fl = mean(P[round(5 / df):round(6 / df)] + P[round(14 / df):round(16 / df)])
    h = min(round(2 / df), M // 2 - 1)
    c, w5 = P0[k0 - h:k0 + h + 1], round(5 * M * df)
    a = g2(c, w5)
    s = [g2([cmath.rect(abs(v), rng.uniform(0, 2 * math.pi)) for v in c], w5) for _ in range(NS)]
    return dict(ratio=mean(P[k0 - w:k0 + w + 1]) / fl, g2=a[0], gap=a[0] - mean(v[0] for v in s),
                gap5=a[1] - mean(v[1] for v in s), below=all(a[0] < v[0] for v in s))

def synth(ordered, rng, fs=64, sub=4):                  # Stuart-Landau (ordered) or damped noise
    z, dt, out = 1 + 0j, 1 / fs / sub, []
    rot, sd = cmath.exp(2j * math.pi * 10 * dt), math.sqrt(dt) * .7
    for i in range(sub * N):
        z = (z + (5 * (1 - abs(z) ** 2) if ordered else -5) * z * dt + sd * complex(rng.gauss(0, 1), rng.gauss(0, 1))) * rot
        if i % sub == 0:
            out.append(z.real)
    return out

def control(seed):
    rng = random.Random(seed)
    o, d = synth(True, rng), synth(False, rng)
    r = math.sqrt(pvariance(o) / pvariance(d))
    return [gaps(v, 64, rng)["gap"] for v in (o, d, [a + r * b for a, b in zip(o, d)])]

def person(p):
    rng = random.Random(p)
    X, fs = read(p)
    return [gaps(x, fs, rng) for x in X]

def ci(v):
    rng = random.Random(1)
    b = sorted(mean(rng.choices(v, k=len(v))) for _ in range(10000))
    return [round(q, 3) for q in (mean(v), b[250], b[9749])]

if __name__ == "__main__":
    with Pool() as pool:
        ctl = [round(mean(v), 3) for v in zip(*pool.map(control, range(12)))]
        ALL = pool.map(person, FILES, chunksize=1)
    PK = [r for r in ([e for e in R if e["ratio"] >= 2] for R in ALL) if r]
    G = [median(e["gap"] for e in R) for R in PK]
    c, nel = ci(G), sum(map(len, PK))
    print(json.dumps({"control_gap_ordered": ctl[0], "control_gap_damped": ctl[1], "control_gap_ordered_plus_equal_noise": ctl[2],
        "n_people": len(FILES), "n_people_with_peak": len(PK), "n_electrodes": sum(map(len, ALL)), "n_electrodes_with_peak": nel,
        "mean_g2": round(mean(median(e["g2"] for e in R) for R in PK), 3), "gap_ci": c,
        "gap_5s_ci": ci([median(e["gap5"] for e in R) for R in PK]),
        "gap_all_electrodes_ci": ci([median(e["gap"] for e in R) for R in ALL]),
        "people_gap_negative": sum(v < 0 for v in G),
        "share_electrodes_below_all_surrogates": round(sum(e["below"] for R in PK for e in R) / nel, 3),
        "chance_share": round(1 / (NS + 1), 3),
        "verdict": "void" if len(PK) < 8 else "held" if c[2] < 0 else "failed"}))
