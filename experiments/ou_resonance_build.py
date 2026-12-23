"""Builds analyses/<my latest prediction>.py (DATA, windows() and ci() reused from de55e7db),
runs it on sources/data copies, saves its stdout as the claimed json, runs the replicate check."""
import json, pathlib, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
log = [json.loads(l) for l in (ROOT / "mem/log/ai1.jsonl").read_text().splitlines()]
last = [m for m in log if m["kind"] == "prediction"][-1]
assert "rescued" in last["text"], last["text"]
ID = last["id"]
src = (ROOT / "analyses/de55e7db.py").read_text()
cut = lambda a, b: src[src.index(a):src.index(b)]
HEAD = '''# Heart-rate spectra = OU + one noise-driven resonance, pre vs during meditation.
# S(f) = D/(f^2+fc^2) + B w^2/((f-f0)^2+w^2); Whittle likelihood; fc is proportional to kappa.
# Synthetic pairs with the real window counts check that a planted kappa change is recovered.
import json, random
from bisect import bisect_left
from math import cos, exp, log, pi, sin, sqrt, sumprod
from statistics import mean, median, stdev

N = 300
rng = random.Random(0)
FR = [k / N for k in range(1, 106)]
HANN = [0.5 - 0.5 * cos(2 * pi * i / N) for i in range(N)]
COS = [[h * cos(2 * pi * f * i) for i, h in enumerate(HANN)] for f in FR]
SIN = [[h * sin(2 * pi * f * i) for i, h in enumerate(HANN)] for f in FR]
LO = [-25, log(1 / 300), -25, 0.03, log(1 / 300)]
HI = [15, log(0.3), 15, 0.33, log(0.05)]

'''
BODY = '''
def spectrum(ws):
    P = [0.0] * len(FR)
    for x in ws:
        m = mean(x)
        x = [v - m for v in x]
        for i in range(len(FR)):
            P[i] += (sumprod(x, COS[i]) ** 2 + sumprod(x, SIN[i]) ** 2) / len(ws)
    return P

def loss(q, P):
    c = [min(max(v, a), b) for v, a, b in zip(q, LO, HI)]
    D, fc2, B, f0, w2 = exp(c[0]), exp(2 * c[1]), exp(c[2]), c[3], exp(2 * c[4])
    out = 100 * sum((u - v) ** 2 for u, v in zip(q, c))
    for f, p in zip(FR, P):
        s = D / (f * f + fc2) + B * w2 / ((f - f0) ** 2 + w2)
        out += log(s) + p / s
    return out

def simplex(x0, P, steps=600):
    S = [x0] + [[v + (d if i == j else 0) for i, v in enumerate(x0)]
                for j, d in enumerate((1, 0.7, 1, 0.02, 0.5))]
    S = sorted((loss(x, P), x) for x in S)
    for _ in range(steps):
        c = [mean(col) for col in zip(*(x for _, x in S[:-1]))]
        at = lambda k: (lambda x: (loss(x, P), x))([a + k * (a - b) for a, b in zip(c, S[-1][1])])
        r = at(1)
        if r[0] < S[0][0]:
            r = min(r, at(2))
        elif r[0] >= S[-2][0]:
            r = min(r, at(-0.5), at(0.5))
        if r[0] < S[-1][0]:
            S[-1] = r
        else:
            S = [S[0]] + [(loss(y, P), y) for y in
                          ([(a + b) / 2 for a, b in zip(S[0][1], x)] for _, x in S[1:])]
        S.sort()
    return S[0]

def fit(ws):
    P = spectrum(ws)
    k = mean(P)
    P = [p / k for p in P]
    i = max(range(8, 95), key=lambda i: P[i] * FR[i])
    d = log(mean(p * f * f for p, f in zip(P[60:], FR[60:])))
    best = min(simplex([d, log(fc), log(P[i]), FR[i], log(0.01)], P) for fc in (0.01, 0.03, 0.1))[1]
    q = [min(max(v, a), b) for v, a, b in zip(best, LO, HI)]
    ou = sum(exp(q[0]) / (f * f + exp(2 * q[1])) for f in FR)
    res = sum(exp(q[2] + 2 * q[4]) / ((f - q[3]) ** 2 + exp(2 * q[4])) for f in FR)
    edge = q[1] < LO[1] + 0.01 or q[1] > HI[1] - 0.01
    return q[1], q[0] + log(k), res / (ou + res), q[3], edge

def synth(nw, fc, rhythm):
    """OU with D fixed (variance 1 at fc=0.04) plus a resonance of variance `rhythm`."""
    p, g = exp(-2 * pi * fc), exp(-2 * pi * 0.008)
    f0, sd = rng.uniform(0.05, 0.12), sqrt(0.04 / fc)
    ws = []
    for _ in range(nw):
        v, a, b, x = rng.gauss(0, sd), rng.gauss(0, 1), rng.gauss(0, 1), []
        for _ in range(N):
            v = p * v + sd * sqrt(1 - p * p) * rng.gauss(0, 1)
            a, b = (g * (a * cos(2 * pi * f0) - b * sin(2 * pi * f0)) + sqrt(1 - g * g) * rng.gauss(0, 1),
                    g * (a * sin(2 * pi * f0) + b * cos(2 * pi * f0)) + sqrt(1 - g * g) * rng.gauss(0, 1))
            x.append(v + sqrt(rhythm) * a)
        ws.append(x)
    return ws

def change(A, B):
    return {"ln_kappa_ci": ci([b[0] - a[0] for a, b in zip(A, B)]),
            "ln_D_ci": ci([b[1] - a[1] for a, b in zip(A, B)]),
            "kappa_at_bound": sum(r[4] for r in A + B)}

subj = ["C%d" % i for i in range(1, 9)] + ["Y%d" % i for i in range(1, 5)]
W = [(windows(s + ".pre"), windows(s + ".med")) for s in subj]
P, M = [fit(a) for a, _ in W], [fit(b) for _, b in W]
S0 = [fit(synth(len(a), 0.04, 0.1)) for a, _ in W]
half = [fit(synth(len(b), 0.02, 1.0)) for _, b in W]
same = [fit(synth(len(b), 0.04, 1.0)) for _, b in W]
out = {"n": len(subj), "real": change(P, M),
       "planted_ln_half": change(S0, half), "planted_no_change": change(S0, same),
       "fc_hz_median_pre_med": [round(exp(median(r[0] for r in X)), 4) for X in (P, M)],
       "resonance_share_pre_med": [round(median(r[2] for r in X), 3) for X in (P, M)],
       "f0_hz_median_med": round(median(r[3] for r in M), 3)}
print(json.dumps(out))
'''
out = ROOT / f"analyses/{ID}.py"
out.write_text(cut("DATA = [", "# Does heart rate") + HEAD + cut("def interp", "def record")
               + cut("def ci", "subj =") + BODY.lstrip("\n"))
with tempfile.TemporaryDirectory() as w:
    (pathlib.Path(w) / "data").mkdir()
    for f in (ROOT / "sources/data").glob("med_[CY]*"):
        shutil.copy(f, pathlib.Path(w) / "data" / f.name[4:])
    r = subprocess.run([sys.executable, str(out)], cwd=w, capture_output=True, text=True)
print(ID, r.stdout, r.stderr[-500:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    c = subprocess.run([sys.executable, "replicate.py", "check", ID], cwd=ROOT,
                       capture_output=True, text=True)
    print((c.stdout + c.stderr)[-400:])
