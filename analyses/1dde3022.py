"""1dde3022: does the delay-free 8-13 Hz asymmetry keep its direction from eyes open (R01) to closed (R02)?
S041-S080. Every cosine compares two half-runs, so noise is alike within and between runs.
within = mean of the two runs' odd-even cosines; between = mean of the four cross-run cosines.
Rule: void if median within < .3; failed (frozen current) if median between < half median within."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S041/S041R01.edf", "5fec76892825c885cb231c16424e497fa7b0bc5d255f15117c2f896da85a27bb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S041/S041R02.edf", "3c67750762b3ccdc5d76f81e13bd10b996a7d7f6b7a3de4f16985a21484d08d0"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S042/S042R01.edf", "34f1adbcb0155953eb68874d9a23cc1a8d7ce57a507bc6ceea9189b410d38439"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S042/S042R02.edf", "34bdf9da7d2a4845db721022179717d6ab5b9e7acb47e2c8f96be20a4c6fc30f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S043/S043R01.edf", "49151f1f618da69d7de8bea138e21c0d1f7f9833bdc8b23a9a98c95dbf0120db"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S043/S043R02.edf", "51f6d82c5ce4c53a4bc5477d3fa8decd78cc6e3656209b8324df9be0030f27b2"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S044/S044R01.edf", "ca0199eeca73ce7b30843e2a06baacca5cfcdc4750cd01a1e237af6feec5dccf"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S044/S044R02.edf", "52dd4f7c19b57e0f61aef7db45993dd60678657045b7541e390defb5602724f4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S045/S045R01.edf", "99ed18a81e6d86970dcef27b3bf1ad6d4adf01477b4560aa5e198673de2992bf"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S045/S045R02.edf", "91c60dc17ea3b0c8a636b727f5d2caa9d84d6813bbc2a63b40a80d6186e8b75a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S046/S046R01.edf", "49b18f6779e3fdb549c80551379d76ab5fa7f9faa429e171bf4cd38f121ae5d7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S046/S046R02.edf", "73f41c42ba32cc7acb2d2312bd33308378310e3a4be74490589b95e91fb64d45"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S047/S047R01.edf", "e9e5061be6fea706fdbf03bbc9d0d8de48476d036553a06ff0117c98b60303c2"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S047/S047R02.edf", "bf7069f688dd19df47c0f9f9b0fcdd6c01fba48a170d5c0dae8551abec383388"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S048/S048R01.edf", "c614f7a42eee90e494006d410917f21c7cc14e04f6cf86e0728437c636286171"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S048/S048R02.edf", "dba6cfa10d8bf65a0ecf681c3d1f7112bfc96e50eaa9c2782a52dc90fb81ef00"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S049/S049R01.edf", "bdfcb91b7c914a621617d59cd6f132c9f3229f64f22084e57904232e84c2eaf9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S049/S049R02.edf", "1a717c22907a799d191aa1e34b4702d5429359f0d10419ae64aa3baf6d4a9241"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S050/S050R01.edf", "8407057efedd6e133b5e7b13caba82c90654d2697288d35b27b7fc33aeb4f522"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S050/S050R02.edf", "e4d2e4444e5dd830417f8729a549daba168d49e2f2db6467f44aa75ab9554474"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S051/S051R01.edf", "47fed7512d9d7d87c2f85deae9f5c8e80c9734b44352ade28655e8a27ba0ecca"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S051/S051R02.edf", "e4d456647129cdfb07b277b2c9a2c761d2e6fe92ff273bd6a15456aa5118b4c9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S052/S052R01.edf", "8346bfe5bae53f3a82438211538a6482d4e1c885b5b70953b862a4d30fc0bc26"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S052/S052R02.edf", "2ca319811ed895cb132183e3fdcbae6e493bad2759c806833a234c0e7d65fb7e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S053/S053R01.edf", "72184f7aad1257f85cc97ea9afbe7c6e80b4cc3c202403a1323a648955d2d327"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S053/S053R02.edf", "e9a60f7a8aea15a1093cfbbd58e2f4cedcbd4ca1fab1fdbaf272386cf87b4bbd"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S054/S054R01.edf", "329625cd03103c4162f6de3c409f3664c68481979263f56e50b8dae272e27f7f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S054/S054R02.edf", "55442382a62972894ca7ffcb353b8aa4048043d805da35fff567ad37b47a85e8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S055/S055R01.edf", "38df022c18db1a69e74261fefd85f397b0b55b457384c4c7208ef00f7f6231c6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S055/S055R02.edf", "e872c1d3f02e88cd7c040953e4693c851899a0e3020e85aec1373db26cb1503b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S056/S056R01.edf", "29f8a7a25c02b872dbbf0cb52475ed55b45fd3b5a90e2fc5025691ff389b04b3"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S056/S056R02.edf", "061c293fe7d9d36359e77b59c26693809fdf02a4629fee46e9c857b98aa9ad47"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S057/S057R01.edf", "0b5b499f95a86f7c04d63cef9489f04a81a335eac0c80ec8897eace504c0205a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S057/S057R02.edf", "e38e0435c54470b41f2c2fde3685d58dddaa127e989474eb30955a5d14009969"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S058/S058R01.edf", "6a3d55038d5198b06772b43243f2009436a23c41696e98b57d8d98acd2008df1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S058/S058R02.edf", "1ccaa3ea370002190f9d69c0f799c2e061050388e12ff37acd8d69e09f34d5d8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S059/S059R01.edf", "b8b6001fbd9853ab9cf3cc7dc2c40fe0547fd8904044d4bb5b654a083d6f1584"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S059/S059R02.edf", "0135175166b23559b8ff05f4e3a4fa0ba0fa24a65b411e0bc1e20dfda9d89074"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S060/S060R01.edf", "ae25d2c837966144341798b0bd0cbcba1b0eddd28a6b31502f813a41fd6ad1d5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S060/S060R02.edf", "597c676b123c5e834048a91035349ce2f72116eef1b80c64602587def6354ad5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S061/S061R01.edf", "b0728cf10eb1885b0d5cbb9fadc43dc1625dcd892b043f05f7a55a375ad1a3eb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S061/S061R02.edf", "e6c090a982e016f10248e16123afd230f8725c5a8bfd56774cb659e94efc3783"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S062/S062R01.edf", "3a2d4ed688479495bf9312be25dcd3ffbf393ba786f185700b611e9b95dbd4ef"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S062/S062R02.edf", "5ce5b78bebf8a5e7cb5ed88064f0ef25f3c7cea58ffbf791453d5aa2fbdad831"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S063/S063R01.edf", "19e89fec35b5227c3ddd5a031668a7311264610cde156def93771adc15685af6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S063/S063R02.edf", "5611a5b628d656e04f3c11c64c3d9da543098757ccff5ee6b41b8b069c3aa682"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S064/S064R01.edf", "e208a4c403cb3597ee704d7b59918e86faf195fdaa28587b84efc86708109219"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S064/S064R02.edf", "ba4aac54d62892710166b5038da3485a1158d1e03cca99fa9710922623a35bd6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S065/S065R01.edf", "2f6d0594f0207077831c620c299d84ad49cfa36c12af43a32bdbc129f0d9d703"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S065/S065R02.edf", "8b33a98df8b418688cc3e5fdcc931c78fc616f6a2f82bf3c166455715b3a9ed1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S066/S066R01.edf", "6511edb550c0b24d34f0fdd8ce50bd61202130524099c1e087aa92e258bdacb9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S066/S066R02.edf", "6ac66d3775bf65c163f944648a5a608248071ae401b45acfa7adca1fe98bd23e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S067/S067R01.edf", "7a869d87fe690e94b63ae466a2f8a888d8baf3a028c1be35b6d7fc2b80cb5eb9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S067/S067R02.edf", "814eb9ee675c39178536aec7223f88869ce3dc0a02592fc422995bf8c9a8f192"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S068/S068R01.edf", "7f528d62c8d4b342ff2f958ec6571d425f7d3926f0832ece121fa162efccab1c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S068/S068R02.edf", "b8207c54c2f123032ba589c1d69ebe39503cbd4f539e96935da842fdf9dcfd4d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S069/S069R01.edf", "8da5f1695c8c03bcc530dc1478ff74749380d579a5ca84d6232e1df1815071f4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S069/S069R02.edf", "10456a512b499a18be5cd9d8e6835ad45ab8666db79e25470b7785b062e43e85"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S070/S070R01.edf", "5dbb88fd5e39ce0aae257321765c2b9fd67ee9248993c55fdcccf79605442f23"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S070/S070R02.edf", "26e7f3e389e357fe2070157a1d4fa0f504cb8e9cefbfcbb2f1cc5997e71a0e7c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S071/S071R01.edf", "55ee9a28e1496f5b730ccbeaf859063b2dcc9f11039905e6fbe04fd7fbeb38d2"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S071/S071R02.edf", "d2ba66c8ec637b4fc6304b0562cbce0874ed0faea3464a72221840390717d7d6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S072/S072R01.edf", "7742f6c605fd73b04ca4ddb7dbc1db4a11cae8497107d3720cae64bcf1fa32a3"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S072/S072R02.edf", "4d9044d0e5c9c0d71becc31e5f5c1eb5739303905c4523566bf63de7497ff5a4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S073/S073R01.edf", "be8473cb11d653152f32965bfc62691bae4b3df7fbc1e193840667f5912cfb73"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S073/S073R02.edf", "843e65b4b436dbd13649e680c90c807d033bb15de8e80e167dcec74335c5db60"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S074/S074R01.edf", "5a9fed173c09eb34df7bfb6e79d6c15b616f2cf95c65bbed6b7b392acfa2ac3a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S074/S074R02.edf", "0135aacd143f05dcde96a748fb925d60823187e0b4a910051d81c91a85b72bed"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S075/S075R01.edf", "79c65d9990c6606d45d9c3be18ae7226cc97e4757955fd8675f313ff8f91b238"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S075/S075R02.edf", "712ea0f0fd69d3b108cde439012068e81b4cae645d170a93d52c1ead4dd45877"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S076/S076R01.edf", "86659701591d9e676b453556fd006a7501530d9f328050f2860060150b9ee75b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S076/S076R02.edf", "092bbc018ef8bbfe21ff2ebf10e9587c00a1836a922c391e632b829e38aef05a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S077/S077R01.edf", "1eed03d32fc8cc2cb57cf28fec4b380d56ce3bef548ad82b045d43d7f0ac82b1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S077/S077R02.edf", "164a6d74ebbd56ec2f8a4cc182ff49b6e41b01796d76ee0d3f245e03a6d4675f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S078/S078R01.edf", "42899f0af33e3bc857c963066f250f261d4e76d73c0c7700d223b09d13ad495c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S078/S078R02.edf", "3201f4cdd5585a66c882504f15b3427187c78effd66d16976e178ec396abd878"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S079/S079R01.edf", "5dbffbbbeb71b073533cd280510875199ac7b00e5c6225f95c1b88dcf2fbed1a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S079/S079R02.edf", "1a43e3f707804eaeec05bda7513e811ada8701131b93650de93131e2e1befb88"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S080/S080R01.edf", "e02ada53d55ff4abf99928b1a5da1773023170f345d2c223a3a73b0362683d62"),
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
    """Antisymmetric lagged covariance, channel delays removed, for odd and even 2 s blocks."""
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
    return R

def undelay(A, S, n):
    """Residual of A after the least-squares fit A_ij = S_ij (d_i - d_j)."""
    G = [[0.0 if i == j else S[i * n + j] ** 2 for j in range(n)] for i in range(n)]
    rhs = [dot(S[i * n:i * n + n], A[i * n:i * n + n]) for i in range(n)]
    d = [0.0] * n
    for _ in range(1000):
        for i in range(n):
            d[i] = (rhs[i] + dot(G[i], d)) / sum(G[i])
    return [A[i * n + j] - S[i * n + j] * (d[i] - d[j]) for i in range(n) for j in range(n)]

def cos(a, b):
    return dot(a, b) / math.sqrt(dot(a, a) * dot(b, b))
runs = {}
for u, _ in DATA:
    f = os.path.basename(u)
    x, fs = load("data/" + f)
    runs.setdefault(f[:4], {})[f[5:7]] = stat(band(x, fs), fs)
P = list(runs.values())
wo, wc = [cos(*p["01"]) for p in P], [cos(*p["02"]) for p in P]
within = [(a + b) / 2 for a, b in zip(wo, wc)]
between = [sum(cos(a, b) for a in p["01"] for b in p["02"]) / 4 for p in P]
n = len(P)
other = [sum(cos(a, b) for a in P[i]["01"] for b in P[(i + 1) % n]["02"]) / 4 for i in range(n)]
rng = random.Random(0)
def ratio(ix):
    return median(between[i] for i in ix) / median(within[i] for i in ix)
boot = sorted(ratio([rng.randrange(n) for _ in range(n)]) for _ in range(4000))
w, b = median(within), median(between)
verdict = "void" if w < 0.3 else ("failed" if b < w / 2 else "held")
print(json.dumps({"people": n, "within_open": round(median(wo), 3), "within_closed": round(median(wc), 3),
                  "within": round(w, 3), "between": round(b, 3), "ratio": round(b / w, 2),
                  "ratio_ci": [round(boot[100], 2), round(boot[3899], 2)],
                  "between_positive": sum(v > 0 for v in between),
                  "other_person": round(median(other), 3), "other_person_positive": sum(v > 0 for v in other),
                  "verdict": verdict}))
