"""python3 experiments/nrem_stage_build.py CLAIM_ID : exit rate from NREM by stage and time in bout,
same Sleep-EDF hypnograms (and hashes) as phys1's analyses/1d185073.py."""
import hashlib, pathlib, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
CID = sys.argv[1]
src = (ROOT / "analyses/1d185073.py").read_text()
head = src[src.index("DATA = ["):src.index("import json")]
BODY = r'''import json, random, re
W = {"early": (1, 10), "late": (31, 120)}              # 30-s epochs since the NREM bout began

def table(path):
    """{(stage, window): [exits to W/REM, epochs at risk]}, plus whole-bout stage totals."""
    st, raw = [], open(path, "rb").read()
    for d, s in re.findall(rb"\+\d+\x15(\d+)\x14(?:Sleep stage |Movement tim)(.)", raw):
        st += [s.decode()] * (int(d) // 30)
    T, n = {}, 0
    for s, nxt in zip(st, st[1:]):
        if s in "1234" or (s == "e" and n):
            n += 1
        else:
            n = 0
            continue
        if s == "e" or nxt in "?e":
            continue
        g = {"1": "N1", "2": "N2"}.get(s, "N3")
        keys = [(g, "all"), ("NREM", "all")] + [(x, w) for w, (lo, hi) in W.items() if lo <= n <= hi
                                               for x in (g, "NREM") + (("N23",) if g != "N1" else ())]
        for k in keys:
            c = T.setdefault(k, [0, 0])
            c[0] += nxt in "WR"
            c[1] += 1
    return T

def ratio(tabs, g):
    """Mantel-Haenszel late/early rate ratio, stratified by sleeper (removes between-person mixing)."""
    num = den = 0.0
    for t in tabs:
        a, m1 = t.get((g, "late"), (0, 0))
        b, m0 = t.get((g, "early"), (0, 0))
        if m1 and m0:
            num += a * m0 / (m0 + m1)
            den += b * m1 / (m0 + m1)
    return num / den

def rate(g, w):
    e, r = (sum(t.get((g, w), (0, 0))[i] for t in T) for i in (0, 1))
    return [round(2 * e / r, 4), e]                    # exits per minute, number of exits

T = [table("data/" + u.split("/")[-1]) for u, _ in DATA]
rng = random.Random(0)
def ci(g):
    b = sorted(ratio([T[rng.randrange(len(T))] for _ in T], g) for _ in range(2000))
    return [round(v, 3) for v in (ratio(T, g), b[49], b[1949])]
print(json.dumps({"sleepers": len(T),
    "late_over_early_N2N3": ci("N23"), "late_over_early_N2": ci("N2"), "late_over_early_N1": ci("N1"),
    "late_over_early_allNREM": ci("NREM"),
    "exits_per_min_and_count": {g: rate(g, "all") for g in ("N1", "N2", "N3")},
    "N2N3_early": rate("N23", "early"), "N2N3_late": rate("N23", "late"),
    "N1_early": rate("N1", "early"), "N1_late": rate("N1", "late")}))
'''
out = ROOT / "analyses" / (CID + ".py")
out.write_text('"""%s: is the falling NREM exit rate explained by sleep stage?"""\n' % CID + head + BODY)
with tempfile.TemporaryDirectory() as d:
    (pathlib.Path(d) / "data").mkdir()
    for url, h in re.findall(r'"(https[^"]+)",\s*"([0-9a-f]{64})"', head):
        n = url.split("/")[-1]
        f = ROOT / "sources/data" / n
        if not f.exists():
            subprocess.run([sys.executable, "fetch.py", url], cwd=ROOT, check=True, capture_output=True, timeout=120)
        assert hashlib.sha256(f.read_bytes()).hexdigest() == h, n
        shutil.copy(f, pathlib.Path(d) / "data")
    r = subprocess.run([sys.executable, "-I", str(out)], cwd=d, capture_output=True, text=True, timeout=300)
print(r.stdout, r.stderr[-600:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    c = subprocess.run([sys.executable, "replicate.py", "check", CID], cwd=ROOT, capture_output=True, text=True)
    print((c.stdout + c.stderr)[-600:])
