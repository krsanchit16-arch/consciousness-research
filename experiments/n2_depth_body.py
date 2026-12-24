"""Does slow-wave power early in an NREM bout explain why exit gets rarer with bout age?
Bout = run of N2/N3 epochs; exit = next epoch is W, N1 or REM; unscored next epoch = censored.
Only bouts that reach 4 epochs (2 min) enter, so early depth is measured before risk starts."""
import json
from pathlib import Path
import numpy as np

STAGE = {"W": "W", "1": "N1", "2": "NR", "3": "NR", "4": "NR", "R": "REM"}
LAND, AMAX, NBOOT = 4, 60, 400


def hypnogram(path):
    out = {}
    for tal in Path(path).read_bytes().split(b"\x00"):
        p = tal.split(b"\x14")
        if len(p) > 1 and p[1].startswith(b"Sleep stage ") and b"\x15" in p[0]:
            on, dur = p[0].split(b"\x15")
            for i in range(int(float(dur)) // 30):
                out[int(float(on)) // 30 + i] = STAGE.get(p[1].decode()[-1])
    return out


def slow_power(path):
    """log 0.5-4 Hz power of Fpz-Cz for every 30 s epoch."""
    b = Path(path).read_bytes()
    ns, h, dur = int(b[252:256]), int(b[184:192]), float(b[244:252])
    lab = [b[256 + 16 * i:272 + 16 * i].decode("latin1").strip() for i in range(ns)]
    o = 256 + 216 * ns
    n = [int(b[o + 8 * i:o + 8 * i + 8]) for i in range(ns)]
    assert dur == 30 and n[lab.index("EEG Fpz-Cz")] == 3000
    s, tot = sum(n[:lab.index("EEG Fpz-Cz")]), sum(n)
    nrec = (len(b) - h) // (2 * tot)
    x = np.frombuffer(b, "<i2", nrec * tot, h).reshape(nrec, tot)[:, s:s + 3000].astype(float)
    x = (x - x.mean(1, keepdims=True)) * np.hanning(3000)
    f = np.abs(np.fft.rfft(x, axis=1)[:, 15:121]) ** 2          # bins of 1/30 Hz
    return np.log(f.sum(1) + 1)


def bouts(hyp, pw):
    out, eps = [], sorted(hyp)
    for t in eps:
        if hyp[t] == "NR" and hyp.get(t - 1) in ("W", "N1", "REM"):
            L = 0
            while hyp.get(t + L) == "NR" and t + L < len(pw):
                L += 1
            if L >= LAND:
                out.append((L, hyp.get(t + L) in ("W", "N1", "REM"), pw[t:t + L]))
    return out


def fit(X, y, w):                                               # weighted logistic, tiny ridge
    b = np.zeros(X.shape[1])
    for _ in range(12):
        p = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30)))
        H = (X * (w * p * (1 - p))[:, None]).T @ X + 1e-4 * np.eye(len(b))
        b = b + np.linalg.solve(H, X.T @ (w * (y - p)) - 1e-4 * b)
    return b


def main():
    rows, D0, nb, nex, sl = [], [], 0, 0, 0
    for f in sorted(Path(u).name for u, _ in DATA if "PSG" in u):
        hyp = [Path(u).name for u, _ in DATA if "Hypno" in u and f[:6] in u][0]
        B = bouts(hypnogram(f"data/{hyp}"), slow_power(f"data/{f}"))
        if len(B) < 5:
            continue
        early = np.array([np.median(p[:LAND]) for _, _, p in B])
        m, s = early.mean(), early.std()
        for (L, ex, p), d in zip(B, (early - m) / s):
            for a in range(LAND, min(L, AMAX) + 1):
                rows.append((sl, nb, np.log2(a / LAND), d, (p[a - 2:a].mean() - m) / s, ex and a == L))
            D0.append((sl, d))
            nb += 1
            nex += ex and L <= AMAX
        sl += 1
    R = np.array(rows, float)
    who, bout, age, d, now, y = R[:, 0].astype(int), R[:, 1].astype(int), *R[:, 2:].T
    I = np.eye(sl)[who]

    def coefs(w, d):
        a = fit(np.c_[age, I], y, w)[0]
        q = fit(np.c_[age, d, I], y, w)
        r = fit(np.c_[age, now, I], y, w)
        return [a, q[0], q[1], 1 - q[0] / a, r[0], r[1], 1 - r[0] / a]

    est = coefs(np.ones(len(y)), d)
    rng = np.random.default_rng(1)
    bs = np.array([coefs(np.bincount(rng.integers(0, sl, sl), minlength=sl)[who].astype(float), d)
                   for _ in range(NBOOT)])
    lo, hi = np.percentile(bs, [2.5, 97.5], axis=0)
    # planted control: exit depends on D only, at the strength that yields the observed fall if D did it all
    names = ["age_alone", "age_given_early", "early", "absorbed_by_early",
             "age_given_current", "current", "absorbed_by_current"]
    out = dict(sleepers=sl, bouts=nb, exits=int(nex), epochs=len(y))
    for i, k in enumerate(names):
        out[k] = [round(float(v), 3) for v in (est[i], lo[i], hi[i])]
    # null: early depth shuffled between bouts of the same sleeper
    S, z = np.array(D0)[:, 0].astype(int), np.array(D0)[:, 1]
    nul = []
    for _ in range(100):
        zz = z.copy()
        for k in range(sl):
            zz[S == k] = rng.permutation(z[S == k])
        nul.append(coefs(np.ones(len(y)), zz[bout])[3])
    out["absorbed_shuffled_mean_max"] = [round(float(np.mean(nul)), 3), round(float(max(nul)), 3)]
    # rule stated in 4f3d72e3: void if no fall with age; held if early depth lowers exit and absorbs < half
    out["verdict"] = ("void" if hi[0] >= 0 else "held" if hi[2] < 0 and hi[3] < .5 else "failed")
    print(json.dumps(out))


if __name__ == "__main__":
    main()
