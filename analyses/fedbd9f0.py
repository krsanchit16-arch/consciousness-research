"""fedbd9f0: cross_imag of one brain against a null that randomises only left-right phase."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S001/S001R01.edf", "4743b736131a7e147c150e8b37711029b6cda5e356c4b3e8261a03cdcaaf8b0c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S002/S002R01.edf", "d542689b31c977838f20b1a2062865b98ecf10a7e9702f56f101000d47f2ec68"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S003/S003R01.edf", "2af68afa8d4f158a7ae7f3903b66f0947925880639b7a8b5b6bb13b0c6c50f96"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S004/S004R01.edf", "23e9645f492488d2376ac3a606d177043efc6e5fb00281c2d6648e4b06a6ce62"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S005/S005R01.edf", "f84f58d7d96bce1700af8b2c9e333d66e4b2183e34b3ed5634840fff37845af0"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S006/S006R01.edf", "bfe32b925fdd469c90ce6913f7409cf85e4492b40d36c77b83511592d6e4c647"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S007/S007R01.edf", "2ca422c6076860f12bce174799c5d7e85cae46b7b09a8e8519681d0f82168b22"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S008/S008R01.edf", "678e47541d9903c300ba7811554ad1f8bfbe2bff086407cb4ff489d2d0e507bc"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S009/S009R01.edf", "37f117b69060f2c784d74fe973d6af30b3b978f9c7c127324273f5741749bb2e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S010/S010R01.edf", "0d694b503e5ea0f6088a790f09390efb1be2688ad92213f5e82fa2f343cd18c4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S011/S011R01.edf", "374dfa06c6df18e3bd324f4c8aefa462bacb6bf9dcbfe8d58ae6e84ed2bbc443"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S012/S012R01.edf", "ad02ce8943d45f07bcf6f69714a61005e570f3fd26f0e8e1bac38c7ad80fcc73"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S013/S013R01.edf", "6f41486d61f25ea3c38608b650f4e9a19d5e6782113fa184408049267fd75310"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S014/S014R01.edf", "9ff971d9225e764428182bf4833ce5a60e620b7b157df9798ea6266070442433"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S015/S015R01.edf", "79564c46036cd6c3d1371811f2cc426c9ac14d09d7da3dcf935a65d1a633c9c6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S016/S016R01.edf", "a0396eaa7765e822a9520e78321044f7296888442e6258f3e33c550228d84576"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S017/S017R01.edf", "051e38a4601ef46f4e5be488f06e3a6c0cf53263d6166075dd94cbddec38624c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S018/S018R01.edf", "664012489cbc59928d2bbd665e4f3d557421e9ecec7a8ff6f46faa64ea9e7028"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S019/S019R01.edf", "2c542b11398dfe863ffdfa3e94aa8ee3fe6414b5ca384c7a242b018dd9e9df12"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S020/S020R01.edf", "da48b7d4ed805218e12c70c775b47a3a111670901e06e7de843916c579278693"),
]
import json, math, random
from array import array
from pathlib import Path
from statistics import fmean, median, quantiles, variance


def read_edf(path):
    b = Path(path).read_bytes()
    ns, nrec = int(b[252:256]), int(b[236:244])
    pos, f = 256, {}
    for name, w in [("label", 16), ("trans", 80), ("dim", 8), ("pmin", 8), ("pmax", 8),
                    ("dmin", 8), ("dmax", 8), ("filt", 80), ("n", 8)]:
        f[name] = [b[pos + i * w:pos + (i + 1) * w].decode("latin1").strip() for i in range(ns)]
        pos += w * ns
    n = [int(x) for x in f["n"]]
    raw = array("h", b[int(b[184:192]):][:2 * nrec * sum(n)])      # little-endian host
    fs, X, ann, off = n[0] / float(b[244:252]), {}, [], 0
    for i, lab in enumerate(f["label"]):
        seg = [raw[r * sum(n) + off:r * sum(n) + off + n[i]] for r in range(nrec)]
        off += n[i]
        if "Annotation" in lab:
            for rec in seg:
                for tal in rec.tobytes().split(b"\x00"):
                    p = tal.split(b"\x14")
                    if len(p) > 1 and p[1] in (b"T0", b"T1", b"T2"):
                        ann.append((float(p[0].split(b"\x15")[0]), p[1].decode()))
        else:
            g = (float(f["pmax"][i]) - float(f["pmin"][i])) / (float(f["dmax"][i]) - float(f["dmin"][i]))
            X[lab.strip(".").upper()] = [g * v for s in seg for v in s]
    return X, ann, fs


NB = {"C3": ["FC3", "CP3", "C1", "C5"], "C4": ["FC4", "CP4", "C2", "C6"],
      "P3": ["CP3", "PO3", "P1", "P5"], "P4": ["CP4", "PO4", "P2", "P6"]}
BASIS = {}


def basis(m, fs):
    if (m, fs) not in BASIS:
        w = [.5 - .5 * math.cos(2 * math.pi * i / (m - 1)) for i in range(m)]
        ks = [k for k in range(m // 2) if 8 <= k * fs / m <= 13]
        BASIS[m, fs] = [[[w[i] * fn(2 * math.pi * k * i / m) for i in range(m)]
                         for fn in (math.cos, math.sin)] for k in ks]
    return BASIS[m, fs]


def coefs(x, B):
    mu = fmean(x)
    x = [v - mu for v in x]
    return [complex(math.sumprod(x, c), -math.sumprod(x, s)) for c, s in B]


def wilcoxon(d):                                                # exact two-sided signed rank, no ties
    o = sorted(d, key=abs)
    n = len(o)
    W = sum(i + 1 for i, v in enumerate(o) if v > 0)
    c = [1] + [0] * (n * (n + 1) // 2)
    for r in range(1, n + 1):
        for s in range(len(c) - 1, r - 1, -1):
            c[s] += c[s - r]
    W = min(W, n * (n + 1) // 2 - W)
    return min(1.0, 2 * sum(c[:W + 1]) / 2 ** n)

# --- unity: is one awake brain one coherent region, compared with two half-brains spliced together? ---
LEFT = {"FC3": ["F3", "C3", "FC1", "FC5"], "FC5": ["F5", "C5", "FC3", "FT7"],
        "C3": ["FC3", "CP3", "C1", "C5"], "C5": ["FC5", "CP5", "C3", "T7"],
        "CP3": ["C3", "P3", "CP1", "CP5"], "CP5": ["C5", "P5", "CP3", "TP7"],
        "P3": ["CP3", "PO3", "P1", "P5"], "P5": ["CP5", "PO7", "P3", "P7"]}
MIRROR = str.maketrans("1357", "2468")
RIGHT = {k.translate(MIRROR): [c.translate(MIRROR) for c in v] for k, v in LEFT.items()}   # no shared neighbours


NWIN = 29


def load(path):
    """8 left + 8 right Laplacian sites -> unit-power alpha coefficients over (2 s window, bin)."""
    X, _, fs = read_edf(path)
    m = int(2 * fs)
    B = basis(m, fs)
    out = []
    for side in (LEFT, RIGHT):
        for c, nb in side.items():
            lap = [a - (p + q + r + s) / 4 for a, p, q, r, s in zip(X[c], *(X[n] for n in nb))]
            z = [v for i in range(NWIN) for v in coefs(lap[i * m:(i + 1) * m], B)]
            s = math.sqrt(sum(abs(v) ** 2 for v in z))
            out.append([v / s for v in z])
    return out


KEY = "cross_imag"
NROT = 199
rng = random.Random(1)


def top(A):
    """largest |eigenvalue| / n of a real antisymmetric A, from trace((A A^T)^4096) by repeated squaring."""
    n, lg = len(A), 0.0
    B = [[math.sumprod(r, q) for q in A] for r in A]
    for k in range(13):
        t = sum(B[i][i] for i in range(n))
        lg += math.log(t) / 2 ** k
        B = [[v / t for v in r] for r in B]
        if k < 12:
            B = [[math.sumprod(r, q) for q in B] for r in B]
    return math.exp((lg - math.log(2) / 4096) / 2) / n             # eigenvalues come in +- pairs


def test(L, R):
    """observed, null median, share of null draws beaten; only the left-right phase is randomised."""
    nb = len(L[0]) // NWIN
    dot = lambda x, y: sum(a * b.conjugate() for a, b in zip(x, y))
    ll, rr = [[[dot(x, y).imag for y in H] for x in H] for H in (L, R)]
    W = [[[dot(x[w * nb:(w + 1) * nb], y[w * nb:(w + 1) * nb]) for w in range(NWIN)] for y in R] for x in L]
    W = [[([c.imag for c in e], [c.real for c in e]) for e in row] for row in W]
    out = []
    for d in range(NROT + 1):
        ph = [2 * math.pi * rng.random() if d else 0.0 for _ in range(NWIN)]
        c, s = [math.cos(v) for v in ph], [math.sin(v) for v in ph]
        X = [[math.sumprod(im, c) + math.sumprod(re, s) for im, re in row] for row in W]
        M = [ll[i] + X[i] for i in range(8)] + [[-X[i][j] for i in range(8)] + rr[j] for j in range(8)]
        out.append((top(M), fmean(abs(v) for r in X for v in r)))
    o, nul = out[0], out[1:]
    return [(o[k], median(v[k] for v in nul), fmean(v[k] < o[k] for v in nul)) for k in (0, 1)]


P = [load("data/" + u.split("/")[-1]) for u, _ in DATA]
n = len(P)
own = [test(p[:8], p[8:]) for p in P]
spl = [test(P[i][:8], P[(i + 1) % n][8:]) for i in range(n)]
sd = (((NROT + 1) ** 2 - 1) / 12) ** .5 / NROT / n ** .5         # share beaten is uniform under the null
res = {"n": n}
for k, name in enumerate(("lagged_U", "cross_imag")):
    z = [(fmean(t[k][2] for t in T) - .5) / sd for T in (own, spl)]
    res[name] = {"observed": round(median(t[k][0] for t in own), 4),
                 "phase_null": round(median(t[k][1] for t in own), 4),
                 "share_beaten": round(fmean(t[k][2] for t in own), 3),
                 "z": round(z[0], 2), "spliced_z": round(z[1], 2)}
r = res[KEY]
res["verdict"] = "void" if abs(r["spliced_z"]) > 2.58 else "held" if r["z"] > 2.58 else "failed"
print(json.dumps(res))
