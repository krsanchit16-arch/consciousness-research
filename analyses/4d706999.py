"""4d706999: is the lagged covariance of 8-13 Hz resting EEG symmetric (balanced flows)?
Rule: balance fails if >=28/40 people have a positive odd-block . even-block antisymmetric part;
such a failure is void if the implied lag (median over people) is under one sample.
Chosen before any result: 19 standard 10-20 channels (no numpy here); the last 0.5 s of each 2 s
block is dropped so filter memory barely links odd and even blocks.
Null: whitened components shifted in time independently (reversible on average, same zero-lag covariance)."""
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
import array, json, math, os, random
from statistics import median

LAG = 4  # samples = 25 ms
CH = "fp1 fp2 f7 f3 fz f4 f8 t7 c3 cz c4 t8 p7 p3 pz p4 p8 o1 o2".split()
dot = math.sumprod

def load(path):
    raw = open(path, "rb").read()
    ns, hb, nr, dur = int(raw[252:256]), int(raw[184:192]), int(raw[236:244]), float(raw[244:252])
    lab = [raw[256 + 16 * i:272 + 16 * i].decode().strip(" .").lower() for i in range(ns)]
    n = [int(raw[256 + ns * 216 + 8 * i:264 + ns * 216 + 8 * i]) for i in range(ns)]
    v = array.array("h", raw[hb:hb + nr * sum(n) * 2])
    tot, out = sum(n), []
    for c in CH:
        i = lab.index(c)
        o = sum(n[:i])
        out.append([float(q) for r in range(nr) for q in v[r * tot + o:r * tot + o + n[i]]])
    return out, n[0] / dur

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
    """Cross-validated antisymmetric power ratio, and the rms lag in ms it implies at 10.5 Hz."""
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
    r, w = dot(*A) / dot(*S), 2 * math.pi * 10.5
    return r, 1000 * math.asin(min(1, math.sqrt(max(r, 0)) / math.sin(w * LAG / fs))) / w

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

rng = random.Random(0)
real, null, lags, rates = [], [], [], set()
for u, _ in DATA:
    x, fs = load("data/" + os.path.basename(u))
    rates.add(fs)
    y = band(x, fs)
    a, lag = stat(y, fs)
    real.append(a); lags.append(lag)
    null.append(stat(shifted(y, rng), fs)[0])
pos, lag = sum(a > 0 for a in real), median(lags)
verdict = "held" if pos < 28 else ("void" if lag < 1000 / min(rates) else "failed")
print(json.dumps({"people": len(real), "fs": sorted(rates), "positive": pos,
                  "null_positive": sum(a > 0 for a in null),
                  "median_ratio": round(median(real), 5), "null_median_ratio": round(median(null), 5),
                  "median_lag_ms": round(lag, 2), "people_lag_over_1_sample": sum(v > 6.25 for v in lags),
                  "verdict": verdict}))
