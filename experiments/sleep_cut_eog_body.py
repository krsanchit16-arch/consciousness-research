"""Does dependence across a front-back cut fall in deep sleep? Fpz-Cz vs Pz-Oz, stdlib only.
Lagged coherence (Pascual-Marqui): Im(S)^2 / (Sxx Syy - Re(S)^2), blind to zero-lag leakage."""
import json, math
from array import array
from pathlib import Path
from statistics import fmean, median

FS, WIN, NEP = 100, 400, 20                                     # Hz, 4 s windows, epochs per stage
STAGE = {"W": "W", "1": "N1", "2": "N2", "3": "N3", "4": "N3", "R": "REM"}
USE = ("W", "N2", "N3", "REM")
BANDS = {"alpha": (8, 10.75), "sigma": (11, 16), "beta": (17, 30)}
HANN = [.5 - .5 * math.cos(2 * math.pi * i / WIN) for i in range(WIN)]
BINS = range(4, 121)                                            # 1 to 30 Hz in .25 Hz steps
COS = {k: [HANN[i] * math.cos(2 * math.pi * k * i / WIN) for i in range(WIN)] for k in BINS}
SIN = {k: [HANN[i] * math.sin(2 * math.pi * k * i / WIN) for i in range(WIN)] for k in BINS}


def header(b):
    ns = int(b[252:256])
    f, pos = [], 256
    for w in (16, 80, 8, 8, 8, 8, 8, 80, 8):
        f.append([b[pos + i * w:pos + (i + 1) * w].decode("latin1").strip() for i in range(ns)])
        pos += w * ns
    return int(b[184:192]), int(b[236:244]), float(b[244:252]), f[0], [int(x) for x in f[8]]


def hypnogram(path):
    out = []
    for tal in Path(path).read_bytes().split(b"\x00"):
        p = tal.split(b"\x14")
        if len(p) > 1 and p[1].startswith(b"Sleep stage ") and b"\x15" in p[0]:
            on, dur = p[0].split(b"\x15")
            s = STAGE.get(p[1].decode()[-1])
            out += [(float(on) + 30 * i, s) for i in range(int(float(dur)) // 30)]
    return out


def pick(hyp):
    """NEP epochs per stage spread evenly; wake only from 30 min before to 30 min after sleep."""
    sl = [t for t, s in hyp if s in ("N1", "N2", "N3", "REM")]
    out = {}
    for st in USE:
        e = [t for t, s in hyp if s == st and sl[0] - 1800 <= t <= sl[-1] + 1800]
        out[st] = [e[i * len(e) // NEP] for i in range(NEP)] if len(e) >= NEP else None
    return out


def spectra(path, epochs):
    """stage -> per channel -> per bin -> (re list, im list) over windows."""
    b = Path(path).read_bytes()
    h, nrec, dur, lab, n = header(b)
    size, res = 2 * sum(n), {}
    offs = [2 * sum(n[:lab.index(c)]) for c in ("EEG Fpz-Cz", "EEG Pz-Oz", "EOG horizontal")]
    for st, ts in epochs.items():
        res[st] = [{k: ([], []) for k in BINS} for _ in offs]
        for t in ts:
            r = int(t // dur)                                   # 30 s records, 100 Hz
            for ch, o in enumerate(offs):
                x = array("h", b[h + r * size + o:h + r * size + o + 6000])
                for w in range(7):
                    y = [float(v) for v in x[w * WIN:(w + 1) * WIN]]
                    for k in BINS:
                        res[st][ch][k][0].append(math.sumprod(y, COS[k]))
                        res[st][ch][k][1].append(math.sumprod(y, SIN[k]))
    return res


def lagged(X, Y):                                               # per bin
    out = {}
    for k in BINS:
        (a, b), (c, d) = X[k], Y[k]
        sx, sy = math.sumprod(a, a) + math.sumprod(b, b), math.sumprod(c, c) + math.sumprod(d, d)
        re, im = math.sumprod(a, c) + math.sumprod(b, d), math.sumprod(a, d) - math.sumprod(b, c)
        out[k] = im * im / (sx * sy - re * re)
    return out


def clean(X, E):
    """Regress the EOG coefficient out of the EEG coefficient, per bin, across windows."""
    out = {}
    for k in BINS:
        (a, b), (c, d) = X[k], E[k]
        see = math.sumprod(c, c) + math.sumprod(d, d)
        gr = (math.sumprod(a, c) + math.sumprod(b, d)) / see
        gi = (math.sumprod(b, c) - math.sumprod(a, d)) / see
        out[k] = ([x - gr * u + gi * v for x, u, v in zip(a, c, d)],
                  [y - gr * v - gi * u for y, u, v in zip(b, c, d)])
    return out


def fastpower(X):
    return sum(math.sumprod(a, a) + math.sumprod(b, b) for k, (a, b) in X.items() if k >= 32)


def band(L, lo, hi):
    return fmean(v for k, v in L.items() if lo <= k / 4 <= hi)


def entropy(X):                                                 # normalised spectral entropy
    p = [math.sumprod(a, a) + math.sumprod(b, b) for a, b in X.values()]
    s = sum(p)
    return -sum(v / s * math.log(v / s) for v in p) / math.log(len(p))


def wilcoxon(d):                                                # exact two-sided signed rank
    o = sorted(d, key=abs)
    n = len(o)
    W = sum(i + 1 for i, v in enumerate(o) if v > 0)
    c = [1] + [0] * (n * (n + 1) // 2)
    for r in range(1, n + 1):
        for s in range(len(c) - 1, r - 1, -1):
            c[s] += c[s - r]
    W = min(W, n * (n + 1) // 2 - W)
    return min(1.0, 2 * sum(c[:W + 1]) / 2 ** n)


def main():
    psg = sorted(Path(u).name for u, _ in DATA if "PSG" in u)
    P = []
    for f in psg:
        hyp = [Path(u).name for u, _ in DATA if "Hypno" in u and f[:6] in u][0]
        ep = pick(hypnogram(f"data/{hyp}"))
        if all(ep.values()):
            P.append(spectra(f"data/{f}", ep))
    fp = [{s: [fastpower(c) for c in p[s][:2]] for s in USE} for p in P]
    P = [{s: [clean(p[s][0], p[s][2]), clean(p[s][1], p[s][2])] for s in USE} for p in P]
    n = len(P)
    own = {s: [lagged(p[s][0], p[s][1]) for p in P] for s in USE}
    spl = {s: [lagged(P[i][s][0], P[(i + 1) % n][s][1]) for i in range(n)] for s in USE}
    out = dict(n_sleepers=n, n_excluded_too_few_epochs=len(psg) - n)
    for name, (lo, hi) in BANDS.items():
        ex = {s: [band(a, lo, hi) - band(b, lo, hi) for a, b in zip(own[s], spl[s])] for s in USE}
        for s in USE:
            out[f"{name}_{s}"] = round(median(ex[s]), 5)
        for s in ("W", "REM"):
            d = [a - b for a, b in zip(ex["N3"], ex[s])]
            out[f"{name}_N3_above_{s}"] = sum(v > 0 for v in d)
            out[f"{name}_N3_vs_{s}_p"] = round(wilcoxon(d), 6)
    out["splice_level_all"] = round(median(band(b, 1, 30) for s in USE for b in spl[s]), 5)
    for s in USE:
        out[f"spectral_entropy_{s}"] = round(median(fmean(entropy(c) for c in p[s]) for p in P), 4)
    for i, c in enumerate(("Fpz", "Pz")):
        for s in ("W", "REM"):
            out[f"fast_power_{c}_N3_over_{s}"] = round(median(q["N3"][i] / q[s][i] for q in fp), 4)
    print(json.dumps(out))


if __name__ == "__main__":
    main()
