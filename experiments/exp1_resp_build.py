# usage: exp1_resp_build.py CLAIM_ID -- OU flag of d69f4374 split by measured breathing rate (Fantasia)
import re, sys


def sub(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)


s = open("analyses/d69f4374.py").read()
s = s[s.index("]\n") + 2:]
s = "# Breathing split: 5-min windows by respiration peak, slow <=.15 Hz vs fast >=.2 Hz, same people.\n" + s
s = sub(s, "w.append([interp(a + s, ts[i:j], hs[i:j]) for s in range(N)])",
        "w.append((a, [interp(a + s, ts[i:j], hs[i:j]) for s in range(N)]))")
s = s[:s.index("def person(name):")] + '''def resp(rec):
    # respiration averaged to 1 Hz; signal 0 of a format 16 (2 signals) or 212 (3 signals) file
    head = open(f"data/{rec}.hea").read().split("\\n")
    nsig, fmt = int(head[0].split()[1]), head[1].split()[1]
    b = open(f"data/{rec}.dat", "rb").read()
    if fmt == "16":
        a = array("h")
        a.frombytes(b[:len(b) // 2 * 2])
        x, fs = a[::nsig], 250
    else:                                    # 2 frames = 3 * nsig bytes; keep even frames, 125 Hz
        assert fmt == "212"
        x = [(p | (q & 15) << 8) for p, q in zip(b[::3 * nsig], b[1::3 * nsig])]
        x, fs = [v - 4096 if v > 2047 else v for v in x], 125
    return [sum(x[i:i + fs]) / fs for i in range(0, len(x) - fs + 1, fs)]


def breath(y):
    # breathing rate: strongest rhythm .05-.45 Hz after linear detrending; None unless the peak
    # (+-2 bins, .007 Hz) holds 30% of the band's power
    m, u = sum(y) / N, [i - (N - 1) / 2 for i in range(N)]
    b = sumprod(u, y) / sumprod(u, u)
    y = [v - m - b * i for v, i in zip(y, u)]
    P = [sumprod(y, c) ** 2 + sumprod(y, s) ** 2 for f, c, s in FREQ[6:]]
    k = P.index(max(P))
    return FREQ[6 + k][0] if sum(P[max(0, k - 2):k + 3]) >= 0.3 * sum(P) > 0 else None


def person(rec):
    x, out = resp(rec), []
    for a, w in windows(rec + ".ecg"):
        y = x[int(a):int(a) + N]
        f = breath(y) if len(y) == N else None
        tau, mn = tau_min(w)
        g = min(range(49), key=lambda i: abs(CAL[i] - tau))
        out.append((f, (1 + bisect_right(MINS[g], mn)) / (NS + 1) < 0.05))
    return out


recs = sorted(u.rsplit("/", 1)[1][:-4] for u, _ in DATA if u.endswith(".dat"))
R = get_context("fork").Pool(4).map(person, recs, 1)
slow = [[f for b, f in r if b and b <= 0.15] for r in R]
fast = [[f for b, f in r if b and b >= 0.2] for r in R]
both = [(sum(s) / len(s), sum(f) / len(f)) for s, f in zip(slow, fast) if s and f]
d = [s - f for s, f in both]
hits = sum(sum(v * rng.choice((1, -1)) for v in d) >= sum(d) - 1e-12 for _ in range(10000))
pv = (1 + hits) / 10001
ms = sum(s for s, _ in both) / max(1, len(both))
bs = sorted(sum(rng.choices(d, k=len(d))) / len(d) for _ in range(4000)) if d else [0] * 4000
rates = [b for r in R for b, _ in r if b]
very = [f for r in R for b, f in r if b and b <= 0.1]
print(json.dumps({"people": len(R), "people_both": len(both), "slow_share": round(ms, 3),
    "fast_share": round(sum(f for _, f in both) / max(1, len(both)), 3),
    "diff_ci": [round(bs[100], 3), round(bs[3899], 3)], "p_one_sided": round(pv, 4),
    "slow_windows": sum(map(len, slow)), "slow_flagged": sum(map(sum, slow)),
    "fast_windows": sum(map(len, fast)), "fast_flagged": sum(map(sum, fast)),
    "below_0.1_windows": len(very), "below_0.1_flagged": sum(very),
    "unclassified": sum(b is None for r in R for b, _ in r), "median_hz": round(median(rates), 3),
    "verdict": "void" if len(both) < 8 else "held" if ms >= 0.3 and pv < 0.05 else "failed"}))
'''
s = sub(s, "import json, random\n", "import json, random\nfrom array import array\n")
rows = "".join(f'    ("https://physionet-open.s3.amazonaws.com/fantasia/1.0.0/{p}", "{h}"),\n'
               for p, h in sorted(l.split()[::-1] for l in open("sources/data/fantasia_sums.txt"))
               if re.fullmatch(r"f[12][yo]\d\d\.(ecg|dat|hea)", p))
print(rows.count("\n"), "files")
open(f"analyses/{sys.argv[1]}.py", "w").write("DATA = [\n" + rows + "]\n" + s)
open(f"analyses/{sys.argv[1]}.json", "w").write('{"placeholder": "not run yet", "verdict": "void"}')
