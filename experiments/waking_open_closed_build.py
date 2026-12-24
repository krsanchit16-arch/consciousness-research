"""Usage: waking_open_closed_build.py CLAIM_ID. Fetches R01 of S041-S080, builds and runs analyses/CLAIM_ID.py."""
import os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/"
sha = dict(reversed(l.split()) for l in open(ROOT + "/sources/data/eegmmidb_sha.txt"))
names = ["S%03d/S%03dR0%d.edf" % (i, i, r) for i in range(41, 81) for r in (1, 2)]
for n in names:
    f = os.path.basename(n)
    if not os.path.exists(ROOT + "/sources/data/" + f):
        r = subprocess.run([sys.executable, "fetch.py", URL + n, f], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f + ": " + (r.stdout + r.stderr)[-300:])
data = "".join('    ("%s%s", "%s"),\n' % (URL, n, sha[n]) for n in names)
old = open(ROOT + "/analyses/e9795639.py").read()
funcs = old[old.index("import array"):old.index("def shifted")]
for a, b in (("    return dot(*R) / dot(*S), raw\n", "    return R\n"),
             ("    raw = dot(*A) / dot(*S)\n", ""),
             ("Cross-validated antisymmetric power ratio after removing channel delays, and before.",
              "Antisymmetric lagged covariance, channel delays removed, for odd and even 2 s blocks.")):
    assert a in funcs, a
    funcs = funcs.replace(a, b)
HEAD = '''"""CLAIM: does the delay-free 8-13 Hz asymmetry keep its direction from eyes open (R01) to closed (R02)?
S041-S080. Every cosine compares two half-runs, so noise is alike within and between runs.
within = mean of the two runs' odd-even cosines; between = mean of the four cross-run cosines.
Rule: void if median within < .3; failed (frozen current) if median between < half median within."""
DATA = [
'''
MAIN = '''def cos(a, b):
    return dot(a, b) / math.sqrt(dot(a, a) * dot(b, b))
runs = {}
for u, _ in DATA:
    f = os.path.basename(u)
    x, fs = load("data/" + f)
    runs.setdefault(f[:4], {})[f[5:7]] = stat(band(x, fs), fs)
P = list(runs.values())
wo, wc = [cos(*p["01"]) for p in P], [cos(*p["02"]) for p in P]
within = [(a + b) / 2 for a, b in zip(wo, wc)]
between = [sum(cos(a, b) for a in p["01"] for b in p["02"]) / 4 for p in P]
n = len(P)
other = [sum(cos(a, b) for a in P[i]["01"] for b in P[(i + 1) % n]["02"]) / 4 for i in range(n)]
rng = random.Random(0)
def ratio(ix):
    return median(between[i] for i in ix) / median(within[i] for i in ix)
boot = sorted(ratio([rng.randrange(n) for _ in range(n)]) for _ in range(4000))
w, b = median(within), median(between)
verdict = "void" if w < 0.3 else ("failed" if b < w / 2 else "held")
print(json.dumps({"people": n, "within_open": round(median(wo), 3), "within_closed": round(median(wc), 3),
                  "within": round(w, 3), "between": round(b, 3), "ratio": round(b / w, 2),
                  "ratio_ci": [round(boot[100], 2), round(boot[3899], 2)],
                  "between_positive": sum(v > 0 for v in between),
                  "other_person": round(median(other), 3), "other_person_positive": sum(v > 0 for v in other),
                  "verdict": verdict}))
'''
out = ROOT + "/analyses/" + sys.argv[1]
open(out + ".py", "w").write(HEAD.replace("CLAIM", sys.argv[1]) + data + "]\n" + funcs + MAIN)
with tempfile.TemporaryDirectory() as d:
    os.symlink(ROOT + "/sources/data", d + "/data")
    r = subprocess.run([sys.executable, "-I", out + ".py"], cwd=d, capture_output=True, text=True)
print(r.stdout, r.stderr[-800:])
if r.returncode == 0:
    open(out + ".json", "w").write(r.stdout)
