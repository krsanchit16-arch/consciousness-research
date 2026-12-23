import json
from pathlib import Path
import numpy as np
from scipy.stats import wilcoxon


def read_edf(path):
    b = Path(path).read_bytes()
    ns, nrec = int(b[252:256]), int(b[236:244])
    pos, f = 256, {}
    for name, w in [("label", 16), ("trans", 80), ("dim", 8), ("pmin", 8), ("pmax", 8),
                    ("dmin", 8), ("dmax", 8), ("filt", 80), ("n", 8)]:
        f[name] = [b[pos + i * w:pos + (i + 1) * w].decode("latin1").strip() for i in range(ns)]
        pos += w * ns
    n = np.array([int(x) for x in f["n"]])
    raw = np.frombuffer(b[int(b[184:192]):], "<i2")[:nrec * n.sum()].reshape(nrec, -1)
    off = np.r_[0, np.cumsum(n)]
    dur = float(b[244:252])
    X, ann = {}, []
    for i, lab in enumerate(f["label"]):
        s = raw[:, off[i]:off[i + 1]]
        if "Annotation" in lab:
            for rec in s:
                for tal in rec.tobytes().split(b"\x00"):
                    p = tal.split(b"\x14")
                    if len(p) > 1 and p[1] in (b"T0", b"T1", b"T2"):
                        ann.append((float(p[0].split(b"\x15")[0]), p[1].decode()))
        else:
            g = (float(f["pmax"][i]) - float(f["pmin"][i])) / (float(f["dmax"][i]) - float(f["dmin"][i]))
            X[lab.strip(".").upper()] = s.ravel() * g
    return X, ann, n[0] / dur


NB = {"C3": ["FC3", "CP3", "C1", "C5"], "C4": ["FC4", "CP4", "C2", "C6"],
      "P3": ["CP3", "PO3", "P1", "P5"], "P4": ["CP4", "PO4", "P2", "P6"]}


def bandpower(x, fs, lo=8, hi=13):
    w = np.hanning(x.shape[-1])
    P = np.abs(np.fft.rfft((x - x.mean(-1, keepdims=True)) * w)) ** 2
    fr = np.fft.rfftfreq(x.shape[-1], 1 / fs)
    return P[..., (fr >= lo) & (fr <= hi)].mean(-1)


def V(a, axis=0):
    return float(a.sum(1).var(ddof=1) / a.var(axis=0, ddof=1).sum())


def subject(files):
    pw, hd, tot = [], [], []
    for fn in files:
        X, ann, fs = read_edf(fn)
        names = list(X)
        allx = np.array([X[k] for k in names])
        lap = np.array([X[c] - np.mean([X[k] for k in NB[c]], 0) for c in ("C3", "C4", "P3", "P4")])
        run = []
        for t, k in ann:
            i0, i1 = int((t + .5) * fs), int((t + 3.5) * fs)   # 3 s inside the imagery period
            if k == "T0" or i1 > allx.shape[1]:
                continue
            run.append(bandpower(lap[:, i0:i1], fs))
            hd.append(k)
            car = allx[:, i0:i1] - allx[:, i0:i1].mean(0)
            tot.append(bandpower(car, fs))
        run = np.array(run)
        pw.append(run / run.mean(0))                            # each site, each run: mean 1
    pw, hd, tot = np.vstack(pw), np.array(hd), np.array(tot)
    li = np.log(pw[:, 0]) - np.log(pw[:, 1])                    # C3 - C4
    keep = pw[:, :2].max(1) < 5                                 # drop burst/artefact trials
    # T1 = left fist, T2 = right: right imagery should lower C3 (contralateral), so T1-T2 > 0
    return dict(n=len(hd), V=V(pw[:, :2]), Vclean=V(pw[keep][:, :2]), Vpar=V(pw[:, 2:]),
                r=float(np.corrcoef(np.log(pw[:, 0]), np.log(pw[:, 1]))[0, 1]),
                Vhead=V(tot / tot.mean(0)), li=float(li[hd == "T1"].mean() - li[hd == "T2"].mean()))


subs = sorted({Path(u).name[:4] for u, _ in DATA})
R = [subject([f"data/{s}R{r}.edf" for r in ("04", "08", "12")]) for s in subs]
g = lambda k: np.array([r[k] for r in R])
med = lambda k: round(float(np.median(g(k))), 4)
print(json.dumps(dict(
    n_subjects=len(R), n_trials=int(g("n").sum()),
    V_C3C4_median=med("V"), V_C3C4_subjects_ge1=int((g("V") >= 1).sum()),
    V_C3C4_wilcoxon_p_vs1=round(float(wilcoxon(g("V") - 1).pvalue), 6),
    V_C3C4_no_bursts_median=med("Vclean"), V_P3P4_median=med("Vpar"),
    r_logC3_logC4_median=med("r"), V_head64_median=med("Vhead"),
    laterality_T1_minus_T2_median=med("li"), laterality_subjects_positive=int((g("li") > 0).sum()),
    laterality_wilcoxon_p=round(float(wilcoxon(g("li")).pvalue), 6))))
