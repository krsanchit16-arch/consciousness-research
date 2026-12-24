"""e9795639: is the lagged covariance of 8-13 Hz resting EEG symmetric (balanced flows)?
Rule: balance fails if >=28/40 people have a positive odd-block . even-block antisymmetric part;
per-channel delays are fitted and removed first; void if planted 1-sample skew also gives >=28.
Chosen before any result: 19 standard 10-20 channels (no numpy here); the last 0.5 s of each 2 s
block is dropped so filter memory barely links odd and even blocks.
Null: whitened components shifted in time independently (reversible on average, same zero-lag covariance)."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S041/S041R02.edf", "3c67750762b3ccdc5d76f81e13bd10b996a7d7f6b7a3de4f16985a21484d08d0"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S042/S042R02.edf", "34bdf9da7d2a4845db721022179717d6ab5b9e7acb47e2c8f96be20a4c6fc30f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S043/S043R02.edf", "51f6d82c5ce4c53a4bc5477d3fa8decd78cc6e3656209b8324df9be0030f27b2"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S044/S044R02.edf", "52dd4f7c19b57e0f61aef7db45993dd60678657045b7541e390defb5602724f4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S045/S045R02.edf", "91c60dc17ea3b0c8a636b727f5d2caa9d84d6813bbc2a63b40a80d6186e8b75a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S046/S046R02.edf", "73f41c42ba32cc7acb2d2312bd33308378310e3a4be74490589b95e91fb64d45"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S047/S047R02.edf", "bf7069f688dd19df47c0f9f9b0fcdd6c01fba48a170d5c0dae8551abec383388"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S048/S048R02.edf", "dba6cfa10d8bf65a0ecf681c3d1f7112bfc96e50eaa9c2782a52dc90fb81ef00"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S049/S049R02.edf", "1a717c22907a799d191aa1e34b4702d5429359f0d10419ae64aa3baf6d4a9241"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S050/S050R02.edf", "e4d2e4444e5dd830417f8729a549daba168d49e2f2db6467f44aa75ab9554474"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S051/S051R02.edf", "e4d456647129cdfb07b277b2c9a2c761d2e6fe92ff273bd6a15456aa5118b4c9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S052/S052R02.edf", "2ca319811ed895cb132183e3fdcbae6e493bad2759c806833a234c0e7d65fb7e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S053/S053R02.edf", "e9a60f7a8aea15a1093cfbbd58e2f4cedcbd4ca1fab1fdbaf272386cf87b4bbd"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S054/S054R02.edf", "55442382a62972894ca7ffcb353b8aa4048043d805da35fff567ad37b47a85e8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S055/S055R02.edf", "e872c1d3f02e88cd7c040953e4693c851899a0e3020e85aec1373db26cb1503b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S056/S056R02.edf", "061c293fe7d9d36359e77b59c26693809fdf02a4629fee46e9c857b98aa9ad47"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S057/S057R02.edf", "e38e0435c54470b41f2c2fde3685d58dddaa127e989474eb30955a5d14009969"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S058/S058R02.edf", "1ccaa3ea370002190f9d69c0f799c2e061050388e12ff37acd8d69e09f34d5d8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S059/S059R02.edf", "0135175166b23559b8ff05f4e3a4fa0ba0fa24a65b411e0bc1e20dfda9d89074"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S060/S060R02.edf", "597c676b123c5e834048a91035349ce2f72116eef1b80c64602587def6354ad5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S061/S061R02.edf", "e6c090a982e016f10248e16123afd230f8725c5a8bfd56774cb659e94efc3783"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S062/S062R02.edf", "5ce5b78bebf8a5e7cb5ed88064f0ef25f3c7cea58ffbf791453d5aa2fbdad831"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S063/S063R02.edf", "5611a5b628d656e04f3c11c64c3d9da543098757ccff5ee6b41b8b069c3aa682"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S064/S064R02.edf", "ba4aac54d62892710166b5038da3485a1158d1e03cca99fa9710922623a35bd6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S065/S065R02.edf", "8b33a98df8b418688cc3e5fdcc931c78fc616f6a2f82bf3c166455715b3a9ed1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S066/S066R02.edf", "6ac66d3775bf65c163f944648a5a608248071ae401b45acfa7adca1fe98bd23e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S067/S067R02.edf", "814eb9ee675c39178536aec7223f88869ce3dc0a02592fc422995bf8c9a8f192"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S068/S068R02.edf", "b8207c54c2f123032ba589c1d69ebe39503cbd4f539e96935da842fdf9dcfd4d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S069/S069R02.edf", "10456a512b499a18be5cd9d8e6835ad45ab8666db79e25470b7785b062e43e85"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S070/S070R02.edf", "26e7f3e389e357fe2070157a1d4fa0f504cb8e9cefbfcbb2f1cc5997e71a0e7c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S071/S071R02.edf", "d2ba66c8ec637b4fc6304b0562cbce0874ed0faea3464a72221840390717d7d6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S072/S072R02.edf", "4d9044d0e5c9c0d71becc31e5f5c1eb5739303905c4523566bf63de7497ff5a4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S073/S073R02.edf", "843e65b4b436dbd13649e680c90c807d033bb15de8e80e167dcec74335c5db60"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S074/S074R02.edf", "0135aacd143f05dcde96a748fb925d60823187e0b4a910051d81c91a85b72bed"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S075/S075R02.edf", "712ea0f0fd69d3b108cde439012068e81b4cae645d170a93d52c1ead4dd45877"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S076/S076R02.edf", "092bbc018ef8bbfe21ff2ebf10e9587c00a1836a922c391e632b829e38aef05a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S077/S077R02.edf", "164a6d74ebbd56ec2f8a4cc182ff49b6e41b01796d76ee0d3f245e03a6d4675f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S078/S078R02.edf", "3201f4cdd5585a66c882504f15b3427187c78effd66d16976e178ec396abd878"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S079/S079R02.edf", "1a43e3f707804eaeec05bda7513e811ada8701131b93650de93131e2e1befb88"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S080/S080R02.edf", "d4bca47e46e37452771dd39b66a98cffaff0bf9235a8c03efbe3c8edac3d3978"),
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

rng = random.Random(0)
real, null, skew, before, rates = [], [], [], [], set()
for u, _ in DATA:
    x, fs = load("data/" + os.path.basename(u))
    rates.add(fs)
    y = band(x, fs)
    a, b = stat(y, fs)
    real.append(a); before.append(b)
    z = shifted(y, rng)
    null.append(stat(z, fs)[0])
    late = [rng.random() < 0.5 for _ in z]  # planted skew: about half the channels 1 sample late
    skew.append(stat([c[:-1] if q else c[1:] for q, c in zip(late, z)], fs))
def up(v):
    return sum(a > 0 for a in v)
planted = up([s[0] for s in skew])
verdict = "void" if planted >= 28 else ("failed" if up(real) >= 28 else "held")
print(json.dumps({"people": len(real), "positive": up(real), "positive_before_removal": up(before),
                  "null_positive": up(null), "planted_skew_positive": planted,
                  "planted_skew_positive_before_removal": up([s[1] for s in skew]),
                  "median_ratio": round(median(real), 5), "median_ratio_before_removal": round(median(before), 5),
                  "planted_median_ratio": round(median(s[0] for s in skew), 5),
                  "planted_median_ratio_before_removal": round(median(s[1] for s in skew), 5),
                  "verdict": verdict}))
