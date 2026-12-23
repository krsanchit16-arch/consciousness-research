"""Test of 862ef3dc: held-out repeat of 1fbefb92's N2-exit test. Sleep-EDF SC420-SC451, night 1,
delta (1-4 Hz) only; windows, controls and estimators as in 1fbefb92.py. Rule set before opening:
no slowing if dAC1's 95% CI upper end < .05 and early-window AC1 >= .2; slowing if the CIs for
dAC1 and dlogvar are both above 0; else undecided."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4201E0-PSG.edf", "3ba17c53120b655bfa977f315a1d169d1f19df4af72aa3d7c0d73811fc7820eb"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4201EC-Hypnogram.edf", "c277cc95d8808860c79a62116f28b9f2e1ee381bac8ba268b94495069c7a8872"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4211E0-PSG.edf", "f854dbcd3d3b2aeed57f41b5eedd75d559e29b0cde7155e71bf4e72eeb24d7e6"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4211EC-Hypnogram.edf", "034e06a4c45a0ba095cf3a624f5ef8360cdcfd03ac23717d60881ea47895b056"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4221E0-PSG.edf", "156f2107d2830c63fb7820096e7d94fcbbac244e6a02dcc5d864fcba22818c81"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4221EJ-Hypnogram.edf", "4c256956fa213913f3803dd7e482094d72360ee0714678c7dcd1de75f69d8e03"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4231E0-PSG.edf", "d247ea53f0200a8b9ad4d72952f0fed51b512fda11e7e7568ca2be292e0f85fd"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4231EJ-Hypnogram.edf", "479e24b8749df0a747183cda96e56370a40fe1f380a67595628544fc674ef412"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4241E0-PSG.edf", "d9f4aee0a6abe72281f327d5e991063d5fc92def892d15de0f0898c5c8583975"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4241EC-Hypnogram.edf", "40644006bbf529f16a9e286143e4c9632b30ba9f628ec077258770a326088add"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4251E0-PSG.edf", "536ce5f12d3fc73cd48ed33f54def520791eab15b6b28d0ef8c0a05c4106d284"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4251EP-Hypnogram.edf", "308f75fba5581b1434ff708bbe22cb46fdeb5557df25c0ede6cfdeeaca0c0f67"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4261F0-PSG.edf", "fa14d2798e3b8472af2844209cbb5b55f02abfdc8704cbc3a7225b34e114a5c8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4261FM-Hypnogram.edf", "604ee67028077746feef88f577e728d6d3405d43bb5a69fdc945538b657130cb"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4271F0-PSG.edf", "d00acba983684b66f95a63425e98009552abb3e995add80caaef4a81d86c2db5"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4271FC-Hypnogram.edf", "8ad9c72d51e7f822ed82db9369021b3383e509e62a49d71bed89aabb4340114c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4281G0-PSG.edf", "b75d635c28e0adce938cfe99e633a3eabbff161bf61bef4953dcffca289c71c7"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4281GC-Hypnogram.edf", "789bf9dfbda72b11e8c5fc783191e15a2f55531f72f07d07b9af2dd045dc96d4"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4291G0-PSG.edf", "dbb7968f148cc21a6c405c7b93036250ec0395d0258b253aa08f391a64565195"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4291GA-Hypnogram.edf", "2a5f69739e7accdfaafa3e38bc24d5986dcba171e6ba7f071c68081c9defbc30"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4301E0-PSG.edf", "1fee615ba81df131a3059f18d4fd0ef49031b193b41e4be1e70432077d7be5bf"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4301EC-Hypnogram.edf", "b1789461f7c6bca865bbdec1a874dae163d1182067cf237afa1eecb62d5ea100"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4311E0-PSG.edf", "e412c43fbe7676b20bd327f6cdf01321dc98b70baa6ef3986889c37cb611d9fc"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4311EC-Hypnogram.edf", "fe96aadc484c21d21ace19e986044ba3c1b1582dcabfff817da86cea2a4ae2a2"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4321E0-PSG.edf", "a7ab1c3dae7336bd58bbf6cb256114b994d7d2898c828dafa72d982b33755741"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4321EC-Hypnogram.edf", "2e7300fcbc243ff52e928e8f997c298fc79fdc55068fc46ffdbbfce93a152f39"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4331F0-PSG.edf", "1792d8b8307edbb914c4302386a9bbe4e63129f7ea7761bfeba604a98b32a89d"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4331FV-Hypnogram.edf", "a40cd38398a5ec6910ac8b9afc58aa3e7bcccf70177aef28acbc1a2cb84bf876"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4341F0-PSG.edf", "6f2459accb3a9eaeccab516cee01bb6aa8694e31c291f635338a7f802d6ec84c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4341FA-Hypnogram.edf", "4bf6e9f91d75658a9dbf83781a0eaa1a19d3051dcbb5568e4a740d73b8eb6533"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4351F0-PSG.edf", "81acdd7907f718845841bee1f9eb01c39f776a01f9a2c530f4164e0ae0e5cb62"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4351FA-Hypnogram.edf", "eae32c74c37ff618804900ed26f3c7e995a6d82c6eb84b9e0841f0575093a745"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4371F0-PSG.edf", "997a20f50ee88646fe228ae85d0a0f0ce4f336f07fd65c13ba6d78e9b0c39638"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4371FA-Hypnogram.edf", "83ea9ff27415b36f183dd4492b6016696d6935081a786ad2b602397387b51f79"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4381F0-PSG.edf", "e34a980d8958ffe35da41ebe91d924ff7d7bb1be81f2bce761b20d43634967a2"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4381FC-Hypnogram.edf", "2f737acfb507c8e96d2acd5f41fcaa318366829351fbd494f5ffe6120e3e80d8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4401E0-PSG.edf", "8d82444a5dbcfe71d9854f3e06d5bf9961166cba9b48462985068cd3ccd08439"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4401EC-Hypnogram.edf", "b70a4f7573292282d06daecde23b1cff25766c8ca89ebac913ed30291191a96c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4411E0-PSG.edf", "32d570e82f81c0e532cd29145b03acae41affbb8df6c543acf962b72e2848401"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4411EJ-Hypnogram.edf", "073b005bf8f0804ae52f60b394dd68b00426de8acbc23c6557e236d50edc60f2"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4421E0-PSG.edf", "5e7f23a1df290ec85f251fd2097135aa371dc7ed3d6d073ecd1442bb88d70e05"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4421EA-Hypnogram.edf", "77c74118334a1d4a2a6b1be55df611bc16b2721f0c26949331fe5f427787c0ab"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4431E0-PSG.edf", "6e9a0836272497616237ae34d7cb70a87bec678b8b774cd065e356c1c1b4a966"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4431EM-Hypnogram.edf", "633f97f810e0ca9a6a0e9220eb3d569c5ff5c86152cfd120c6e1d58f46a1a909"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4441E0-PSG.edf", "2e4629ee9fc70bf89fedde88805e9a33506bfe5f800b2e3e2dbf8c8b63237c9f"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4441EC-Hypnogram.edf", "53d89034a0b51533ffc0a25096dc17715668fad41d6ea117510f0e54e4de8516"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4451F0-PSG.edf", "aded35d3395744de786b4ea4f0c92bd4de03cd96ca7741135930f456824e5a59"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4451FY-Hypnogram.edf", "77872d764b530cdd2c5f320cee24cf00fc9c2e5c7420838038552c8b8ecf0d14"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4461F0-PSG.edf", "2a0012026066f9287436df7c06d10aa6c76d3e0868497a011457f4ef3a3f2ae8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4461FA-Hypnogram.edf", "49d38ed04c2d92c6eaafde5e1a37ab18ae73f865e6913d16f51327cc52b0e151"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4471F0-PSG.edf", "1216e1fd8c312048e73bc3c3fb1338d56e99a4aeb121875d606c85db7d4e4838"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4471FA-Hypnogram.edf", "8acd569ce8c34d0977b05265136262a92789ca10b3005dc6af072711075e6614"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4481F0-PSG.edf", "7a56e00c22bebe0ecf61dd8f953ecf3ec083e7e8f424a664f6ddf89f308a480c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4481FV-Hypnogram.edf", "456ce586de5540d28628dd0dff223ece2bfb3b37ff3e267e588e47bcaf3745d1"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4491G0-PSG.edf", "664f8984ee11f1cbe7ae5831d83c93892061903a8914a14e9727fcca968abad5"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4491GJ-Hypnogram.edf", "3344a2b845b3cbf57bc7f52fd825ee19dbac12e1577f84b0f3d612e4b033b904"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4501E0-PSG.edf", "f190968b451b22d71124c4389062b67ebb2382d11dbe7b71f6d4bd42a3859dec"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4501EW-Hypnogram.edf", "abf9ef0f7c6d4f7af3fbfdb2c80a97e8554e795194679565b9ed1fc988d01f1c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4511E0-PSG.edf", "9244438e63c66ec19885336e76570fa272e09582849662d4541226950e5ec12b"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4511EJ-Hypnogram.edf", "ff5cabb5347dce8c0706b701e6db5505512791b0da6d2dd18c076f87fb6eadf6"),
]
import array, json, math, random, re

N = 100
HANN = [0.5 - 0.5 * math.cos(2 * math.pi * i / N) for i in range(N)]
BASIS = {f: [[h * g(2 * math.pi * f * i / N) for i, h in enumerate(HANN)] for g in (math.cos, math.sin)]
         for f in (1, 2, 3, 4, 8, 9, 10, 11, 12)}
BANDS = (("delta", "EEG Fpz-Cz", (1, 2, 3, 4)),)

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
    EARLY.append(b[0])
    return a[0] - b[0], a[1] - b[1]

def subject(psg, hyp):
    sig, st = read(psg, hyp)
    sl = [i for i, s in enumerate(st) if s in "1234R"]
    lo, hi = max(sl[0] - 3600, 330), min(sl[-1] + 3600, len(st) - 300)
    P = [power(s, b[2], lo - 330, hi + 60) for s, b in zip(sig, BANDS)]
    res = {}
    for key, pre, post in (("n2_exit", "2", "WR"),):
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

EARLY = []
rng = random.Random(0)
def ci(v):
    b = sorted(mean([v[rng.randrange(len(v))] for _ in v]) for _ in range(4000))
    return [round(x, 4) for x in (mean(v), b[99], b[3899])]

names = [u.split("/")[-1] for u, _ in DATA]
R = [subject(names[i], names[i + 1]) for i in range(0, len(names), 2)]
out = {"recordings": len(R)}
for key in ("n2_exit",):
    r = [q[key] for q in R if key in q]
    out[key] = {"sleepers": len(r), "jumps": sum(q[0] for q in r), "controls": sum(q[1] for q in r)}
    for i, b in enumerate(BANDS):
        for k, lab in enumerate(("dAC1", "dlogvar", "level_shift")):
            out[key][b[0] + "_" + lab] = ci([q[2][i][k] for q in r])
out["early_window_AC1"] = round(mean(EARLY), 4)
print(json.dumps(out))
