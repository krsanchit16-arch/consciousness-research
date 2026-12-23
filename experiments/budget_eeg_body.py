"""Is alpha power a conserved budget trial to trial? Stdlib only (numpy absent here).
Criterion set in 7e409590 before any run: V=var(L+R)/(var L+var R), 0 conserved, 1 independent, 2 gain."""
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


def norm(rows):                                                 # each column to mean 1
    m = [fmean(c) for c in zip(*rows)]
    return [[v / q for v, q in zip(r, m)] for r in rows]


def V(rows):
    return variance([sum(r) for r in rows]) / sum(variance(c) for c in zip(*rows))


def corr(a, b):
    ma, mb = fmean(a), fmean(b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(
        sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))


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


def subject(files, rng):
    pw, hd, real, shuf = [], [], [], [[] for _ in range(100)]
    for fn in files:
        X, ann, fs = read_edf(fn)
        run, bins = [], []
        for t, k in ann:
            i0, m = int((t + .5) * fs), int(3 * fs)             # 3 s inside the imagery period
            if k == "T0" or i0 + m > len(X["C3"]):
                continue
            Z = {c: coefs(x[i0:i0 + m], basis(m, fs)) for c, x in X.items()}
            nb = len(Z["C3"])
            run.append([fmean(abs(Z[c][j] - sum(Z[q][j] for q in NB[c]) / 4) ** 2 for j in range(nb))
                        for c in NB])
            hd.append(k)
            # average-referenced head total, every 2nd bin (Hann leakage between them is small)
            tot = []
            for j in range(0, nb, 2):
                avg = sum(z[j] for z in Z.values()) / len(Z)
                tot.append(sum(abs(z[j] - avg) ** 2 for z in Z.values()))
            bins.append(tot)
        pw += norm(run)
        g = fmean(sum(r) for r in bins)
        real += [sum(r) / g for r in bins]
        cols = [list(c) for c in zip(*bins)]
        for s in shuf:                                          # break co-fluctuation across frequency only
            for c in cols:
                rng.shuffle(c)
            s += [sum(r) / g for r in zip(*cols)]
    li = [math.log(r[0] / r[1]) for r in pw]
    keep = [r[:2] for r in pw if max(r[:2]) < 5]
    side = {h: fmean(v for v, q in zip(li, hd) if q == h) for h in ("T1", "T2")}
    return dict(n=len(hd), V=V([r[:2] for r in pw]), Vc=V(keep), Vp=V([r[2:] for r in pw]),
                r=corr([math.log(r[0]) for r in pw], [math.log(r[1]) for r in pw]),
                cv=math.sqrt(variance(real)), ex=variance(real) / fmean(variance(s) for s in shuf),
                li=side["T1"] - side["T2"])                     # contralateral drop makes this > 0


def main():
    rng = random.Random(0)
    subs = sorted({Path(u).name[:4] for u, _ in DATA})
    R = [subject([f"data/{s}R{r}.edf" for r in ("04", "08", "12")], rng) for s in subs]
    g = lambda k: [r[k] for r in R]
    med = lambda k: round(median(g(k)), 4)
    q = quantiles(g("V"))
    print(json.dumps(dict(
        n_subjects=len(R), n_trials=sum(g("n")),
        V_C3C4_median=med("V"), V_C3C4_q1=round(q[0], 4), V_C3C4_q3=round(q[2], 4),
        V_C3C4_subjects_ge1=sum(v >= 1 for v in g("V")),
        V_C3C4_p_vs1=round(wilcoxon([v - 1 for v in g("V")]), 6),
        V_C3C4_no_bursts_median=med("Vc"), V_P3P4_median=med("Vp"), r_logC3_logC4_median=med("r"),
        head_total_cv_median=med("cv"), head_total_var_over_shuffle_median=med("ex"),
        head_total_subjects_over1=sum(v > 1 for v in g("ex")),
        head_total_p_vs1=round(wilcoxon([math.log(v) for v in g("ex")]), 6),
        laterality_T1_minus_T2_median=med("li"),
        laterality_subjects_positive=sum(v > 0 for v in g("li")),
        laterality_p=round(wilcoxon(g("li")), 6))))


if __name__ == "__main__":
    main()
