"""Repeat of 41b380e7 on sedation run 2: OpenNeuro ds005620."""
DATA = [
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-awake_acq-EC_eeg.eeg",
     "1cf22e1fdf661f23a666421dbb575bf7ed4c689283822cd9612cde17106a8c71"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-awake_acq-EC_eeg.vhdr",
     "0419ef35ccbb2358014d6e0bfba9a4722dd6fade39294a1f74a25c1ac9c61b42"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-sed2_acq-rest_run-2_eeg.eeg",
     "4ebaf7db2a9798b9d12f8951e80fab4d76ae2089f30c82b4aa5f0e36af1a901d"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-sed2_acq-rest_run-2_eeg.vhdr",
     "57eb2a6fca6e973f187005b81a80a72a8af994984ea5719d5e7971269c585848"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-awake_acq-EC_eeg.eeg",
     "63befecc4397a5d5ada4401d956cd75c6a729af14acdd5b613217214d238dd79"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-awake_acq-EC_eeg.vhdr",
     "359402c978caeaa4213246dcb64d1e10279db3993544d58a7d7573c91c5234fe"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-sed2_acq-rest_run-2_eeg.eeg",
     "647f62a247fdb36d8b0d0376220ac9dd61e22bbc70ea2f788bcfd2b5b4783f94"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-sed2_acq-rest_run-2_eeg.vhdr",
     "7b4955e0f4b4ce7eccb509aa91eb6d913e6223250046e027bd2aa31249676b1d"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-awake_acq-EC_eeg.eeg",
     "6adb9e66f4c8a09fd8facf90c79d04d0df3b207e4dd5da6bc14d08a6c3ef6a42"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-awake_acq-EC_eeg.vhdr",
     "4f204fd4827ed3482ce868d6ca02c836b018c683e653a8fb843dd6743ed0d493"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-sed2_acq-rest_run-2_eeg.eeg",
     "a8e49db52652d98aa7cbb0b33220f74861338a08006d7de189aa44fedcb16ba8"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-sed2_acq-rest_run-2_eeg.vhdr",
     "984de440690ea2c579086a05685b42a194a906aa862d039124d2c00dc2d9c1fc"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-awake_acq-EC_eeg.eeg",
     "33652b88611261d817ac7fdbfc7604d38aae80fda8d2273de99da7775787fc34"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-awake_acq-EC_eeg.vhdr",
     "2d9b9fa3c17d0067483c5330919623e8a56d3be26762a0c6d492c24ecb69e7d6"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-sed2_acq-rest_run-2_eeg.eeg",
     "1f487b883509566392277c0ad4508fd8efd05532963f44c4ced2cfa47ad40ea8"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-sed2_acq-rest_run-2_eeg.vhdr",
     "c270bcfb7f5cebf9400a08b615d20f818f8266bd26f4619c86cbbda8e2121858"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-awake_acq-EC_eeg.eeg",
     "c9918570055c4428eccd875368151de3a95343a8adea9a9a27ca3aec930ec2e0"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-awake_acq-EC_eeg.vhdr",
     "0e44ab11b358ed3200a6c81b1b551c0be249fd91b78964c453e94b925ecc440f"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-sed2_acq-rest_run-2_eeg.eeg",
     "ca28b9509c6f6aa2f1bba9b66e73b69d28ed1132c478e76dd6c012714a69b32c"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-sed2_acq-rest_run-2_eeg.vhdr",
     "a4fe90074f2997f223198c3b8dbc023ae89bd0966951c3c72028f4d67f4778d2"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-awake_acq-EC_eeg.eeg",
     "84959f04d5757c38d9e93684b9c4ffc76784fb8a121665221f713178924ccf8c"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-awake_acq-EC_eeg.vhdr",
     "5a715ae24161a1a416ecf4c0467db9c9af6e5745a4b6b62aa12b886f402563e0"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-sed2_acq-rest_run-2_eeg.eeg",
     "912bf9b28c1c6d2374b8965df14c82ae8a02bbdf0cb93335b3c8c01c9d5caa0d"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-sed2_acq-rest_run-2_eeg.vhdr",
     "8c239437aceb6db5dfacf428fa56517a8be291b793ac580d87b11b7f6c804274"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-awake_acq-EC_eeg.eeg",
     "11e4914b21459f1ab88e189da6dde3a766ba31c81c84a8381128d10679e024a4"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-awake_acq-EC_eeg.vhdr",
     "eb1eda1cfa9cde2990c7fa88f1e3d227ac72124d757d58208a8b28fb4ef4e34e"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-sed2_acq-rest_run-2_eeg.eeg",
     "6bfacaee10c0d06f9a014673f5b1aa1b3d65c03b798d15b312ce3b73b9692e9a"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-sed2_acq-rest_run-2_eeg.vhdr",
     "f277ad4a62e380ac19cc57ece977ba27b3e18b1af0cd7659fc798524e5e05ea5"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-awake_acq-EC_eeg.eeg",
     "b3bd076ec4ffb935cbfc2e995d572163a2537fcd605c600acdd5ce62fe2b7eb6"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-awake_acq-EC_eeg.vhdr",
     "7db3d575b57bf2f5bc424ee1da4fe7dcbfe28f0583b71040072eb067b81deae6"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-sed2_acq-rest_run-2_eeg.eeg",
     "cfdc0fbfb09b975ab12694a4659ed6039bf28bb3b73acabb63cf4893d8fc03d7"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-sed2_acq-rest_run-2_eeg.vhdr",
     "e2247b3a7caf7486279db005ce9456153abd1afd6fbdb3066f9ca9f4d37b0a39"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-awake_acq-EC_eeg.eeg",
     "df08b14a3e95945d1e6f4a2435493c338dbd34787b2b5c85cf8060f266f6fd99"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-awake_acq-EC_eeg.vhdr",
     "0aa8a1f02ee044570f686fd44f93a2a433632934de58742bf463436f045d1ae9"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-sed2_acq-rest_run-2_eeg.eeg",
     "9efaade9ee3a7206f98d0dcf1a20c0cb10cf6287a3fe29defe0f5cf8a0175eec"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-sed2_acq-rest_run-2_eeg.vhdr",
     "99df5d8dc179193457e40ee74be84b37550f482ac26d78bfb74cdedf97c9b172"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-awake_acq-EC_eeg.eeg",
     "44c57ba21a345c7a9dc5b0da4b98e7629c61028f428f5b56fb6a06bd08d9bdf2"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-awake_acq-EC_eeg.vhdr",
     "1e68792b4f97fd1274db3161a60a21d8e77dc870220a098941e9ed0e397aae16"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-sed2_acq-rest_run-2_eeg.eeg",
     "0c4788e4721276f91f65b045c5336e076a1f1dbca75efb797b86f2cb597c4945"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-sed2_acq-rest_run-2_eeg.vhdr",
     "467dcf78fa6b4623301ca4eb4d9a8fcbe40056f5e3005e2abcb6223fcd8dfc4d"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-awake_acq-EC_eeg.eeg",
     "7f7f897d7ecd4fcfb7f9e25f3f0f7a3422f93d416bc62458a20fa3ee5d5a1612"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-awake_acq-EC_eeg.vhdr",
     "481ad0a89c57a89bef231129a050eed18df9a9fdfb4c7108828ed410942a7886"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-sed2_acq-rest_run-2_eeg.eeg",
     "e0220269fe896c6c626e50ffe887e8b680ccfca01f0ddd8e21d822bf525c501c"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-sed2_acq-rest_run-2_eeg.vhdr",
     "c4a86b3401d08dc4a10bb6d03b7290d53bcb520ecfc647405eaead002c3bde8d"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-awake_acq-EC_eeg.eeg",
     "1f60b91a719ccc55b240ae776e2dc4e2032ac8b39e60380fbc721446e1a031c4"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-awake_acq-EC_eeg.vhdr",
     "a5adf1fa3c9124a31eefa20dfae43be4266f066f96cf1904bc0aab288888c4f5"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-sed2_acq-rest_run-2_eeg.eeg",
     "4dc4ef7cddf513e1097e1e36d1210e770d84b0103d08140d86527ee8b018f289"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-sed2_acq-rest_run-2_eeg.vhdr",
     "ade69bad3389dfec299de182d5156b30f2d6bdd5ca5cc7841793a42fc9554a17"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-awake_acq-EC_eeg.eeg",
     "a59ee239e78c1b5561c38c169f32708552f02deeaff2c058d70dc5d79adfd6e3"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-awake_acq-EC_eeg.vhdr",
     "d48ae3c94d90c6c7dc09406ca74d107b48d5e7fa38365aec7f3c96e3d9b50937"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-sed2_acq-rest_run-2_eeg.eeg",
     "001c9e1ae52976507883297f46e2470b5405986bd36a1cb6aa4582eaa0d19e8a"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-sed2_acq-rest_run-2_eeg.vhdr",
     "1dfc6225daa1f96678ad85d681da91f5153a37cc8a30c7c514244b42e645e37d"),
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
        "verdict": "void" if res["front_alpha_db"]["change_ci"][1] <= 0 else "failed" if res["L_all_1_30"]["change_ci"][2] < 0 else "held"}))
