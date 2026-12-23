"""python3 experiments/unity_lagged_build.py CLAIM_ID : unity excess from lagged coherence only, S021-S109."""
import pathlib, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
CID = sys.argv[1]
BASE = "https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/"
sums = dict(reversed(l.split()) for l in open(ROOT / "sources/data/eegmmidb_sums.txt"))
want = ["S%03d/S%03dR02.edf" % (i, i) for i in range(21, 110) if i not in (88, 92, 100)]
phil = (ROOT / "analyses/0e3f4470.py").read_text()
SHARED = phil[phil.index("import json"):phil.index("def main():")]
BODY = r'''def lagged(M):
    return top_share([[1j * z.imag for z in row] for row in M])


P = [load("data/" + u.split("/")[-1]) for u, _ in DATA]
n = len(P)
one = [cohmat(p) for p in P]
two = [cohmat(P[i][:8] + P[(i + 1) % n][8:]) for i in range(n)]
A, B = [lagged(M) for M in one], [lagged(M) for M in two]
C, D = [cross(M, lambda z: z.imag) for M in one], [cross(M, lambda z: z.imag) for M in two]
R = lambda v: round(v, 4)
p = lambda x, y: float("%.2g" % wilcoxon([a - b for a, b in zip(x, y)]))
print(json.dumps({"n": n, "lagged_U_own": R(median(A)), "lagged_U_spliced": R(median(B)),
    "own_higher": sum(a > b for a, b in zip(A, B)), "p": p(A, B),
    "cross_imag_own": R(median(C)), "cross_imag_spliced": R(median(D)),
    "cross_own_higher": sum(a > b for a, b in zip(C, D)), "cross_p": p(C, D)}))
'''
out = ROOT / "analyses" / (CID + ".py")
out.write_text('"""%s: unity excess from lagged coherence, blind to field spread."""\nDATA = [\n' % CID
               + "".join('    ("%s", "%s"),\n' % (BASE + p, sums[p]) for p in want) + "]\n" + SHARED + BODY)
with tempfile.TemporaryDirectory() as t:
    (pathlib.Path(t) / "data").mkdir()
    for p in want:
        shutil.copy(ROOT / "sources/data" / p.split("/")[-1], pathlib.Path(t) / "data")
    r = subprocess.run([sys.executable, "-I", str(out)], cwd=t, capture_output=True, text=True, timeout=400)
print(r.stdout, r.stderr[-400:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    k = subprocess.run([sys.executable, "replicate.py", "check", CID], cwd=ROOT, capture_output=True, text=True)
    print((k.stdout + k.stderr)[-300:])
