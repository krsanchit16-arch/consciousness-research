DATA = [
    ('https://physionet.org/files/eegmmidb/1.0.0/S001/S001R02.edf', '31a95e0a880e6c3d89960d9d62c144f24cc4e9f5d7e93c7f864ef61cd49e847e'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S002/S002R02.edf', '666a9299341ece77522df050b1ddd128179a540548d82642ba975a65b4f6d84e'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S003/S003R02.edf', '41044fea497e05650c4b1f4009011b44a50a6cefd55d5afa9e1d1b7988afd6e5'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S004/S004R02.edf', '32134f3ce7056fd6487855552636b8f93ea2d67631ef1da6f6474eda6040162f'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S005/S005R02.edf', 'bdb498c613cd048a889899282e8f5491c23a76731f3c2be11800362b7bbcb836'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S006/S006R02.edf', 'f114ee8be3445ff48c78422d4cc7b6b68ab83d79f06cb47634b1710796aeda4f'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S007/S007R02.edf', '9afdeee151fbbcf9ab5ab3537f8f647f0303d97f506048cfdcc6a99d8da809a7'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S008/S008R02.edf', 'dcd82e2a2477c52ca4a3dc784d9c04a55f935f2ed9ff10cfe0ec880d56c60edc'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S009/S009R02.edf', 'ca5a6f0a0fc6fe11696d5505c3db2b965136d85c4c0590f7c03af1b527b97242'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S010/S010R02.edf', 'd44f5f6c774771bc2b6cdd6d29c7f558e11ad11e6198cf4603f473edd4b2074a'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S011/S011R02.edf', '3d64573c6da6183ec5b8d230e38609d4d7f365a2aecbcc8a310c94d13c986f7e'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S012/S012R02.edf', 'b4f7e8b1b083835899b7b6cbb58c582fd8290311135b3e0148c5b6ffee4f6b1a'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S013/S013R02.edf', 'f60098973655243b1ce53e1e1bfda84cabb9862849461aef58d170369f2700f0'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S014/S014R02.edf', '6294928380c0ad63219a2713b9f5488d570be1c0f1da72662668c1b4f5bc906d'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S015/S015R02.edf', 'a4aae371744dcfe5febf36d2605ede4d704524f9971f5501c4316a077d91562a'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S016/S016R02.edf', '129dccd14aab4f3c5761f1e301a9f75c9c0e408333fa4736771834dd0eab5d4a'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S017/S017R02.edf', 'b0a760d49747671b62f7ec39cc147cdf4a3f1a6a7e2f898cddc4f5a0c8b73c5b'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S018/S018R02.edf', '61c88fcc56859ba2299afb7b1f72a288062826ca7ececf6898224dc9b52c7a70'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S019/S019R02.edf', '0e82a0cc44fd65c15b9cfaac7143a9915c1712d6286feb81396911e7d4c06925'),
    ('https://physionet.org/files/eegmmidb/1.0.0/S020/S020R02.edf', '0fce787b1715bb3799b110bbdf72198fbb5d46af9b25d1c0f55014f245afdfb7'),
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


def cohmat(Z):
    return [[sum(a * b.conjugate() for a, b in zip(x, y)) for y in Z] for x in Z]


def top_share(M):                                               # largest eigenvalue / n, power iteration
    n = len(M)
    v = [complex(1 + .01 * i, .02 * i) for i in range(n)]
    for _ in range(2000):
        w = [sum(a * b for a, b in zip(r, v)) for r in M]
        s = math.sqrt(sum(abs(a) ** 2 for a in w))
        v = [a / s for a in w]
    return s / n


def cross(M, f):                                                # mean over the 64 left-right pairs
    return fmean(abs(f(M[i][j])) for i in range(8) for j in range(8, 16))


NWIN = 29


def main():
    P = [load(p) for p in (f"data/{Path(u).name}" for u, _ in DATA)]
    n = len(P)
    one = [cohmat(p) for p in P]
    two = [cohmat(P[i][:8] + P[(i + 1) % n][8:]) for i in range(n)]
    half = [fmean((top_share([r[:8] for r in M[:8]]), top_share([r[8:] for r in M[8:]]))) for M in one]
    U1, U2 = [top_share(M) for M in one], [top_share(M) for M in two]
    C1, C2 = [cross(M, lambda z: z) for M in one], [cross(M, lambda z: z) for M in two]
    I1, I2 = [cross(M, lambda z: z.imag) for M in one], [cross(M, lambda z: z.imag) for M in two]
    d = [a - b for a, b in zip(U1, U2)]
    di = [a - b for a, b in zip(I1, I2)]
    R = lambda v: round(v, 4)
    print(json.dumps(dict(
        n_subjects=n, U_one_brain_median=R(median(U1)), U_one_brain_min=R(min(U1)), U_one_brain_max=R(max(U1)),
        U_one_brain_subjects_over_half=sum(u > .5 for u in U1),
        U_spliced_median=R(median(U2)), U_diff_median=R(median(d)), U_diff_positive=sum(v > 0 for v in d),
        U_diff_p=round(wilcoxon(d), 6), U_single_hemisphere_median=R(median(half)),
        cross_coh_one_median=R(median(C1)), cross_coh_spliced_median=R(median(C2)),
        cross_imag_one_median=R(median(I1)), cross_imag_spliced_median=R(median(I2)),
        cross_imag_diff_positive=sum(v > 0 for v in di), cross_imag_p=round(wilcoxon(di), 6))))


if __name__ == "__main__":
    main()
