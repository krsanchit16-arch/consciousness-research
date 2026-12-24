"""728b6f8a: is 8-13 Hz activity in cortex (ds004100 ECoG, 20 people) out of balance?
Odd-even antisymmetric lagged covariance after removing one fitted delay per electrode.
Rule: held if >=15/20 positive, else failed; void if balanced or skewed surrogates reach 15,
or if a planted one-way ring is found in fewer than 15."""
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
import csv, json, math, random
from array import array
from multiprocessing import Pool
from statistics import mean, median

LAG = 2  # samples at ~64 Hz, 31 ms
dot = math.sumprod

def read(path):
    """Clean ECoG electrodes (good, not seizure-onset, not resected), block-averaged to ~64 Hz, reference as recorded."""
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
    return out, fs0 / q

FILES = ["data/" + u.split("/")[-1] for u, _ in DATA if u.endswith(".edf")]
def band(x, fs):
    """Symmetric FIR, 8-13 Hz, 1 s long; output scaled to unit variance."""
    h = int(fs / 2)
    k = [((math.sin(2 * math.pi * 13 * t / fs) - math.sin(2 * math.pi * 8 * t / fs)) / (math.pi * t)
          if t else 10 / fs) * (0.5 + 0.5 * math.cos(math.pi * t / (h + 1))) for t in range(-h, h + 1)]
    out = []
    for c in x:
        m = sum(c) / len(c)
        c = [q - m for q in c]
        y = [dot(k, c[i:i + len(k)]) for i in range(len(c) - len(k) + 1)]
        s = math.sqrt(dot(y, y) / len(y))
        out.append([q / s for q in y])
    return out

def stat(y, fs):
    """Cross-validated antisymmetric power ratio after removing channel delays, and before."""
    b, keep, n = int(2 * fs), int(1.5 * fs), len(y)
    A = [[0.0] * (n * n) for _ in "oe"]
    S = [[0.0] * (n * n) for _ in "oe"]
    nb = len(y[0]) // b // 2 * 2
    for q in range(nb):
        z = [c[q * b:q * b + keep] for c in y]
        e, l = [c[:-LAG] for c in z], [c[LAG:] for c in z]
        for i in range(n):
            S[q % 2][i * n + i] += dot(z[i], z[i]) / keep
            for j in range(i):
                a = (dot(e[i], l[j]) - dot(e[j], l[i])) / 2 / (keep - LAG)
                s = dot(z[i], z[j]) / keep
                A[q % 2][i * n + j] += a; A[q % 2][j * n + i] -= a
                S[q % 2][i * n + j] += s; S[q % 2][j * n + i] += s
    raw = dot(*A) / dot(*S)
    R = [undelay(a, s, n) for a, s in zip(A, S)]
    return dot(*R) / dot(*S), raw

def undelay(A, S, n):
    """Residual of A after the least-squares fit A_ij = S_ij (d_i - d_j)."""
    G = [[0.0 if i == j else S[i * n + j] ** 2 for j in range(n)] for i in range(n)]
    rhs = [dot(S[i * n:i * n + n], A[i * n:i * n + n]) for i in range(n)]
    d = [0.0] * n
    for _ in range(1000):
        for i in range(n):
            d[i] = (rhs[i] + dot(G[i], d)) / sum(G[i])
    return [A[i * n + j] - S[i * n + j] * (d[i] - d[j]) for i in range(n) for j in range(n)]

def shifted(y, rng):
    n, T = len(y), len(y[0])
    L = [[0.0] * n for _ in y]
    W = []
    for i in range(n):  # Cholesky and forward substitution together
        w = y[i]
        for j in range(i):
            L[i][j] = g = dot(y[i], W[j]) / T
            w = [p - g * q for p, q in zip(w, W[j])]
        L[i][i] = g = math.sqrt(dot(w, w) / T)
        W.append([p / g for p in w])
    for i in range(n):
        s = rng.randrange(T)
        W[i] = W[i][s:] + W[i][:s]
    cols = list(zip(*W))
    return [[dot(row, c) for c in cols] for row in L]

def person(path):
    rng = random.Random(path)
    x, fs = read(path)
    y = band(x, fs)
    z = shifted(y, rng)
    late = [rng.choice((0, 0.25)) for _ in z]  # quarter sample = 4 ms
    skew = [[(1 - f) * a + f * b for a, b in zip(c, c[1:])] for f, c in zip(late, z)]
    ring = [[a + 0.3 * b for a, b in zip(c[LAG:], z[k - 1])] for k, c in enumerate(z)]
    real, raw = stat(y, fs)
    s, sraw = stat(skew, fs)
    return dict(real=real, raw=raw, null=stat(z, fs)[0], skew=s, skew_raw=sraw, ring=stat(ring, fs)[0], electrodes=len(y))

if __name__ == "__main__":
    with Pool() as pool:
        R = pool.map(person, FILES, chunksize=1)
    pos = {k: sum(r[k] > 0 for r in R) for k in ("real", "raw", "null", "skew", "skew_raw", "ring")}
    void = pos["null"] >= 15 or pos["skew"] >= 15 or pos["ring"] < 15
    print(json.dumps({"people": len(R), "positive": pos,
                      "median": {k: round(median(r[k] for r in R), 5) for k in R[0]},
                      "verdict": "void" if void else "held" if pos["real"] >= 15 else "failed"}))
