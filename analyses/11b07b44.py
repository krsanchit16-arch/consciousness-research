"""11b07b44: is leaving NREM memoryless? Sleep-EDF Expanded, night 1 of each cassette sleeper.
Discrete Weibull shape k: 1 = memoryless, >1 = rising hazard (drift), <1 = falling hazard."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4001EC-Hypnogram.edf", "a4cf67694ade1b52a0ddd06d5817fd45d2d3e8bac5302f640f3e9cfbbf12a996"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4011EH-Hypnogram.edf", "5bbf7b4ed8a95c8d20e4347b08c2ded2ee21e2dac4680dedf629795adc2edc83"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4021EH-Hypnogram.edf", "62b49b26bf08941cb0e974cfeeb0a820bf7dd43fb0c66dd89b4c3a6c0ee45dd8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4031EC-Hypnogram.edf", "7ec3d3c8d8f1a89d48df4cc85be374fbdf70d4b5ec5ec321c03d586dd2cc1617"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4041EC-Hypnogram.edf", "da33d90216e031a6b04c9ebaddcdf7abc223f1e61fd5899093815c7aea65e39a"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4051EC-Hypnogram.edf", "3551410c52b819efbe6297d333ee729e4f5c7ba11c0cae6d321feee79a39ed43"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4061EC-Hypnogram.edf", "a99705c2b75462acb6d422681526265e476f0b01708eee2e845d0d89b5aa1ae8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4071EC-Hypnogram.edf", "f81cfe51fa83a91096e4ba0538168ada9f604e8cb5f9c40849ebdd22c1cfeafd"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4081EC-Hypnogram.edf", "626b6c685079aa3d185f7af69098b973940733e0cbe9c5d7435495afafdcca2f"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4091EC-Hypnogram.edf", "6200f80f2314fc7aefc05c1c7a745776d2631f20115d818b6dcecae663c590d9"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4101EC-Hypnogram.edf", "1dc87ff1ee449fd66c3254df2073a66c4e1e902ec11143434a82db30eb1622d7"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4111EC-Hypnogram.edf", "da132682072ae2998ef82d3737a3220685e2483b90cf7042ae819cce675cd6d6"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4121EC-Hypnogram.edf", "ad90e2e20a9ee3d61e8434f2c2efab49583b31c6ed8350157535a5cb085c88ad"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4131EC-Hypnogram.edf", "d724153bfa0c4267ced28cc975025e5674e13e2ce4e1f751cad6a30e549f9232"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4141EU-Hypnogram.edf", "1e8dc03d9a2159752db262cc5ef1b3140f147445de969b9820292eb3861e2b32"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4151EC-Hypnogram.edf", "72e8bf03e6400baac7af5980c340450ebe59a97fca1f5f7ddbe1c94464ddfbf9"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4161EC-Hypnogram.edf", "407ff5ffa150e618c90ab27dc64e459312b6a05352fd7c39b98cc2d34fc7846f"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4171EU-Hypnogram.edf", "648653db6ced819f659c8cb3cbd3952a60cac1705b87209fd033268b6b38b749"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4181EC-Hypnogram.edf", "9091676b473587c7ec9d35d64464cc0ad3890b6b010418b62aa00d8b6801c5c1"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4191EP-Hypnogram.edf", "bf48c5ddcb7a7e8eff489f273e9d3ffe38f693af0843b727df962572a47a3e24"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4201EC-Hypnogram.edf", "c277cc95d8808860c79a62116f28b9f2e1ee381bac8ba268b94495069c7a8872"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4211EC-Hypnogram.edf", "034e06a4c45a0ba095cf3a624f5ef8360cdcfd03ac23717d60881ea47895b056"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4221EJ-Hypnogram.edf", "4c256956fa213913f3803dd7e482094d72360ee0714678c7dcd1de75f69d8e03"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4231EJ-Hypnogram.edf", "479e24b8749df0a747183cda96e56370a40fe1f380a67595628544fc674ef412"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4241EC-Hypnogram.edf", "40644006bbf529f16a9e286143e4c9632b30ba9f628ec077258770a326088add"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4251EP-Hypnogram.edf", "308f75fba5581b1434ff708bbe22cb46fdeb5557df25c0ede6cfdeeaca0c0f67"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4261FM-Hypnogram.edf", "604ee67028077746feef88f577e728d6d3405d43bb5a69fdc945538b657130cb"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4271FC-Hypnogram.edf", "8ad9c72d51e7f822ed82db9369021b3383e509e62a49d71bed89aabb4340114c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4281GC-Hypnogram.edf", "789bf9dfbda72b11e8c5fc783191e15a2f55531f72f07d07b9af2dd045dc96d4"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4291GA-Hypnogram.edf", "2a5f69739e7accdfaafa3e38bc24d5986dcba171e6ba7f071c68081c9defbc30"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4301EC-Hypnogram.edf", "b1789461f7c6bca865bbdec1a874dae163d1182067cf237afa1eecb62d5ea100"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4311EC-Hypnogram.edf", "fe96aadc484c21d21ace19e986044ba3c1b1582dcabfff817da86cea2a4ae2a2"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4321EC-Hypnogram.edf", "2e7300fcbc243ff52e928e8f997c298fc79fdc55068fc46ffdbbfce93a152f39"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4331FV-Hypnogram.edf", "a40cd38398a5ec6910ac8b9afc58aa3e7bcccf70177aef28acbc1a2cb84bf876"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4341FA-Hypnogram.edf", "4bf6e9f91d75658a9dbf83781a0eaa1a19d3051dcbb5568e4a740d73b8eb6533"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4351FA-Hypnogram.edf", "eae32c74c37ff618804900ed26f3c7e995a6d82c6eb84b9e0841f0575093a745"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4371FA-Hypnogram.edf", "83ea9ff27415b36f183dd4492b6016696d6935081a786ad2b602397387b51f79"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4381FC-Hypnogram.edf", "2f737acfb507c8e96d2acd5f41fcaa318366829351fbd494f5ffe6120e3e80d8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4401EC-Hypnogram.edf", "b70a4f7573292282d06daecde23b1cff25766c8ca89ebac913ed30291191a96c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4411EJ-Hypnogram.edf", "073b005bf8f0804ae52f60b394dd68b00426de8acbc23c6557e236d50edc60f2"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4421EA-Hypnogram.edf", "77c74118334a1d4a2a6b1be55df611bc16b2721f0c26949331fe5f427787c0ab"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4431EM-Hypnogram.edf", "633f97f810e0ca9a6a0e9220eb3d569c5ff5c86152cfd120c6e1d58f46a1a909"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4441EC-Hypnogram.edf", "53d89034a0b51533ffc0a25096dc17715668fad41d6ea117510f0e54e4de8516"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4451FY-Hypnogram.edf", "77872d764b530cdd2c5f320cee24cf00fc9c2e5c7420838038552c8b8ecf0d14"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4461FA-Hypnogram.edf", "49d38ed04c2d92c6eaafde5e1a37ab18ae73f865e6913d16f51327cc52b0e151"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4471FA-Hypnogram.edf", "8acd569ce8c34d0977b05265136262a92789ca10b3005dc6af072711075e6614"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4481FV-Hypnogram.edf", "456ce586de5540d28628dd0dff223ece2bfb3b37ff3e267e588e47bcaf3745d1"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4491GJ-Hypnogram.edf", "3344a2b845b3cbf57bc7f52fd825ee19dbac12e1577f84b0f3d612e4b033b904"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4501EW-Hypnogram.edf", "abf9ef0f7c6d4f7af3fbfdb2c80a97e8554e795194679565b9ed1fc988d01f1c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4511EJ-Hypnogram.edf", "ff5cabb5347dce8c0706b701e6db5505512791b0da6d2dd18c076f87fb6eadf6"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4531EM-Hypnogram.edf", "f868878c0f9033513671a72a75aa9e34a2a31c1dfed4f87a4a6e040ca100c35a"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4541FA-Hypnogram.edf", "d91f3686fa7b5e473222117d10471c02e859b4eb8b1f99ee0977e1f7e709b5fe"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4551FC-Hypnogram.edf", "28111a7497214a32e737ae9a7a91198a78c2b56ddc5e6ba50feaa31427e1c761"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4561FJ-Hypnogram.edf", "d8bff828c7e36b2782977ae6604fdaf9e49c49a3a380e23f2bb5470cdd766124"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4571FV-Hypnogram.edf", "65cbc1d2937400b9bd366cb18af4eb3e113d6a0e4a6f78e761a15a92ead21c9e"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4581GM-Hypnogram.edf", "7a49c2fe1c743b15e0b84d9f24ea0e383edd081094214de8cdd945a08b6f8115"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4591GY-Hypnogram.edf", "b12550b005505b2e34d349e1d2954a78eb1fc38b5f560831c77d1d578a693c1b"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4601EC-Hypnogram.edf", "bb77c61a47ac4b4fd5eeeda3bac2d3a7f26c232ce5fd69d885992ad0878d0086"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4611EG-Hypnogram.edf", "8cc2aeb5f093e5a8eaac95ab6c071044aae8e0cd5820b0a1bde0a62f681b847b"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4621EV-Hypnogram.edf", "6a9afd8576d84a0b547c63c0340f8f8953ead1482154126eb4e6498929b8c1c1"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4631EM-Hypnogram.edf", "5444adc5f9c2380fa919730b57fc374df9bfe3328655a69059cb87fefb3b39c8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4641EP-Hypnogram.edf", "fe230dc4ce12328ca520f9930eab0e59ade566a4f6db68e94a2c9f8bd1d5784f"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4651EP-Hypnogram.edf", "b85977a4ba24da596423136168824362cf0e35a389d2c85d74fa88ce15ee7f34"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4661EJ-Hypnogram.edf", "5f39485dc9eaab9d8a67f4a14914e0e44b0f9fab0ccb30c596746f12c1de8666"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4671GJ-Hypnogram.edf", "19b001efa1d72fd21899b05a93170ae3123d7eb90045e6055be70eb4f742de14"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4701EC-Hypnogram.edf", "42fdc61097d8a8600a56b0cf2e50b9cd2aa22e08a8df6e325b05ffef441a8c73"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4711EC-Hypnogram.edf", "3ecb30c82679d16382caa03059cfd99d69e7794a6671e1cf9d6c0764bcf67738"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4721EC-Hypnogram.edf", "08448d6ed3f9254946c4d4c19935c4bc8b4f3d26b3cd58717f401dc55ed6a772"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4731EM-Hypnogram.edf", "6498f19b42300a897ed5255618a07b8a01d31bc24aa59ee3ad72f27ebfdc41bf"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4741EA-Hypnogram.edf", "23178ebef9a0e48bb7109cdb3775b151f998e99ade86ae6f80d14698aa94eeb5"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4751EC-Hypnogram.edf", "0ea8d8af121072c1129a6663b32eac04f6e5ad2c1323c41dd8c6c3b1732462c3"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4761EP-Hypnogram.edf", "54c201f60bb66f27129c698ef23be91c8300e889197498cd6bc4ec2883d19d56"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4771GC-Hypnogram.edf", "89956b672f857399d18cc7153de06a594d6b0765399b9ae953f40cab854e2121"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4801GC-Hypnogram.edf", "795afac28f7ebf1f4dadaf08ffa24c8714e2a7e9281aceacbe2ad8e0152d158d"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4811GG-Hypnogram.edf", "b0f4deaec1bd69c3da0cf486ab73a1eee056fa76125c8f60be3e79d31bf4a680"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4821GC-Hypnogram.edf", "4271e32498aac568e0ab24597d7e70deb84ea58e63c9a46bd792e051becefcd5"),
]

import json, math, os, random, re
from collections import Counter

KS = [0.4 + 0.05 * i for i in range(37)]
LA = [math.log(0.3) + i * math.log(2000) / 44 for i in range(45)]
NMAX = 700

def bouts(path):
    """Completed bouts, in 30 s epochs, between the first and last sleep epoch."""
    raw = open(path, "rb").read()
    raw = raw[int(raw[184:192]):]
    seq = []
    for on, dur, lab in re.findall(rb"\+([\d.]+)\x15([\d.]+)\x14([^\x14\x00]+)\x14", raw):
        s = lab.decode().split()[-1]
        c = {"W": "W", "R": "R", "1": "N", "2": "N", "3": "N", "4": "N"}.get(s, "?")
        if s == "time":  # movement time: keep the previous state
            c = seq[-1] if seq else "?"
        seq += [c] * int(round(float(dur) / 30))
    sl = [i for i, c in enumerate(seq) if c in "NR"]
    runs = []
    for c in seq[sl[0]:sl[-1] + 1]:
        if runs and runs[-1][0] == c:
            runs[-1][1] += 1
        else:
            runs.append([c, 1])
    out = {"N": [], "R": [], "W": []}
    for i, (c, n) in enumerate(runs[:-1]):  # last run is cut by the trim
        if c != "?" and runs[i + 1][0] != "?" and (i == 0 or runs[i - 1][0] != "?"):
            out[c].append(min(n, NMAX))
    return out

def logp(k, la):
    """log P(duration = n), n = 1..NMAX, and cumulative hazard H(n), n = 0..NMAX."""
    a = math.exp(la)
    H = [(n / a) ** k for n in range(NMAX + 1)]
    return [None] + [-H[n - 1] + math.log(-math.expm1(H[n - 1] - H[n]) or 1e-300)
                     for n in range(1, NMAX + 1)], H

TAB = [[logp(k, la) for la in LA] for k in KS]

def peak(y):
    """Max of y on a uniform grid by local parabola: (position, value)."""
    i = max(range(len(y)), key=y.__getitem__)
    if 0 < i < len(y) - 1:
        l, c, r = y[i - 1], y[i], y[i + 1]
        d = l - 2 * c + r
        if d < 0:
            x = 0.5 * (l - r) / d
            return i + x, c - 0.25 * (l - r) * x
    return i, y[i]

def table(d, lo):
    """log-likelihood[k][a] of durations d (all >= lo), left-truncated at lo."""
    h, m = Counter(d), len(d)
    return [[sum(c * lp[n] for n, c in h.items()) + m * H[lo - 1] for lp, H in row] for row in TAB]

def kval(prof):
    return KS[0] + 0.05 * peak(prof)[0]

def k_pooled(Ts):
    return kval([peak([sum(c) for c in zip(*(T[i] for T in Ts))])[1] for i in range(len(KS))])

def k_subject(Ps):  # each sleeper has their own time scale; Ps are profiles over it
    return kval([sum(c) for c in zip(*Ps)])

def profile(T):
    return [peak(r)[1] for r in T]

def pct(v, q):
    v = sorted(v)
    return round(v[int(round(q * (len(v) - 1)))], 2)

def analyse(D, lo, rng):
    D = [[x for x in d if x >= lo] for d in D]
    D = [d for d in D if len(d) >= 3]
    Ts = [table(d, lo) for d in D]
    Ps = [profile(T) for T in Ts]
    bp, bs = [], []
    for _ in range(200):
        i = [rng.randrange(len(D)) for _ in D]
        bp.append(k_pooled([Ts[j] for j in i]))
        bs.append(k_subject([Ps[j] for j in i]))
    null = []
    for _ in range(40):  # memoryless null: same sleepers, same counts, same mean excess
        S = []
        for d in D:
            q = 1 - 1 / (sum(d) / len(d) - lo + 1)
            S.append(profile(table([min(NMAX, lo + (int(math.log(1 - rng.random()) / math.log(q))
                                                    if q > 0 else 0)) for _ in d], lo)))
        null.append(k_subject(S))
    x = sorted(v - lo + 1 for d in D for v in d)
    m = sum(x) / len(x)
    return {"sleepers": len(D), "bouts": len(x), "median_min": (x[len(x) // 2] + lo - 1) / 2,
            "cv": round(math.sqrt(sum((v - m) ** 2 for v in x) / len(x)) / m, 2),
            "k_pooled": round(k_pooled(Ts), 2), "k_pooled_ci": [pct(bp, .025), pct(bp, .975)],
            "k_subject": round(k_subject(Ps), 2), "k_subject_ci": [pct(bs, .025), pct(bs, .975)],
            "k_subject_if_memoryless": [pct(null, 0), pct(null, 1)]}

def hazard(D):
    """Exits per minute at risk, in duration bins (minutes)."""
    x = [v for d in D for v in d]
    out = {}
    for a, b in ((0, 2), (2, 5), (5, 15), (15, 30), (30, 60), (60, 120)):
        risk = sum(min(max(v - 2 * a, 0), 2 * (b - a)) for v in x) / 2
        out["%d-%d" % (a, b)] = round(sum(2 * a < v <= 2 * b for v in x) / risk, 3) if risk else None
    return out

rng = random.Random(0)
B = [bouts("data/" + os.path.basename(u)) for u, _ in DATA]
N, R, W = ([b[c] for b in B] for c in "NRW")
print(json.dumps({"NREM": analyse(N, 1, rng), "NREM_ge5min": analyse(N, 10, rng),
                  "REM": analyse(R, 1, rng), "WAKE": analyse(W, 1, rng),
                  "exit_per_min_NREM": hazard(N), "exit_per_min_REM": hazard(R),
                  "exit_per_min_WAKE": hazard(W)}))
