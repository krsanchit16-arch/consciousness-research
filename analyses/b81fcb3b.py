"""Does the front-back lagged link survive 4 min of propofol sedation? OpenNeuro ds005620."""
DATA = [
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-awake_acq-EC_eeg.eeg",
     "1cf22e1fdf661f23a666421dbb575bf7ed4c689283822cd9612cde17106a8c71"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-awake_acq-EC_eeg.vhdr",
     "0419ef35ccbb2358014d6e0bfba9a4722dd6fade39294a1f74a25c1ac9c61b42"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-sed_acq-rest_run-1_eeg.eeg",
     "d080093b1d06b804d37d4188acdcdadc1b5aa4857c116daa68014e590c416942"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1010/eeg/sub-1010_task-sed_acq-rest_run-1_eeg.vhdr",
     "7870e38a4c623b9dc55b15dec7a8a33427b36f6e6a82882aee2fe0e373b2a5eb"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-awake_acq-EC_eeg.eeg",
     "63befecc4397a5d5ada4401d956cd75c6a729af14acdd5b613217214d238dd79"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-awake_acq-EC_eeg.vhdr",
     "359402c978caeaa4213246dcb64d1e10279db3993544d58a7d7573c91c5234fe"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-sed_acq-rest_run-1_eeg.eeg",
     "ac5305067dbf7703881284782d1f3fb974c088c118763cde61e3e32dd0823130"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1016/eeg/sub-1016_task-sed_acq-rest_run-1_eeg.vhdr",
     "47839a58aa02440fca98305ad47f28aa604b140da87b18ffbf5f4bcf0b5b5810"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-awake_acq-EC_eeg.eeg",
     "6adb9e66f4c8a09fd8facf90c79d04d0df3b207e4dd5da6bc14d08a6c3ef6a42"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-awake_acq-EC_eeg.vhdr",
     "4f204fd4827ed3482ce868d6ca02c836b018c683e653a8fb843dd6743ed0d493"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-sed_acq-rest_run-1_eeg.eeg",
     "621d4ad2c3c031bdce8a34e89be68cff7f0ac809f145889c6054e0963de8b164"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1017/eeg/sub-1017_task-sed_acq-rest_run-1_eeg.vhdr",
     "b09891f570be497605d8cf52c5c8ca415cdd05d1be18ede071589f04c9bc349f"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-awake_acq-EC_eeg.eeg",
     "33652b88611261d817ac7fdbfc7604d38aae80fda8d2273de99da7775787fc34"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-awake_acq-EC_eeg.vhdr",
     "2d9b9fa3c17d0067483c5330919623e8a56d3be26762a0c6d492c24ecb69e7d6"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-sed_acq-rest_run-1_eeg.eeg",
     "bd0aa9d3061184c58e756343e2ad5c8b78f1702ac38a3b6f21e4c0ee0d5fdcf1"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1022/eeg/sub-1022_task-sed_acq-rest_run-1_eeg.vhdr",
     "3035f81af69abffcb3fa8ee9f4734d39afb969f2b1e86154aba0c4c814887308"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-awake_acq-EC_eeg.eeg",
     "c9918570055c4428eccd875368151de3a95343a8adea9a9a27ca3aec930ec2e0"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-awake_acq-EC_eeg.vhdr",
     "0e44ab11b358ed3200a6c81b1b551c0be249fd91b78964c453e94b925ecc440f"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-sed_acq-rest_run-1_eeg.eeg",
     "a52c1f737cd603acca9369f5a43e7814ff8c840cf5136aee95c7ad69cf5d3fd9"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1024/eeg/sub-1024_task-sed_acq-rest_run-1_eeg.vhdr",
     "215c3d74e401fc5ceba900e6e047eac870c87550aff9f4513f09d40c638fc99a"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-awake_acq-EC_eeg.eeg",
     "84959f04d5757c38d9e93684b9c4ffc76784fb8a121665221f713178924ccf8c"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-awake_acq-EC_eeg.vhdr",
     "5a715ae24161a1a416ecf4c0467db9c9af6e5745a4b6b62aa12b886f402563e0"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-sed_acq-rest_run-1_eeg.eeg",
     "a1ee7c4e4c5b5bdf079e1f66f5ce03852efb3dbf97db89b9f0ee935c6c1b0ede"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1033/eeg/sub-1033_task-sed_acq-rest_run-1_eeg.vhdr",
     "e9ce0c9a0e60412dc8ff0671bcd3e2acf3bc549b75814c42ca03d84cd7bbe5cf"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1036/eeg/sub-1036_task-awake_acq-EC_eeg.eeg",
     "13ea95dc1a6670685050bbadbfee785ec28acc77ded6b04d0c1d8265d27a67b0"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1036/eeg/sub-1036_task-awake_acq-EC_eeg.vhdr",
     "96efe39e5b49062710c1207e4210025f282babf16d8836986bfc8c3ed14c4351"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1036/eeg/sub-1036_task-sed_acq-rest_run-1_eeg.eeg",
     "ffcbbcb4e76f4fc0eb96ff7ed107b7f05f15801fd74854c5dc86d52c9f8a39a8"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1036/eeg/sub-1036_task-sed_acq-rest_run-1_eeg.vhdr",
     "b76c0efee8600bc231d43ed094bb3bd87495a05a7df1c0ecc505f40cea655412"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-awake_acq-EC_eeg.eeg",
     "11e4914b21459f1ab88e189da6dde3a766ba31c81c84a8381128d10679e024a4"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-awake_acq-EC_eeg.vhdr",
     "eb1eda1cfa9cde2990c7fa88f1e3d227ac72124d757d58208a8b28fb4ef4e34e"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-sed_acq-rest_run-1_eeg.eeg",
     "4fad3aa35b75db8408623690f7377b6b4bab767ee9de4c6ecf20fb28a3ba00fc"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1045/eeg/sub-1045_task-sed_acq-rest_run-1_eeg.vhdr",
     "a9ba5e876a72e2727a261fd6732279a80452c04bf19e9cee2e52dc3624128ce1"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-awake_acq-EC_eeg.eeg",
     "b3bd076ec4ffb935cbfc2e995d572163a2537fcd605c600acdd5ce62fe2b7eb6"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-awake_acq-EC_eeg.vhdr",
     "7db3d575b57bf2f5bc424ee1da4fe7dcbfe28f0583b71040072eb067b81deae6"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-sed_acq-rest_run-1_eeg.eeg",
     "641bfa7b18d752b9c6549fdf4cc7412b91f807dc23bd6af81edc54fd69f774b2"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1046/eeg/sub-1046_task-sed_acq-rest_run-1_eeg.vhdr",
     "ac5c4f1511c811c4d1809092bf661b3df3cba8d7a44509fe7ed9bfae3d28fa54"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-awake_acq-EC_eeg.eeg",
     "df08b14a3e95945d1e6f4a2435493c338dbd34787b2b5c85cf8060f266f6fd99"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-awake_acq-EC_eeg.vhdr",
     "0aa8a1f02ee044570f686fd44f93a2a433632934de58742bf463436f045d1ae9"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-sed_acq-rest_run-1_eeg.eeg",
     "650858c8f666a57463095abfd9a68cdc32abb24d981b0a27531d7f76a6083841"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1054/eeg/sub-1054_task-sed_acq-rest_run-1_eeg.vhdr",
     "706610d7e7705f6c93b3ef3837f570919ead995d02d4c437ba3c6ec1c50ffe80"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-awake_acq-EC_eeg.eeg",
     "44c57ba21a345c7a9dc5b0da4b98e7629c61028f428f5b56fb6a06bd08d9bdf2"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-awake_acq-EC_eeg.vhdr",
     "1e68792b4f97fd1274db3161a60a21d8e77dc870220a098941e9ed0e397aae16"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-sed_acq-rest_run-1_eeg.eeg",
     "c1ed847fe700bdc20b5c08050ba121a248fe053d43b3837fdcf6fab123457942"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1055/eeg/sub-1055_task-sed_acq-rest_run-1_eeg.vhdr",
     "7642e51ef0dd55476f7a48294bab27a25a895c845025b874ef1446139e62d505"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-awake_acq-EC_eeg.eeg",
     "7f7f897d7ecd4fcfb7f9e25f3f0f7a3422f93d416bc62458a20fa3ee5d5a1612"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-awake_acq-EC_eeg.vhdr",
     "481ad0a89c57a89bef231129a050eed18df9a9fdfb4c7108828ed410942a7886"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-sed_acq-rest_run-1_eeg.eeg",
     "bb7ae0a8650f855188f191fd8144dcf8b54aab04cc215fff74128cad3b8219ee"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1057/eeg/sub-1057_task-sed_acq-rest_run-1_eeg.vhdr",
     "3fb907ea4b4cf7df9fe8ec38853154a9ebbf125fce1a7797e64a3ff22512286f"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-awake_acq-EC_eeg.eeg",
     "1f60b91a719ccc55b240ae776e2dc4e2032ac8b39e60380fbc721446e1a031c4"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-awake_acq-EC_eeg.vhdr",
     "a5adf1fa3c9124a31eefa20dfae43be4266f066f96cf1904bc0aab288888c4f5"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-sed_acq-rest_run-1_eeg.eeg",
     "5b668d6b6d1835920669ef55f68c403b04534b01212c718634ce0ea401e89acf"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1060/eeg/sub-1060_task-sed_acq-rest_run-1_eeg.vhdr",
     "ae4b1e66cf0db55a86707f9f2633cb14201f7894fb083658983f0ded3a2575ba"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-awake_acq-EC_eeg.eeg",
     "a59ee239e78c1b5561c38c169f32708552f02deeaff2c058d70dc5d79adfd6e3"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-awake_acq-EC_eeg.vhdr",
     "d48ae3c94d90c6c7dc09406ca74d107b48d5e7fa38365aec7f3c96e3d9b50937"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-sed_acq-rest_run-1_eeg.eeg",
     "f437300d1ce6dffafc4ce1bfaf6eb38f96d2209e96a820f754d5957d3fa29fa2"),
    ("https://s3.amazonaws.com/openneuro.org/ds005620/sub-1061/eeg/sub-1061_task-sed_acq-rest_run-1_eeg.vhdr",
     "f3c0babe04180898180d1aad1e292d5597fc5c48e88c59bf1cd9d0a5d5e516f4"),
]
import cmath, json, math, os, random, re
from array import array
from multiprocessing import Pool
from statistics import mean, median

FRONT, BACK = "Fp1 Fp2 F7 F3 Fz F4 F8".split(), "P7 P3 Pz P4 P8 O1 Oz O2".split()
SITES = FRONT + "T7 C3 Cz C4 T8".split() + BACK
FS, Q, SEC, W, STEP = 125, 40, 240, 250, 125             # block-average 5000 -> 125 Hz; 2-s Hann windows, 1-s steps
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
                SH = [rng.sample(range(nw), nw) for _ in range(5)]
                for i in range(len(F)):
                    x, y = U[a][i], U[b][i]
                    c = sum(p * q.conjugate() for p, q in zip(x, y)) / nw
                    im[i].append(abs(c.imag)); re_[i].append(abs(c))
                    null[i].append(mean(abs(sum((x[w] * y[sh[w]].conjugate()).imag for w in range(nw)) / nw) for sh in SH))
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
    out |= {"E_" + b: band(im, *r) - band(null, *r) for b, r in BANDS.items()}
    return out

def ci(v):
    rng = random.Random(1)
    b = sorted(mean(rng.choices(v, k=len(v))) for _ in range(10000))
    return [round(x, 4) for x in (mean(v), b[250], b[9749])]

if __name__ == "__main__":
    E = ["data/" + u.split("/")[-1] for u, _ in DATA if u.endswith(".eeg")]
    A, S = [e for e in E if "awake" in e], [e for e in E if "task-sed_" in e]
    with Pool(2) as pool:
        R = pool.map(state, A + S, chunksize=1)
    A, S = R[:len(A)], R[len(A):]
    keys = [k for k in A[0] if k not in ("nw", "pairs")]
    D = {k: [s[k] - a[k] for a, s in zip(A, S)] for k in keys}
    res = {k: {"awake": round(mean(a[k] for a in A), 4), "sedated": round(mean(s[k] for s in S), 4), "change_ci": ci(D[k]),
               "people_down": sum(d < 0 for d in D[k])} for k in keys}
    T = [s["E_all_1_30"] - a["E_all_1_30"] / 2 for a, s in zip(A, S)]
    t = ci(T)
    print(json.dumps({"E_sed_minus_half_awake_ci": t, "people_above": sum(v > 0 for v in T), "n_people": len(A), "windows_min": min(r["nw"] for r in R), "windows_max": max(r["nw"] for r in R),
        "pairs_min": min(r["pairs"] for r in R), "results": res,
        "verdict": "void" if res["front_alpha_db"]["change_ci"][1] <= 0 or t[1] <= 0 <= t[2] else "held" if t[1] > 0 else "failed"}))
