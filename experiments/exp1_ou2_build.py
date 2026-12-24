# usage: exp1_ou2_build.py CLAIM_ID -- exp1_ou_body.py with Fantasia (awake) controls, surrogates in parallel
import re, sys


def sub(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)


s = open("experiments/exp1_ou_body.py").read()
s = sub(s, "Controls: normal (N), ironman (I).", "Controls: Fantasia, awake, young (y) and old (o).")
s = sub(s, "import json, random\n", "import json, random\nfrom multiprocessing import get_context\n")
s = sub(s, "def ou(tau):", "def ou(tau, rng):")
i, j = s.index("CAL, MINS = [], []"), s.index("FREQ = [")
s = s[:i] + '''def surrogates(i):
    r = random.Random(1000 + i)
    return [tau_min(ou(0.5 * 160 ** (i / 48), r)) for _ in range(NS)]


POOL = get_context("fork").Pool(4)
CAL, MINS = [], []
for r in POOL.map(surrogates, range(49), 1):
    t = median(a for a, _ in r)
    CAL.append(max(t, CAL[-1]) if CAL else t)
    MINS.append(sorted(b for _, b in r))
POOL.close()
''' + s[j:]
s = sub(s, "def windows(name):\n    d = []\n    for line in open(\"data/\" + name):", '''def beats(name):
    # MIT annotation file, 250 Hz: 16-bit words, 6-bit code and 10-bit interval. Codes 1-49 are beats
    # or marks; keep beat codes only. Gives (time, 60/RR).
    b = open("data/" + name, "rb").read()
    w = [b[i] | b[i + 1] << 8 for i in range(0, len(b) - 1, 2)]
    i, t, out = 0, 0, []
    while i < len(w) and w[i]:
        code, v = w[i] >> 10, w[i] & 1023
        i += 1
        if code == 59:                      # SKIP: 32-bit interval, high word first
            t += (w[i] << 16) + w[i + 1]
            i += 2
        elif code == 63:                    # AUX text
            i += (v + 1) // 2
        elif code < 59:
            t += v
            if 1 <= code <= 13:
                out.append(t / 250)
    return [f"{q} {60 / (q - p)}" for p, q in zip(out, out[1:]) if q > p]


def windows(name):
    d = []
    for line in beats(name) if name.endswith(".ecg") else open("data/" + name):''')
i, j = s.index('G = {"med"'), s.index("R = {k:")
s = s[:i] + '''G = {"med": [n for n in names if n.endswith(".med")], "young": [n for n in names if n[2] == "y"],
     "old": [n for n in names if n[2] == "o"]}
''' + s[j:]
s = sub(s, 'R["normal"] + R["ironman"]', 'R["young"]')

med = re.findall(r'"(https?://[^"]+\.med)",\s*"([0-9a-f]{64})"', open("analyses/de55e7db.py").read())
ctl = sorted((p, h) for h, p in (l.split() for l in open("sources/data/fantasia_sums.txt"))
             if re.fullmatch(r"f[12][yo]\d\d\.ecg", p))
print(len(med), len(ctl))
rows = [f'    ("{u}", "{h}"),\n' for u, h in med]
rows += [f'    ("https://physionet-open.s3.amazonaws.com/fantasia/1.0.0/{p}", "{h}"),\n' for p, h in ctl]
open(f"analyses/{sys.argv[1]}.py", "w").write("DATA = [\n" + "".join(rows) + "]\n" + s)
open(f"analyses/{sys.argv[1]}.json", "w").write('{"placeholder": "not run yet"}')
