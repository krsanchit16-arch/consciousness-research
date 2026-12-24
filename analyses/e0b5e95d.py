"""e0b5e95d: is the direction of the delay-free 8-13 Hz lagged asymmetry shared across people?
Template = mean pattern of S041-S080; score = its dot product with each of S081-S109 (26 people).
Rule: failed (direction shared, not a frozen random current) if >=19/26 positive; void if surrogates give >=19."""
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
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S081/S081R02.edf", "feca30506294768d8b87d959f757ea1c95e17dd5749627a6d7cb4488b314e230"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S082/S082R02.edf", "5a60133110089cd88b358a949f2e1d584fa14f90ff4c4016554f4e3a827aed5c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S083/S083R02.edf", "27108699388b469a3d7c75e75d9156b168715f9cfec764c11ea45d8b188dab1d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S084/S084R02.edf", "eba216592aa8b26c390fe02a33773d9d007cd7b9cd886b18fc9250b649d7e4fa"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S085/S085R02.edf", "a89c675ea2e6e0211aaea83cc2fe0d154bb1984c1ed836868f283f0f61b6c943"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S086/S086R02.edf", "4a9237d42c10627cb84d023b5b7056000f3575ee82c10918e4cee3960f27e0e8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S087/S087R02.edf", "869950862ef4df60bc0a4dde3316a8db3780262e29e65a1fd4d98ab20c9859f4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S089/S089R02.edf", "44c5016ee50908df260c8adb6d195c44824787637b2537ee823efcabbc8cfac6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S090/S090R02.edf", "19877620e881df6cf52aa25b6383dd55d9097e4425b16b9451f99d68a67c51f7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S091/S091R02.edf", "a7a4ae35661c7ca877f353762e1717f6441dea1fa345fc8e4908381197cd25aa"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S093/S093R02.edf", "35ccae312fc9b7a87d3b485bd8cd0721c579d722a78e5e0802d2ba65f07a2e66"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S094/S094R02.edf", "5f08c5aaf8e21015ae6fce4a8f8e6e6e658df662e393ec77fc75689bb0a94c63"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S095/S095R02.edf", "1b71278872c1d079892ce8593c714b5dfe0d8a8f17c0133db8ad0bb4eff7cadf"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S096/S096R02.edf", "2a8c6c0c88ba142d17c19c902dce4befd1a2cc497bd43e112c14bfeee792ee18"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S097/S097R02.edf", "1b138117c090c2041b27984970a5f0a568b5a95b2235c29cd4189c28365b3d21"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S098/S098R02.edf", "2d710c6eac0d9bf911512a5cd3ef10f168592af7b2d4f76aa7378c77a9b83bb5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S099/S099R02.edf", "ee86fd6058f1996d9535938c1cd6eea923ce7dd06774bad24ec342c0a1c1a2af"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S101/S101R02.edf", "0b999b572a22c300088a4d0f7288a9adc7d09c554a8216b1231124a73468dfee"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S102/S102R02.edf", "dedc3e5421cfd02d5505738c92bfe77ad7afc5478cc5c63f1ee07598a66af255"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S103/S103R02.edf", "62217247b15b987831cddf456d3e45904d06d470926e6df2e4ae8e4c23b1b08e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S104/S104R02.edf", "02b55d7a4f3e38a37ae12acc81cbf1f9c6f40ececb6290fca2a902c19ce6b180"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S105/S105R02.edf", "8816d8070f58a9ddee89d1d6f9923c9df3d73707a0a204953a128b6c357d237c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S106/S106R02.edf", "fec905ea2aa23a83ee57ec8cfa2dc7babdb169a3ddc3d71623f350ff4a54b340"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S107/S107R02.edf", "ee27e5b4641392d705cb7ebf76cc42355edd23aabff64aa34495e5cbe9436d79"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S108/S108R02.edf", "2e117bc915d3720afd714e82f1769b0f8a1f040e39ba735fd1c3d2f0e704301a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S109/S109R02.edf", "006fc0cfb18c2084a453578484b2252b6c1dbe5608d73e20717a39b557a1d429"),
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
    """Antisymmetric lagged-covariance pattern, channel delays removed, scaled by covariance size."""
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
    R = [undelay(a, s, n) for a, s in zip(A, S)]
    s = math.sqrt(dot(*S))
    return [(p + q) / s for p, q in zip(*R)]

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
train, test, null = [], [], []
for u, _ in DATA:
    f = os.path.basename(u)
    y = band(*load("data/" + f))
    p = stat(y, 160.0)
    if int(f[1:4]) <= 80:
        train.append(p)
    else:
        test.append(p)
        null.append(stat(shifted(y, rng), 160.0))
T = [sum(c) / len(train) for c in zip(*train)]
def cos(p):
    return dot(p, T) / math.sqrt(dot(p, p) * dot(T, T))
real, sur = [cos(p) for p in test], [cos(p) for p in null]
pos, npos, n = sum(c > 0 for c in real), sum(c > 0 for c in sur), len(CH)
pairs = sorted(((abs(T[i * n + j]), CH[i], CH[j]) for i in range(n) for j in range(i)), reverse=True)[:4]
verdict = "void" if npos >= 19 else ("failed" if pos >= 19 else "held")
print(json.dumps({"template_people": len(train), "test_people": len(test), "positive": pos, "null_positive": npos,
                  "median_cosine": round(median(real), 3), "null_median_cosine": round(median(sur), 3),
                  "strongest_pairs": [a + "-" + b for _, a, b in pairs], "verdict": verdict}))
