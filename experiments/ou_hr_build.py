"""Builds analyses/bc7b15b1.py (DATA list and load() reused from 3853f4ba), runs it on the
local copies in sources/data, and writes its stdout as the claimed json."""
import pathlib, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
src = (ROOT / "analyses/3853f4ba.py").read_text()
data = src[src.index("DATA = ["):src.index("import json")]
load = src[src.index("import json"):src.index("def measures")]
BODY = '''
FS, LAG, WIN = 2, 2, 300  # Hz, s, s

def acf(x):
    x = signal.detrend(x)
    c = np.correlate(x, x, "full")[len(x) - 1:] / np.arange(len(x), 0, -1)
    return x.var(), c[:30 * FS + 1] / c[0]

def fit(x):
    v, r = acf(x)
    tau = -LAG / np.log(np.clip(r[LAG * FS], 0.01, 0.999))
    return np.log(v), np.log(tau), r[LAG * FS:].min()

def record(name, rng):
    t, h = load(name)
    out = []
    for a in np.arange(t[0], t[-1] - WIN + 1e-9, WIN):
        m = (t >= a) & (t < a + WIN)
        if m.sum() < 150 or np.diff(t[m]).max() > 10:
            continue
        out.append(fit(np.interp(np.arange(a, a + WIN, 1 / FS), t[m], 60000 / h[m])))
    lv, lt, dip = np.median(out, axis=0)
    # OU surrogate at the fitted tau, same window and detrending
    phi = np.exp(-1 / (FS * np.exp(lt)))
    e = rng.standard_normal((200, WIN * FS + 400))
    s = signal.lfilter([1], [1, -phi], e, axis=1)[:, 400:]
    return lv, lt, lv - lt, dip, np.median([fit(x)[2] for x in s])

def ci(d):
    m, e = d.mean(), stats.sem(d) * stats.t.ppf(0.975, len(d) - 1)
    return [round(float(v), 3) for v in (m, m - e, m + e)]

rng = np.random.default_rng(0)
subj = ["C%d" % i for i in range(1, 9)] + ["Y%d" % i for i in range(1, 5)]
A = np.array([[record(s + e, rng) for e in (".pre", ".med")] for s in subj])
d = A[:, 1] - A[:, 0]
print(json.dumps({
    "n": len(subj),
    "dlog_var_ci": ci(d[:, 0]), "dlog_tau_ci": ci(d[:, 1]), "dlog_D_ci": ci(d[:, 2]),
    "tau_s_pre_med": [round(float(v), 2) for v in np.exp(np.median(A[:, :, 1], axis=0))],
    "acf_min_pre_med": [round(float(v), 3) for v in A[:, :, 3].mean(axis=0)],
    "ou_acf_min_pre_med": [round(float(v), 3) for v in A[:, :, 4].mean(axis=0)],
    "excess_dip_med_ci": ci(A[:, 1, 3] - A[:, 1, 4]),
    "excess_dip_change_ci": ci(d[:, 3] - d[:, 4])}))
'''
doc = '''"""bc7b15b1: OU split of RR-interval variance, pre vs during meditation (PhysioNet, 8 Chi +
4 Kundalini). ln var = ln D + ln tau with tau from the 2 s autocorrelation; the lowest
autocorrelation at 2-30 s lag is compared with OU surrogates. Paired, 95% t CI."""
'''
out = ROOT / "analyses/bc7b15b1.py"
out.write_text(doc + data + load + BODY.lstrip("\n"))
with tempfile.TemporaryDirectory() as w:
    (pathlib.Path(w) / "data").mkdir()
    for f in (ROOT / "sources/data").glob("med_[CY]*"):
        shutil.copy(f, pathlib.Path(w) / "data" / f.name[4:])
    r = subprocess.run([sys.executable, str(out)], cwd=w, capture_output=True, text=True)
print(r.stdout, r.stderr[-600:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    c = subprocess.run([sys.executable, "replicate.py", "check", "bc7b15b1"], cwd=ROOT,
                       capture_output=True, text=True)
    print((c.stdout + c.stderr)[-500:])
