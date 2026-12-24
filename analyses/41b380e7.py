"""Front-back lagged phase locking, awake vs propofol sedation: OpenNeuro ds005620."""
DATA = [
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-awake_acq-EC_eeg.eeg",
     "1cf22e1fdf661f23a666421dbb575bf7ed4c689283822cd9612cde17106a8c71"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-awake_acq-EC_eeg.vhdr",
     "0419ef35ccbb2358014d6e0bfba9a4722dd6fade39294a1f74a25c1ac9c61b42"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-sed2_acq-rest_run-1_eeg.eeg",
     "d48209b68a87492e5ccbcf50f49dbcfd8f85a65fb7553754cf158fb5b69fadbc"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-sed2_acq-rest_run-1_eeg.vhdr",
     "9eb65cbc49de93578c3753da3a2396065d59de6cf0480c2057c8205c35ab5ab3"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-awake_acq-EC_eeg.eeg",
     "63befecc4397a5d5ada4401d956cd75c6a729af14acdd5b613217214d238dd79"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-awake_acq-EC_eeg.vhdr",
     "359402c978caeaa4213246dcb64d1e10279db3993544d58a7d7573c91c5234fe"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-sed2_acq-rest_run-1_eeg.eeg",
     "ce77cd3aa2d872ab09078e1cd8ea495f1b6e16504c97c338e78489d7a11e4582"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-sed2_acq-rest_run-1_eeg.vhdr",
     "cb3dcb62111539792c28795b34f2ea0b73836e57a98265e68e0438aeb12cd3ec"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-awake_acq-EC_eeg.eeg",
     "6adb9e66f4c8a09fd8facf90c79d04d0df3b207e4dd5da6bc14d08a6c3ef6a42"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-awake_acq-EC_eeg.vhdr",
     "4f204fd4827ed3482ce868d6ca02c836b018c683e653a8fb843dd6743ed0d493"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-sed2_acq-rest_run-1_eeg.eeg",
     "f5f37766127db42c0c3b9b2032a766c7e191beec208162f1eafab2e45a75b408"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-sed2_acq-rest_run-1_eeg.vhdr",
     "79f2bc70ab45edf5d26ead68ae08020e3b13d81b650c54f2064e0594972d77dd"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-awake_acq-EC_eeg.eeg",
     "33652b88611261d817ac7fdbfc7604d38aae80fda8d2273de99da7775787fc34"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-awake_acq-EC_eeg.vhdr",
     "2d9b9fa3c17d0067483c5330919623e8a56d3be26762a0c6d492c24ecb69e7d6"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-sed2_acq-rest_run-1_eeg.eeg",
     "e45720f96087bd170dc122b9cb6b1444fd07ff57a6b9223b5014d4851454ee1b"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-sed2_acq-rest_run-1_eeg.vhdr",
     "7e87d5db90c05bc1a33a80e43553e2c143517bac0c6b64e69d316abde2afff42"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-awake_acq-EC_eeg.eeg",
     "c9918570055c4428eccd875368151de3a95343a8adea9a9a27ca3aec930ec2e0"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-awake_acq-EC_eeg.vhdr",
     "0e44ab11b358ed3200a6c81b1b551c0be249fd91b78964c453e94b925ecc440f"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-sed2_acq-rest_run-1_eeg.eeg",
     "6389188b342e604636d90349d8303b9df1ba533438f4d3c157a452877684257f"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-sed2_acq-rest_run-1_eeg.vhdr",
     "2c1a91865a26520190ba77a17a112166e12ac010fed13d367bd056e509642c9e"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-awake_acq-EC_eeg.eeg",
     "84959f04d5757c38d9e93684b9c4ffc76784fb8a121665221f713178924ccf8c"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-awake_acq-EC_eeg.vhdr",
     "5a715ae24161a1a416ecf4c0467db9c9af6e5745a4b6b62aa12b886f402563e0"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-sed2_acq-rest_run-1_eeg.eeg",
     "10df48d12dea2202e3cd538ef80b8c027f6d860edfd44ee822bc4e4fe36edad8"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-sed2_acq-rest_run-1_eeg.vhdr",
     "e588416dfda9a87d466297a055726664c9a824be899790ca6dabae6ff0927cec"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1036/eeg/sub-1036_task-awake_acq-EC_eeg.eeg",
     "13ea95dc1a6670685050bbadbfee785ec28acc77ded6b04d0c1d8265d27a67b0"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1036/eeg/sub-1036_task-awake_acq-EC_eeg.vhdr",
     "96efe39e5b49062710c1207e4210025f282babf16d8836986bfc8c3ed14c4351"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1036/eeg/sub-1036_task-sed2_acq-rest_run-1_eeg.eeg",
     "24a2ce15acdfa063733bd54bb32597061a30c14855b63f9b79d2b91e758294ac"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1036/eeg/sub-1036_task-sed2_acq-rest_run-1_eeg.vhdr",
     "716869df069a63c5cf220fdf156eae2fdb7bdbda2a0596f1e8185ed2b464fa69"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-awake_acq-EC_eeg.eeg",
     "11e4914b21459f1ab88e189da6dde3a766ba31c81c84a8381128d10679e024a4"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-awake_acq-EC_eeg.vhdr",
     "eb1eda1cfa9cde2990c7fa88f1e3d227ac72124d757d58208a8b28fb4ef4e34e"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-sed2_acq-rest_run-1_eeg.eeg",
     "a2193cc1ddd6a347337e40eb6ab6d92f7dd307ea9c37e26006663fb2a44c0fe0"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-sed2_acq-rest_run-1_eeg.vhdr",
     "ce3f98afc353fe2225e6da6b08fa5442ec1ba23f0c02e3a43bf252e7e8e842f3"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-awake_acq-EC_eeg.eeg",
     "b3bd076ec4ffb935cbfc2e995d572163a2537fcd605c600acdd5ce62fe2b7eb6"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-awake_acq-EC_eeg.vhdr",
     "7db3d575b57bf2f5bc424ee1da4fe7dcbfe28f0583b71040072eb067b81deae6"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-sed2_acq-rest_run-1_eeg.eeg",
     "94303924290008d0f850b029a2b4f03e6200800441ba15c6d2d49676ac3190cd"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-sed2_acq-rest_run-1_eeg.vhdr",
     "8897b506b78eb98638f0e36310f3360d3ce6539ae0ec63198b201d0befacee00"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-awake_acq-EC_eeg.eeg",
     "df08b14a3e95945d1e6f4a2435493c338dbd34787b2b5c85cf8060f266f6fd99"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-awake_acq-EC_eeg.vhdr",
     "0aa8a1f02ee044570f686fd44f93a2a433632934de58742bf463436f045d1ae9"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-sed2_acq-rest_run-1_eeg.eeg",
     "5b24f059cb2f8329447d78e12bfbff954bf705d1c00edd9178b3328c3e14d81d"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-sed2_acq-rest_run-1_eeg.vhdr",
     "0ce5d4a67ee0d76c35ad33c8200427cbb2854856f7f0fae2e36795053a658f84"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-awake_acq-EC_eeg.eeg",
     "44c57ba21a345c7a9dc5b0da4b98e7629c61028f428f5b56fb6a06bd08d9bdf2"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-awake_acq-EC_eeg.vhdr",
     "1e68792b4f97fd1274db3161a60a21d8e77dc870220a098941e9ed0e397aae16"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-sed2_acq-rest_run-1_eeg.eeg",
     "d426749bf6830e2871d232732452c07a69ea06ec3c578081773191fa44acf3bf"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-sed2_acq-rest_run-1_eeg.vhdr",
     "0b506ccbe5dd623014fcdd6c4f10b59cadd9600224f69bed586f48aefd79b1e5"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-awake_acq-EC_eeg.eeg",
     "7f7f897d7ecd4fcfb7f9e25f3f0f7a3422f93d416bc62458a20fa3ee5d5a1612"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-awake_acq-EC_eeg.vhdr",
     "481ad0a89c57a89bef231129a050eed18df9a9fdfb4c7108828ed410942a7886"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-sed2_acq-rest_run-1_eeg.eeg",
     "da1c5a813a7e6dbd9dd46d1dbe6699c1117b45ac33b0288ab1bbbee40343c542"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-sed2_acq-rest_run-1_eeg.vhdr",
     "65b3829e535c646f931eb3a3b8e99b41244968ba8b6cb2cd5a3ec26b04d51268"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-awake_acq-EC_eeg.eeg",
     "1f60b91a719ccc55b240ae776e2dc4e2032ac8b39e60380fbc721446e1a031c4"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-awake_acq-EC_eeg.vhdr",
     "a5adf1fa3c9124a31eefa20dfae43be4266f066f96cf1904bc0aab288888c4f5"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-sed2_acq-rest_run-1_eeg.eeg",
     "ebbc5cc0a9632335c9b55ca662f529f11170036345c1f9677a25301e98440e7e"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-sed2_acq-rest_run-1_eeg.vhdr",
     "4fad99ba7adf621697c516e5a3041888d66236055f033b8142a9de84099d0e70"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-awake_acq-EC_eeg.eeg",
     "a59ee239e78c1b5561c38c169f32708552f02deeaff2c058d70dc5d79adfd6e3"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-awake_acq-EC_eeg.vhdr",
     "d48ae3c94d90c6c7dc09406ca74d107b48d5e7fa38365aec7f3c96e3d9b50937"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-sed2_acq-rest_run-1_eeg.eeg",
     "3d40c3eb53b4fe4482e20adb41a654d181248f859cd06ef989d591f1a5e8eeb4"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-sed2_acq-rest_run-1_eeg.vhdr",
     "5196a702d749fc41263aab29631b38da45ef3d187a4c5d2149c88204580c8165"),
]
import cmath, json, math, os, random, re
from array import array
from multiprocessing import Pool
from statistics import mean, median

FRONT, BACK = "Fp1 Fp2 F7 F3 Fz F4 F8".split(), "P7 P3 Pz P4 P8 O1 Oz O2".split()
SITES = FRONT + "T7 C3 Cz C4 T8".split() + BACK
FS, Q, SEC, W, STEP = 125, 40, 60, 250, 125             # block-average 5000 -> 125 Hz; 2-s Hann windows, 1-s steps
BANDS = {"all_1_30": (1, 30), "delta": (1, 4), "theta": (4, 8), "alpha": (8, 13), "beta": (13, 30)}
F = [k / 2 for k in range(2, 61)]                       # 1..30 Hz
HANN = [.5 - .5 * math.cos(2 * math.pi * t / W) for t in range(W)]
KC = [[h * math.cos(2 * math.pi * f * t / FS) for t, h in enumerate(HANN)] for f in F]
KS = [[-h * math.sin(2 * math.pi * f * t / FS) for t, h in enumerate(HANN)] for f in F]

def read(eeg):                                          # last 60 s, average reference over SITES
    hdr = open(eeg[:-4] + ".vhdr", encoding="utf-8", errors="replace").read()
    assert "SamplingInterval=200.0" in hdr and "IEEE_FLOAT_32" in hdr and "MULTIPLEXED" in hdr
    ch = {m[1]: int(m[0]) - 1 for m in re.findall(r"^Ch(\d+)=([^,]*),", hdr, re.M)}
    nc = int(re.search(r"NumberOfChannels=(\d+)", hdr)[1])
    n = os.path.getsize(eeg) // (4 * nc)
    take = min(n, SEC * FS * Q)
    d = array("f")
    with open(eeg, "rb") as g:
        g.seek(4 * nc * (n - take))
        d.fromfile(g, nc * take)
    X = {}
    for s in SITES:
        if s in ch:
            v = d[ch[s]::nc]
            X[s] = [a / Q for a in map(sum, zip(*[v[k::Q] for k in range(Q)]))]
    ref = [mean(c) for c in zip(*X.values())]
    return {s: [a - b for a, b in zip(x, ref)] for s, x in X.items()}

def lz76(s):
    i, c, n = 0, 0, len(s)
    while i < n:
        k = 1
        while i + k <= n and s[i:i + k] in s[:i + k - 1]:
            k += 1
        c += 1; i += k
    return c

def state(eeg):
    rng = random.Random(os.path.basename(eeg))
    X = read(eeg)
    nw = (len(X["Pz"]) - W) // STEP + 1
    U = {}                                              # unit phase per site, frequency, window
    P = {}
    for s, x in X.items():
        if s not in FRONT + BACK:
            continue
        U[s], pw = [], []
        seg = []
        for w in range(nw):
            y = x[w * STEP:w * STEP + W]; m = mean(y)
            seg.append([a - m for a in y])
        for c, k in zip(KC, KS):
            z = [complex(math.sumprod(c, y), math.sumprod(k, y)) for y in seg]
            U[s].append([v / (abs(v) or 1) for v in z]); pw.append(mean(abs(v) ** 2 for v in z))
        P[s] = pw
    im = [[] for _ in F]; re_ = [[] for _ in F]; null = [[] for _ in F]
    for a in FRONT:
        for b in BACK:
            if a in U and b in U:
                sh = list(range(nw)); rng.shuffle(sh)
                for i in range(len(F)):
                    x, y = U[a][i], U[b][i]
                    c = sum(p * q.conjugate() for p, q in zip(x, y)) / nw
                    im[i].append(abs(c.imag)); re_[i].append(abs(c))
                    null[i].append(abs(sum((x[w] * y[sh[w]].conjugate()).imag for w in range(nw)) / nw))
    band = lambda T, lo, hi: mean(mean(T[i]) for i, f in enumerate(F) if lo <= f <= hi)
    lz = []
    for s, x in X.items():
        for w in range(0, len(x) - 1249, 1250):
            y = x[w:w + 1250]; m = median(y)
            lz.append(lz76("".join("1" if v > m else "0" for v in y)) * math.log2(1250) / 1250)
    pf = [mean(P[s][i] for s in FRONT if s in P) for i in range(len(F))]
    out = {"L_" + b: band(im, *r) for b, r in BANDS.items()}
    out |= {"floor": band(null, 1, 30), "plv": band(re_, 1, 30), "lz": mean(lz), "nw": nw, "pairs": len(im[0]),
            "front_alpha_db": 10 * math.log10(mean(p for p, f in zip(pf, F) if 8 <= f <= 13))}
    return out

def ci(v):
    rng = random.Random(1)
    b = sorted(mean(rng.choices(v, k=len(v))) for _ in range(10000))
    return [round(x, 4) for x in (mean(v), b[250], b[9749])]

if __name__ == "__main__":
    E = ["data/" + u.split("/")[-1] for u, _ in DATA if u.endswith(".eeg")]
    A, S = [e for e in E if "awake" in e], [e for e in E if "sed2" in e]
    with Pool() as pool:
        R = pool.map(state, A + S, chunksize=1)
    A, S = R[:len(A)], R[len(A):]
    keys = [k for k in A[0] if k not in ("nw", "pairs")]
    D = {k: [s[k] - a[k] for a, s in zip(A, S)] for k in keys}
    res = {k: {"awake": round(mean(a[k] for a in A), 4), "sedated": round(mean(s[k] for s in S), 4), "change_ci": ci(D[k]),
               "people_down": sum(d < 0 for d in D[k])} for k in keys}
    print(json.dumps({"n_people": len(A), "windows_min": min(r["nw"] for r in R), "windows_max": max(r["nw"] for r in R),
        "pairs_min": min(r["pairs"] for r in R), "results": res,
        "verdict": "void" if res["lz"]["change_ci"][2] >= 0 else "held" if res["L_all_1_30"]["change_ci"][2] < 0 else "failed"}))
