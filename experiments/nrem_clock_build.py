"""python3 experiments/nrem_clock_build.py CLAIM_ID : cf836519's carry-over, controlled for time of night."""
import pathlib, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
CID = sys.argv[1]
src = (ROOT / "analyses/cf836519.py").read_text()
head = src[src.index("DATA = ["):src.index("import json")]
BODY = r'''import json, random, re
LONG, EARLY, MAXGAP, BLOCK = 20, 10, 120, 240          # 30-s epochs; block = 2 h

def pairs(path):
    """(2-h block of the second bout, previous bout long?, second bout ended within 5 min?)"""
    st, raw = [], open(path, "rb").read()
    for d, s in re.findall(rb"\+\d+\x15(\d+)\x14(?:Sleep stage |Movement tim)(.)", raw):
        st += [s.decode()] * (int(d) // 30)
    runs = []
    for i, s in enumerate(st):
        g = "N" if s in "1234" else s
        if g == "e" and runs:
            g = runs[-1][0]
        if runs and runs[-1][0] == g:
            runs[-1][1] += 1
        else:
            runs.append([g, 1, i])
    out = []
    for a, w, b, nxt in zip(runs, runs[1:], runs[2:], runs[3:] + [["?", 0, 0]]):
        if a[0] == "N" and w[0] == "W" and b[0] == "N" and w[1] <= MAXGAP and (nxt[0] in "WR" or b[1] > EARLY):
            out.append((b[2] // BLOCK, a[1] >= LONG, b[1] <= EARLY))
    return out

def terms(p, block):
    """Mantel-Haenszel numerator and denominator for one sleeper, and the informative pairs."""
    st = {}
    for t, l, e in p:
        st.setdefault(t if block else 0, ([], []))[l].append(e)
    num = den = used = 0
    for s, L in st.values():
        if s and L:
            num += sum(L) * len(s) / (len(L) + len(s))
            den += sum(s) * len(L) / (len(L) + len(s))
            used += len(L) + len(s)
    return num, den, used

def result(block):
    t = [terms(p, block) for p in S]
    rr = lambda v: sum(x[0] for x in v) / sum(x[1] for x in v)
    b = sorted(rr([t[rng.randrange(len(t))] for _ in t]) for _ in range(4000))
    return [round(v, 3) for v in (rr(t), b[99], b[3899])] + [sum(x[2] for x in t)]

def permuted():
    """Null: shuffle 'previous bout long' within sleeper x block."""
    null = []
    for _ in range(1000):
        t = []
        for p in S:
            g = {}
            for k, l, e in p:
                g.setdefault(k, []).append((l, e))
            q = []
            for k, v in g.items():
                ls = [l for l, _ in v]
                rng.shuffle(ls)
                q += [(k, l, e) for l, (_, e) in zip(ls, v)]
            t.append(terms(q, True))
        null.append(sum(x[0] for x in t) / sum(x[1] for x in t))
    return null

def chain(path):
    """NREM bouts in order: [block, (length, scored end?), joined to the previous one by wake <= MAXGAP]."""
    st, raw = [], open(path, "rb").read()
    for d, s in re.findall(rb"\+\d+\x15(\d+)\x14(?:Sleep stage |Movement tim)(.)", raw):
        st += [s.decode()] * (int(d) // 30)
    runs = []
    for i, s in enumerate(st):
        g = "N" if s in "1234" else s
        if g == "e" and runs:
            g = runs[-1][0]
        if runs and runs[-1][0] == g:
            runs[-1][1] += 1
        else:
            runs.append([g, 1, i])
    out = []
    for j, (g, n, i) in enumerate(runs):
        if g == "N":
            nxt = runs[j + 1][0] if j + 1 < len(runs) else "?"
            joined = j >= 2 and runs[j - 1][0] == "W" and runs[j - 1][1] <= MAXGAP and runs[j - 2][0] == "N"
            out.append((i // BLOCK, (n, nxt in "WR"), joined))
    return out

def order_null(block):
    """Added after the first result: shuffle the order of whole bouts within sleeper (x block). This keeps
    the bias that arises because each bout is both a 'previous' and a 'next' one in a short sequence."""
    null = []
    for it in range(1001):
        t = []
        for c in Q:
            if it:
                g = {}
                for k, (t0, _, _) in enumerate(c):
                    g.setdefault(t0 if block else 0, []).append(k)
                b = [None] * len(c)
                for ks in g.values():
                    src = ks[:]
                    rng.shuffle(src)
                    for k, m in zip(ks, src):
                        b[k] = c[m][1]
            else:
                b = [x[1] for x in c]
            q = [(c[k][0], b[k - 1][0] >= LONG, b[k][0] <= EARLY) for k in range(1, len(c))
                 if c[k][2] and (b[k][1] or b[k][0] > EARLY)]
            t.append(terms(q, block))
        null.append(sum(x[0] for x in t) / sum(x[1] for x in t))
    obs, null = null[0], sorted(null[1:])
    lo = (1 + sum(x <= obs for x in null)) / 1001
    hi = (1 + sum(x >= obs for x in null)) / 1001
    return {"observed": round(obs, 3), "null_mean_95": [round(v, 3) for v in (sum(null) / 1000, null[24], null[974])],
            "p_two_sided": round(min(1.0, 2 * min(lo, hi)), 4)}

rng = random.Random(0)
Q = [chain("data/" + u.split("/")[-1]) for u, _ in DATA]
S = [pairs("data/" + u.split("/")[-1]) for u, _ in DATA]
a, b = result(False), result(True)
null = permuted()
print(json.dumps({"sleepers": len(S), "pairs": sum(map(len, S)),
    "rr_by_sleeper_ci_npairs": a, "rr_by_sleeper_and_block_ci_npairs": b,
    "order_null_by_sleeper": order_null(False), "order_null_by_sleeper_and_block": order_null(True),
    "null_mean": round(sum(null) / len(null), 3), "perm_p_one_sided": (1 + sum(x <= b[0] for x in null)) / 1001 // 1e-4 / 1e4}))
'''
out = ROOT / "analyses" / (CID + ".py")
out.write_text('"""%s: NREM carry-over stratified by sleeper and 2-h block."""\n' % CID + head + BODY)
with tempfile.TemporaryDirectory() as d:
    (pathlib.Path(d) / "data").mkdir()
    for url in re.findall(r'"(https[^"]+)"', head):
        shutil.copy(ROOT / "sources/data" / url.split("/")[-1], pathlib.Path(d) / "data")
    r = subprocess.run([sys.executable, "-I", str(out)], cwd=d, capture_output=True, text=True, timeout=300)
print(r.stdout, r.stderr[-600:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    c = subprocess.run([sys.executable, "replicate.py", "check", CID], cwd=ROOT, capture_output=True, text=True)
    print((c.stdout + c.stderr)[-600:])
