"""e8f3e372: g2 of the Oz alpha envelope vs phase-random surrogates, eegmmidb eyes closed."""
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
import cmath, json, math, random
from array import array
from statistics import mean, median, stdev

N, FS, M = 8192, 160, 512          # 51.2 s of EEG; envelope resampled at 10 Hz
DF = FS / N
HALF = round(2 / DF)               # band = peak +- 2 Hz
NSURR = 200

def fft(x, sign=-1):
    n = len(x)
    if n == 1:
        return x
    a, b = fft(x[::2], sign), fft(x[1::2], sign)
    t = [cmath.exp(sign * 2j * math.pi * k / n) * b[k] for k in range(n // 2)]
    return [p + q for p, q in zip(a, t)] + [p - q for p, q in zip(a, t)]

def read_oz(path):
    raw = open(path, "rb").read()
    ns, nrec = int(raw[252:256]), int(raw[236:244])
    f = lambda off, w: [raw[256 + ns * off + i * w: 256 + ns * off + (i + 1) * w].decode("latin1").strip()
                        for i in range(ns)]
    labels, spr = f(0, 16), [int(v) for v in f(216, 8)]
    eeg = [i for i in range(ns) if "Annot" not in labels[i]]
    assert len(eeg) == 64 and {spr[i] for i in eeg} == {FS}
    oz = next(i for i in eeg if labels[i].strip(".").lower() == "oz")
    d = array("h", raw[256 * (ns + 1): 256 * (ns + 1) + 2 * sum(spr) * nrec])
    start = [sum(spr[:i]) for i in range(ns)]
    out = []
    for r in range(nrec):
        b = r * sum(spr)
        ch = {i: d[b + start[i]: b + start[i] + FS] for i in eeg}
        car = [sum(c) / 64 for c in zip(*ch.values())]
        out += [p - q for p, q in zip(ch[oz], car)]
    return out[FS: FS + N]

def g2(coef):
    """coef: complex spectrum on 2*HALF+1 bins -> global g2 and mean g2 within 5-s windows."""
    z = [0j] * M
    for j, c in enumerate(coef):
        z[(j - HALF) % M] = c
    rho = [abs(v) ** 2 for v in fft(z, 1)][10:-10]      # drop 1 s at each edge
    f = lambda r: mean(v * v for v in r) / mean(r) ** 2
    return f(rho), mean(f(rho[i:i + 50]) for i in range(0, len(rho) - 49, 50))

def analyse(x, rng):
    m = mean(x)
    X = fft([complex(v - m) for v in x])
    P = [abs(c) ** 2 for c in X[:N // 2]]
    w = round(0.25 / DF)
    sm = lambda k: mean(P[k - w:k + w + 1]) * k         # x f flattens the 1/f background
    k0 = max(range(round(7.5 / DF), round(12.5 / DF) + 1), key=sm)
    flank = mean(P[k] * k for lo, hi in ((5, 6), (14, 16)) for k in range(round(lo / DF), round(hi / DF)))
    amp = [abs(c) for c in X[k0 - HALF:k0 + HALF + 1]]
    real = g2(X[k0 - HALF:k0 + HALF + 1])
    s = [g2([cmath.rect(a, rng.uniform(0, 2 * math.pi)) for a in amp]) for _ in range(NSURR)]
    return {"f0": k0 * DF, "ratio": sm(k0) / flank, "g2": real[0], "g2s": mean(v[0] for v in s),
            "gap": real[0] - mean(v[0] for v in s), "gap5s": real[1] - mean(v[1] for v in s),
            "above": sum(v[0] >= real[0] for v in s) / NSURR}

def synth(rng, ordered):                               # Stuart-Landau (ordered) or damped noise
    z, dt, out = 1 + 0j, 1 / FS / 4, []
    rot, sd = cmath.exp(2j * math.pi * 10 * dt), math.sqrt(dt)
    for i in range(4 * (N + 800)):
        g = 5 * (1 - abs(z) ** 2) if ordered else -5
        z = (z + g * z * dt + sd * complex(rng.gauss(0, 0.7), rng.gauss(0, 0.7))) * rot
        if i % 4 == 0:
            out.append(z.real)
    return out[-N:]

def ci(d):
    m, e = mean(d), stdev(d) / math.sqrt(len(d)) * 2.05  # t(.975), df about 25-39
    return [round(v, 3) for v in (m, m - e, m + e)]

rng = random.Random(1)
ctl = {o: [analyse(synth(rng, o), rng)["gap"] for _ in range(12)] for o in (True, False)}
R = [analyse(read_oz("data/" + u.split("/")[-1]), rng) for u, _ in DATA]
A = [r for r in R if r["ratio"] >= 2]                  # alpha peak present
print(json.dumps({
    "control_gap_ordered": round(mean(ctl[True]), 3), "control_gap_damped": round(mean(ctl[False]), 3),
    "n_all": len(R), "n_alpha": len(A), "median_peak_hz": round(median(r["f0"] for r in A), 2),
    "mean_g2": round(mean(r["g2"] for r in A), 3), "mean_g2_surrogate": round(mean(r["g2s"] for r in A), 3),
    "gap_ci": ci([r["gap"] for r in A]), "gap_5s_ci": ci([r["gap5s"] for r in A]),
    "gap_all_ci": ci([r["gap"] for r in R]),
    "n_gap_negative": sum(r["gap"] < 0 for r in A),
    "n_sig_below": sum(r["above"] >= 0.975 for r in A), "n_sig_above": sum(r["above"] <= 0.025 for r in A)}))
