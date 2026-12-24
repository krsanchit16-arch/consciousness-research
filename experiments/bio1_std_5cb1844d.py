"""Port analyses/5cb1844d.py to stdlib (replicator has no numpy), run it on local copies, save its output."""
import glob, os, subprocess, sys, tempfile
P = os.path.abspath("analyses/5cb1844d.py")
s = open(P).read()
for a, b in [
    ("import json, os, re\nimport numpy as np\nfrom scipy.stats import spearmanr\n", '''import json, os, random, re

def rank(v):
    o = sorted(range(len(v)), key=v.__getitem__)
    r, i = [0] * len(v), 0
    while i < len(o):
        j = i
        while j < len(o) and v[o[j]] == v[o[i]]:
            j += 1
        for k in o[i:j]:
            r[k] = (i + j - 1) / 2
        i = j
    return r

def spearman(x, y):
    x, y = rank(x), rank(y)
    m = (len(x) - 1) / 2
    c = lambda p, q: sum((a - m) * (b - m) for a, b in zip(p, q))
    return c(x, y) / (c(x, x) * c(y, y)) ** .5
'''),
    ("np.array(t).reshape(-1, 3)", "t"),
    ("d = np.concatenate([rw[i] for i in idx])", "x, y, z = zip(*[r for i in idx for r in rw[i]])"),
    ("spearmanr(d[:, 0], d[:, 1])[0], spearmanr(d[:, 0], d[:, 2])[0]", "spearman(x, y), spearman(x, z)"),
    ("np.random.default_rng(0)", "random.Random(0)"),
    ("rng.integers(0, n, n)", "[rng.randrange(n) for _ in range(n)]"),
    ("np.percentile(bt, [2.5, 97.5], axis=0).round(3).T.tolist()",
     "[[round(sorted(c)[k], 3) for k in (50, 1949)] for c in zip(*bt)]"),
]:
    assert a in s, a
    s = s.replace(a, b)
open(P, "w").write(s)
with tempfile.TemporaryDirectory() as d:
    os.mkdir(d + "/data")
    for f in glob.glob("sources/data/hyp_SC*"):
        os.symlink(os.path.abspath(f), d + "/data/" + os.path.basename(f)[4:])
    r = subprocess.run([sys.executable, P], cwd=d, capture_output=True, text=True)
print(r.stdout, r.stderr[-400:])
if r.stdout:
    open("analyses/5cb1844d.json", "w").write(r.stdout)
