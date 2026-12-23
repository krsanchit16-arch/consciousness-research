"""ce7dbcc8: unity excess over splice, S081-S109."""
DATA = [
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
cl = [(r, load(p)) for (r, p), x in zip(keep, rows) if x[0] >= .3]
spl = []
for i, (r, Z) in enumerate(cl):
    r2, Z2 = cl[(i + 1) % len(cl)]
    spl.append(top_share(corrected(cohmat(Z[:8] + Z2[8:]), r[:8] + r2[8:])))
R = lambda v: round(v, 3)
q = lambda j, S: [R(median(x[j] for x in S)), R(min(x[j] for x in S)), R(max(x[j] for x in S))]
clean = [x for x in rows if x[0] >= .3]
own = [v[1] for v in nulls if v[0] >= .3]
print(json.dumps({"n": len(rows), "own_median": R(median(own)), "spliced_median": R(median(spl)),
    "own_above_spliced": sum(x > y for x, y in zip(own, spl)),
    "paired_p": round(wilcoxon([x - y for x, y in zip(own, spl)]), 5), "null_shifted_all": R(median(v[2] for v in nulls)),
    "clean_real": [R(v[1]) for v in nulls if v[0] >= .3],
    "clean_shifted": [R(v[2]) for v in nulls if v[0] >= .3], "clean_spliced": [R(v) for v in spl], "signal_share_med_min_max": q(0, rows), "U_raw": q(1, rows),
    "U_noise_ceiling": q(2, rows), "U_corrected": q(3, rows),
    "corrected_over_half": sum(x[3] > .5 for x in rows), "ceiling_over_half": sum(x[2] > .5 for x in rows),
    "n_signal_share_over_0.3": len(clean), "U_corrected_in_those": q(3, clean),
    "corrected_over_half_in_those": sum(x[3] > .5 for x in clean)}))
