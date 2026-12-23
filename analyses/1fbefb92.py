"""Test of 1fbefb92 (critical slowing before layer jumps), Sleep-EDF, 20 sleepers, one night each.
Windows, controls and rule fixed before any recording was opened; later ported to stdlib, still
unopened (1-s Hann DFT power instead of a Butterworth filter, bootstrap instead of t intervals).
Jumps: W->sleep and N2->(W or REM); old state constant 330 s, new state held 60 s.
Signal: log power in 1-s bins, Pz-Oz 8-12 Hz and Fpz-Cz 1-4 Hz.
Indicators: lag-1 autocorrelation and log variance after linear detrending, window [-180,-30] s
minus [-330,-180] s. Control: same statistic in the same state with no change for 300 s after.
Effect = jump minus control per sleeper; mean, 95% CI by sleeper bootstrap.
Primary: alpha at sleep onset, delta at N2 exit. Predicted: both indicators' CIs above 0."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4001E0-PSG.edf", "2b40a18adf76af69a42d6db1f30f31d26b369f6d27ca0050ef30147ef892b131"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4001EC-Hypnogram.edf", "a4cf67694ade1b52a0ddd06d5817fd45d2d3e8bac5302f640f3e9cfbbf12a996"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4011E0-PSG.edf", "9e4c34f3f631275990fd7a2d61a24e998c7b03eb9b37ebe5cd7c8323d8310a15"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4011EH-Hypnogram.edf", "5bbf7b4ed8a95c8d20e4347b08c2ded2ee21e2dac4680dedf629795adc2edc83"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4021E0-PSG.edf", "810adaedf42621e389ca767274045fbafb123bbc5d99bc15ce2c5bacb52e378c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4021EH-Hypnogram.edf", "62b49b26bf08941cb0e974cfeeb0a820bf7dd43fb0c66dd89b4c3a6c0ee45dd8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4031E0-PSG.edf", "ce2314a60dd6e1437f9cd720c2e59c23aabe471e4821f9544593109a9b0715dd"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4031EC-Hypnogram.edf", "7ec3d3c8d8f1a89d48df4cc85be374fbdf70d4b5ec5ec321c03d586dd2cc1617"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4041E0-PSG.edf", "28ae3a51cca93bb1502a2c613b4a84758d09feee042b925a09a7cdce0c1bf4f5"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4041EC-Hypnogram.edf", "da33d90216e031a6b04c9ebaddcdf7abc223f1e61fd5899093815c7aea65e39a"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4051E0-PSG.edf", "e460a9589726f19a1fe544fb79c46f82562229f19696e0c0fb5ffd9f959dab7c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4051EC-Hypnogram.edf", "3551410c52b819efbe6297d333ee729e4f5c7ba11c0cae6d321feee79a39ed43"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4061E0-PSG.edf", "8a1c1d812f3207e006c8f1ae7b7a9d5625a8aaba09869aea42562ac61d1c984a"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4061EC-Hypnogram.edf", "a99705c2b75462acb6d422681526265e476f0b01708eee2e845d0d89b5aa1ae8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4071E0-PSG.edf", "417081e551fb60e3a735059c5df4ee2cf320cb342c563e666cb2b3fde98f64e3"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4071EC-Hypnogram.edf", "f81cfe51fa83a91096e4ba0538168ada9f604e8cb5f9c40849ebdd22c1cfeafd"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4081E0-PSG.edf", "3210ff3851996b1d04fb879765ebb3de6012152fab6fcbb11896c7636068e6dc"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4081EC-Hypnogram.edf", "626b6c685079aa3d185f7af69098b973940733e0cbe9c5d7435495afafdcca2f"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4091E0-PSG.edf", "db5ac16a5438a0ff1e67dbf4c729e3b42ffc131c3e586370c8f8297591960476"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4091EC-Hypnogram.edf", "6200f80f2314fc7aefc05c1c7a745776d2631f20115d818b6dcecae663c590d9"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4101E0-PSG.edf", "90f0cb69b101e60f7ebc1d52216677a5aa420fbd2dce3909eaaca373d921a099"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4101EC-Hypnogram.edf", "1dc87ff1ee449fd66c3254df2073a66c4e1e902ec11143434a82db30eb1622d7"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4111E0-PSG.edf", "6bb1ba9fdf0bfab05aeba98edded640ce65a05d286115ceadb38dd8d4dfae0b8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4111EC-Hypnogram.edf", "da132682072ae2998ef82d3737a3220685e2483b90cf7042ae819cce675cd6d6"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4121E0-PSG.edf", "2453150077736b8f4817bb5c20e58d6160fc6cd9e8e47531982847a71c9be4e0"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4121EC-Hypnogram.edf", "ad90e2e20a9ee3d61e8434f2c2efab49583b31c6ed8350157535a5cb085c88ad"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4131E0-PSG.edf", "443586b0f2c620d073405b938314357eb33ef1a03eb0eca36b6d1861f31d8665"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4131EC-Hypnogram.edf", "d724153bfa0c4267ced28cc975025e5674e13e2ce4e1f751cad6a30e549f9232"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4141E0-PSG.edf", "eb14f483f5675798fdda51954d6914c9442884cda02cebb6af44c96ac3cd12e5"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4141EU-Hypnogram.edf", "1e8dc03d9a2159752db262cc5ef1b3140f147445de969b9820292eb3861e2b32"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4151E0-PSG.edf", "e2d4dda6a1aa7b58394e102e44ba03924f14f4a19bdff1808d96e0d09fd0f74e"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4151EC-Hypnogram.edf", "72e8bf03e6400baac7af5980c340450ebe59a97fca1f5f7ddbe1c94464ddfbf9"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4161E0-PSG.edf", "60a3e257b0dd97893415fa46c79c2ffad63d37445f3b6e0e0b0f67b5e71eeee6"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4161EC-Hypnogram.edf", "407ff5ffa150e618c90ab27dc64e459312b6a05352fd7c39b98cc2d34fc7846f"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4171E0-PSG.edf", "01acc3f69ecf38052eac9bc04b0e8154010e111de707aeda3fd40af6a5267ae8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4171EU-Hypnogram.edf", "648653db6ced819f659c8cb3cbd3952a60cac1705b87209fd033268b6b38b749"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4181E0-PSG.edf", "f98d5e2c97aa99c57adc886445c23d52dc97541f2b2f84efbc08afb86b7adba5"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4181EC-Hypnogram.edf", "9091676b473587c7ec9d35d64464cc0ad3890b6b010418b62aa00d8b6801c5c1"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4191E0-PSG.edf", "b3d8e9d75fa2f54b1aa1dc936b482733e70bdd5b9f0a5809edf57c7ce4c406e2"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4191EP-Hypnogram.edf", "bf48c5ddcb7a7e8eff489f273e9d3ffe38f693af0843b727df962572a47a3e24"),
]
import array, json, math, random, re

N = 100
HANN = [0.5 - 0.5 * math.cos(2 * math.pi * i / N) for i in range(N)]
BASIS = {f: [[h * g(2 * math.pi * f * i / N) for i, h in enumerate(HANN)] for g in (math.cos, math.sin)]
         for f in (1, 2, 3, 4, 8, 9, 10, 11, 12)}
BANDS = (("alpha", "EEG Pz-Oz", (8, 9, 10, 11, 12)), ("delta", "EEG Fpz-Cz", (1, 2, 3, 4)))

def mean(v):
    return sum(v) / len(v)

def read(psg, hyp):
    raw = open("data/" + psg, "rb").read()
    ns, nrec, start = int(raw[252:256]), int(raw[236:244]), int(raw[184:192])
    fld = lambda off, w: [raw[256 + off * ns + i * w:256 + off * ns + (i + 1) * w].decode("latin1").strip()
                          for i in range(ns)]
    lab, spr, secs = fld(0, 16), [int(v) for v in fld(216, 8)], int(float(raw[244:252]))
    rec, sig = 2 * sum(spr), []
    for _, name, _ in BANDS:
        i = lab.index(name)
        assert spr[i] == N * secs
        o, a = start + 2 * sum(spr[:i]), array.array("h")
        for r in range(nrec):
            a.frombytes(raw[o + r * rec:o + r * rec + 2 * spr[i]])
        sig.append(a)
    st = ["?"] * (nrec * secs)
    for a, d, s in re.findall(rb"\+(\d+)\x15(\d+)\x14Sleep stage (.)\x14", open("data/" + hyp, "rb").read()):
        for i in range(int(a), min(int(a) + int(d), len(st))):
            st[i] = s.decode()
    return sig, "".join(st)

def power(sig, freqs, lo, hi):
    out = {}
    for t in range(lo, hi):
        x = list(map(float, sig[t * N:t * N + N]))
        out[t] = math.log(sum(math.sumprod(x, b) ** 2 for f in freqs for b in BASIS[f]) + 1.0)
    return out

def indicators(x):
    n, m = len(x), mean(x)
    c = (n - 1) / 2
    b = sum((i - c) * (v - m) for i, v in enumerate(x)) / (n * (n * n - 1) / 12)
    r = [v - m - b * (i - c) for i, v in enumerate(x)]
    v = math.sumprod(r, r)
    return math.sumprod(r[:-1], r[1:]) / v, math.log(v / n)

def stat(p, t):
    a, b = (indicators([p[i] for i in range(t + u, t + u + 150)]) for u in (-180, -330))
    return a[0] - b[0], a[1] - b[1]

def subject(psg, hyp):
    sig, st = read(psg, hyp)
    sl = [i for i, s in enumerate(st) if s in "1234R"]
    lo, hi = max(sl[0] - 3600, 330), min(sl[-1] + 3600, len(st) - 300)
    P = [power(s, b[2], lo - 330, hi + 60) for s, b in zip(sig, BANDS)]
    res = {}
    for key, pre, post in (("sleep_onset", "W", "1234R"), ("n2_exit", "2", "WR")):
        jumps, ctrl = [], []
        for t in range(lo // 30 * 30 + 30, hi, 30):
            if st[t - 330:t] != pre * 330:
                continue
            if all(s in post for s in st[t:t + 60]):
                jumps.append(t)
            elif st[t:t + 300] == pre * 300:
                ctrl.append(t)
        if jumps and len(ctrl) >= 3:
            row = []
            for p in P:
                J, C = [stat(p, t) for t in jumps], [stat(p, t) for t in ctrl]
                row.append([mean([j[k] for j in J]) - mean([c[k] for c in C]) for k in (0, 1)] + [mean(
                    [mean([p[i] for i in range(t + 30, t + 60)]) - mean([p[i] for i in range(t - 60, t - 30)])
                     for t in jumps])])
            res[key] = (len(jumps), len(ctrl), row)
    return res

rng = random.Random(0)
def ci(v):
    b = sorted(mean([v[rng.randrange(len(v))] for _ in v]) for _ in range(4000))
    return [round(x, 4) for x in (mean(v), b[99], b[3899])]

names = [u.split("/")[-1] for u, _ in DATA]
R = [subject(names[i], names[i + 1]) for i in range(0, len(names), 2)]
out = {"recordings": len(R)}
for key in ("sleep_onset", "n2_exit"):
    r = [q[key] for q in R if key in q]
    out[key] = {"sleepers": len(r), "jumps": sum(q[0] for q in r), "controls": sum(q[1] for q in r)}
    for i, b in enumerate(BANDS):
        for k, lab in enumerate(("dAC1", "dlogvar", "level_shift")):
            out[key][b[0] + "_" + lab] = ci([q[2][i][k] for q in r])
print(json.dumps(out))
