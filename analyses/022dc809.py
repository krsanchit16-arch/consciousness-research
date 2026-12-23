"""022dc809: noise ceiling and noise-corrected unity number U."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S001/S001R02.edf", "31a95e0a880e6c3d89960d9d62c144f24cc4e9f5d7e93c7f864ef61cd49e847e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S002/S002R02.edf", "666a9299341ece77522df050b1ddd128179a540548d82642ba975a65b4f6d84e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S003/S003R02.edf", "41044fea497e05650c4b1f4009011b44a50a6cefd55d5afa9e1d1b7988afd6e5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S004/S004R02.edf", "32134f3ce7056fd6487855552636b8f93ea2d67631ef1da6f6474eda6040162f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S005/S005R02.edf", "bdb498c613cd048a889899282e8f5491c23a76731f3c2be11800362b7bbcb836"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S006/S006R02.edf", "f114ee8be3445ff48c78422d4cc7b6b68ab83d79f06cb47634b1710796aeda4f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S007/S007R02.edf", "9afdeee151fbbcf9ab5ab3537f8f647f0303d97f506048cfdcc6a99d8da809a7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S008/S008R02.edf", "dcd82e2a2477c52ca4a3dc784d9c04a55f935f2ed9ff10cfe0ec880d56c60edc"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S009/S009R02.edf", "ca5a6f0a0fc6fe11696d5505c3db2b965136d85c4c0590f7c03af1b527b97242"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S010/S010R02.edf", "d44f5f6c774771bc2b6cdd6d29c7f558e11ad11e6198cf4603f473edd4b2074a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S011/S011R02.edf", "3d64573c6da6183ec5b8d230e38609d4d7f365a2aecbcc8a310c94d13c986f7e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S012/S012R02.edf", "b4f7e8b1b083835899b7b6cbb58c582fd8290311135b3e0148c5b6ffee4f6b1a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S013/S013R02.edf", "f60098973655243b1ce53e1e1bfda84cabb9862849461aef58d170369f2700f0"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S014/S014R02.edf", "6294928380c0ad63219a2713b9f5488d570be1c0f1da72662668c1b4f5bc906d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S015/S015R02.edf", "a4aae371744dcfe5febf36d2605ede4d704524f9971f5501c4316a077d91562a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S016/S016R02.edf", "129dccd14aab4f3c5761f1e301a9f75c9c0e408333fa4736771834dd0eab5d4a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S017/S017R02.edf", "b0a760d49747671b62f7ec39cc147cdf4a3f1a6a7e2f898cddc4f5a0c8b73c5b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S018/S018R02.edf", "61c88fcc56859ba2299afb7b1f72a288062826ca7ececf6898224dc9b52c7a70"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S019/S019R02.edf", "0e82a0cc44fd65c15b9cfaac7143a9915c1712d6286feb81396911e7d4c06925"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S020/S020R02.edf", "0fce787b1715bb3799b110bbdf72198fbb5d46af9b25d1c0f55014f245afdfb7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S021/S021R02.edf", "cbb27fbbb61a98a9e7edd1f0aefdc5a94d964eea0ca16fe3b752aba6b38ec399"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S022/S022R02.edf", "1e302df13c28a0cf311c54b205a42155198f2c580e2d3d4e00f6ac66dd5436e1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S023/S023R02.edf", "e75a898d302ec8aae307d84835922dae6c298607e9a09a95fbaa9d90452831ec"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S024/S024R02.edf", "23634177bf16de6e243a1c7f0902043ccef5befca66b0504950cd45e08cc6e6f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S025/S025R02.edf", "a7a4ad734563e92b931f990bcfad62a6d03daaa273c7a4b9f039c3030c1536d7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S026/S026R02.edf", "462ce4f1335dcfc319fa4d706b6a23467512366055f0e3283a836a0232891cbb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S027/S027R02.edf", "c0ef16b97e2fff2692e400825728ca3c102b359634ac34a08fd2307f14b05d96"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S028/S028R02.edf", "3663ccafe904bbf31e929a7999a03e8c387aa645b5a90c8d11b0a8bf751f3d7d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S029/S029R02.edf", "7eff9783f20f4d3521ae877f26d7b2c87c609a920e16d12e5479072c2cb65671"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S030/S030R02.edf", "0527816f344412f459589c2e29a24f87f956c5ed63328755ef06151c96d1ea0e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S031/S031R02.edf", "e1f18d1810f486b34075e9b2ba9f028e303b5f548c2477d1340ed4ce0f578bf6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S032/S032R02.edf", "2cf498af92415c18090d52e96ca5977a63ba2041368dd87df761f037f41ce526"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S033/S033R02.edf", "9a4872573c4ba67267f49d8c2d286776792fdbfe76dbd10c696950cdb34f6e90"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S034/S034R02.edf", "5a59bca545dfc4fcafeb49a9c11bace3a0c91029c941c9f2a46fef9904681514"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S035/S035R02.edf", "877f3cbaee32e10af7a724be0d709a3a9dc4121a4068b7e4ae418300830990c9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S036/S036R02.edf", "0dcc07f8b1362772a26db20e0e8ce9426c463973741bf6ef0079f897771ded0c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S037/S037R02.edf", "9d4da39ddfef739b7a2b0b4fc6e9a748cce3c227c665f6a05fcc8a7da91feb9f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S038/S038R02.edf", "7af50c7caa2b873015cabd726bc47ac5dc57de2ae61d151e278dd2613aca3681"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S039/S039R02.edf", "e54936d509c572066383ae4250e28f41e9990bad464c26eaa10e248667464483"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S040/S040R02.edf", "3f9cb083e7c2677528a1f4d23243a062c3ea3498fde899803ae752fd29f9c2db"),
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


FL = {}


def flank_basis(m, fs):
    if (m, fs) not in FL:
        w = [.5 - .5 * math.cos(2 * math.pi * i / (m - 1)) for i in range(m)]
        ks = [k for k in range(m // 2) if 4.5 <= k * fs / m <= 6.5 or 15 <= k * fs / m <= 20]
        FL[m, fs] = [(k * fs / m, [[w[i] * fn(2 * math.pi * k * i / m) for i in range(m)]
                                   for fn in (math.cos, math.sin)]) for k in ks]
    return FL[m, fs]


def shares(path):
    """Per site: share of 8-13 Hz power above a 1/f line fitted (log-log) to 4.5-6.5 and 15-20 Hz."""
    X, _, fs = read_edf(path)
    m = int(2 * fs)
    fb, ab = flank_basis(m, fs), basis(m, fs)
    fa = [k * fs / m for k in range(m // 2) if 8 <= k * fs / m <= 13]
    out = []
    for side in (LEFT, RIGHT):
        for c, nb in side.items():
            lap = [a - (p + q + r + s) / 4 for a, p, q, r, s in zip(X[c], *(X[n] for n in nb))]
            seg = [lap[i * m:(i + 1) * m] for i in range(NWIN)]
            pf = [fmean(abs(z) ** 2 for z in col) for col in zip(*(coefs(s, [b for _, b in fb]) for s in seg))]
            pa = [fmean(abs(z) ** 2 for z in col) for col in zip(*(coefs(s, ab) for s in seg))]
            x, y = [math.log(f) for f, _ in fb], [math.log(p) for p in pf]
            mx, my = fmean(x), fmean(y)
            b = sum((u - mx) * (v - my) for u, v in zip(x, y)) / sum((u - mx) ** 2 for u in x)
            bg = sum(math.exp(my + b * (math.log(f) - mx)) for f in fa)
            out.append(min(1.0, max(0.1, 1 - bg / sum(pa))))
    return out


def corrected(M, r):
    n = len(M)
    C = [[1 + 0j if i == j else M[i][j] / math.sqrt(r[i] * r[j]) for j in range(n)] for i in range(n)]
    return [[z / max(1.0, abs(z)) for z in row] for row in C]


paths = ["data/" + u.split("/")[-1] for u, _ in DATA]
rows, keep = [], []
for p in paths:
    r, M = shares(p), cohmat(load(p))
    n = len(r)
    ceil = [[1 + 0j if i == j else complex(math.sqrt(r[i] * r[j])) for j in range(n)] for i in range(n)]
    rows.append((median(r), top_share(M), top_share(ceil), top_share(corrected(M, r))))
    keep.append((r, p))
# Added after seeing the first results: chance level of corrected U. Shifting each site by a
# different number of windows destroys coherence between sites; splicing joins two people's halves.
nulls = []
for (r, p), x in zip(keep, rows):
    Z = load(p)
    b = len(Z[0]) // NWIN
    M = cohmat([z[b * i:] + z[:b * i] for i, z in enumerate(Z)])
    nulls.append((x[0], x[3], top_share(corrected(M, r))))
cl = [(r, load(p)) for (r, p), x in zip(keep, rows) if x[0] >= .5]
spl = []
for i, (r, Z) in enumerate(cl):
    r2, Z2 = cl[(i + 1) % len(cl)]
    spl.append(top_share(corrected(cohmat(Z[:8] + Z2[8:]), r[:8] + r2[8:])))
R = lambda v: round(v, 3)
q = lambda j, S: [R(median(x[j] for x in S)), R(min(x[j] for x in S)), R(max(x[j] for x in S))]
clean = [x for x in rows if x[0] >= .5]
print(json.dumps({"n": len(rows), "null_shifted_all": R(median(v[2] for v in nulls)),
    "clean_real": [R(v[1]) for v in nulls if v[0] >= .5],
    "clean_shifted": [R(v[2]) for v in nulls if v[0] >= .5], "clean_spliced": [R(v) for v in spl], "signal_share_med_min_max": q(0, rows), "U_raw": q(1, rows),
    "U_noise_ceiling": q(2, rows), "U_corrected": q(3, rows),
    "corrected_over_half": sum(x[3] > .5 for x in rows), "ceiling_over_half": sum(x[2] > .5 for x in rows),
    "n_signal_share_over_half": len(clean), "U_corrected_in_those": q(3, clean),
    "corrected_over_half_in_those": sum(x[3] > .5 for x in clean),
    "U_corrected_new_people_S021_S040": q(3, rows[20:])}))
