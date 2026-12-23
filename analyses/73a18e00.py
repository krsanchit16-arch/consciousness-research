"""73a18e00: bistable vs varying-gain law for the Oz alpha envelope, eegmmidb eyes closed."""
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

def envelope(x):
    m = mean(x)
    X = fft([complex(v - m) for v in x])
    P = [abs(c) ** 2 for c in X[:N // 2]]
    w = round(0.25 / DF)
    sm = lambda k: mean(P[k - w:k + w + 1]) * k
    k0 = max(range(round(7.5 / DF), round(12.5 / DF) + 1), key=sm)
    flank = mean(P[k] * k for lo, hi in ((5, 6), (14, 16)) for k in range(round(lo / DF), round(hi / DF)))
    z = [0j] * M
    for j in range(-HALF, HALF + 1):
        z[j % M] = X[k0 + j]
    rho = [abs(v) ** 2 for v in fft(z, 1)][10:-10]
    m = mean(rho)
    return sm(k0) / flank, [max(v / m, 1e-6) for v in rho]

def fit_bistable(x, kfree=True):
    """EM: p Exp(m1) + (1-p) Gamma(k, mean m2), k in [1, 50]. Returns log density."""
    best = None
    for hi in (1.0, 2.0, 3.5):
        p, m1, m2, k = 0.5, 0.3, hi, 3.0 if kfree else 1.0
        for _ in range(60):
            c = k * math.log(k / m2) - math.lgamma(k)
            r = []
            for v in x:
                a = p / m1 * math.exp(-v / m1)
                b = (1 - p) * math.exp(c + (k - 1) * math.log(v) - k * v / m2)
                r.append(a / (a + b) if a + b > 0 else 0.0)
            s1 = sum(r); s2 = len(x) - s1
            p = min(0.95, max(0.05, s1 / len(x)))
            m1 = max(0.02, sum(a * v for a, v in zip(r, x)) / max(s1, 1e-9))
            m2 = max(0.02, sum((1 - a) * v for a, v in zip(r, x)) / max(s2, 1e-9))
            if kfree:
                s = math.log(m2) - sum((1 - a) * math.log(v) for a, v in zip(r, x)) / max(s2, 1e-9)
                s = max(s, 1e-3)
                k = min(50.0, max(1.0, (3 - s + math.sqrt((s - 3) ** 2 + 24 * s)) / (12 * s)))
        c = k * math.log(k / m2) - math.lgamma(k)
        ld = (lambda v, p=p, m1=m1, m2=m2, k=k, c=c: math.log(max(1e-300,
              p / m1 * math.exp(-v / m1) + (1 - p) * math.exp(c + (k - 1) * math.log(v) - k * v / m2))))
        L = sum(map(ld, x))
        if best is None or L > best[0]:
            best = (L, ld, k)
    return best[1], best[2]

def fit_lomax(x):
    best = None
    for i in range(80):
        lam = math.exp(-2 + 0.12 * i)
        al = len(x) / sum(math.log1p(v / lam) for v in x)
        L = len(x) * math.log(al / lam) - (al + 1) * sum(math.log1p(v / lam) for v in x)
        if best is None or L > best[0]:
            best = (L, lam, al)
    _, lam, al = best
    return lambda v: math.log(al / lam) - (al + 1) * math.log1p(v / lam)

def compare(rho):
    """Held-out log-likelihood gain per sample: bistable minus Lomax, bistable minus two exponentials."""
    A = [v for i, v in enumerate(rho) if (i // 50) % 2 == 0]
    B = [v for i, v in enumerate(rho) if (i // 50) % 2 == 1]
    d, e, ks = [], [], []
    for tr, te in ((A, B), (B, A)):
        g, k = fit_bistable(tr)
        g2, _ = fit_bistable(tr, False)
        h = fit_lomax(tr)
        d.append(mean(g(v) - h(v) for v in te))
        e.append(mean(g(v) - g2(v) for v in te))
        ks.append(k)
    return mean(d), mean(e), mean(ks)

def synth(rng, bistable):
    z, u, dt, out = 0.5 + 0j, 0.0, 1 / FS / 4, []
    rot, sd = cmath.exp(2j * math.pi * 10 * dt), math.sqrt(dt)
    for i in range(4 * (N + 800)):
        q = abs(z) ** 2
        g = 6 * (-1 + 4.4 * q - 3.4 * q * q) if bistable else -5
        z = (z + g * z * dt + 0.9 * sd * complex(rng.gauss(0, 0.7), rng.gauss(0, 0.7))) * rot
        u += -u * dt / 2 + 0.6 * sd * rng.gauss(0, 1)      # slow log-gain, time constant 2 s
        if i % 4 == 0:
            out.append(z.real * (1 if bistable else math.exp(u)))
    return out[-N:]

def ci(d):
    m, e = mean(d), stdev(d) / math.sqrt(len(d)) * 2.05
    return [round(v, 4) for v in (m, m - e, m + e)]

rng = random.Random(2)
ctl = {b: [compare(envelope(synth(rng, b))[1])[0] for _ in range(20)] for b in (True, False)}
R = [envelope(read_oz("data/" + u.split("/")[-1])) for u, _ in DATA]
C = [compare(r[1]) for r in R if r[0] >= 2]
g2s = [mean(v * v for v in r[1]) for r in R if r[0] >= 2]
print(json.dumps({
    "control_bistable_ci": ci(ctl[True]), "control_varying_gain_ci": ci(ctl[False]),
    "n_all": len(R), "n_alpha": len(C), "mean_g2": round(mean(g2s), 3),
    "gain_vs_lomax_ci": ci([c[0] for c in C]), "n_bistable_wins": sum(c[0] > 0 for c in C),
    "gain_vs_two_exp_ci": ci([c[1] for c in C]), "median_k": round(median(c[2] for c in C), 2),
    "median_gain_vs_lomax": round(median(c[0] for c in C), 4)}))
