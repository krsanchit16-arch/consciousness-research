"""Usage: waking_direction_build.py CLAIM_ID. Is the delay-free alpha asymmetry pattern shared across people?
Reuses the functions of analyses/e9795639.py; writes analyses/CLAIM_ID.py and .json."""
import os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sha = dict(reversed(l.split()) for l in open(ROOT + "/sources/data/eegmmidb_sha.txt"))
names = ["S%03d/S%03dR02.edf" % (i, i) for i in range(41, 110) if i not in (88, 92, 100)]
data = "".join('    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/%s", "%s"),\n' % (n, sha[n]) for n in names)
old = open(ROOT + "/analyses/e9795639.py").read()
funcs = old[old.index("import array"):old.index("rng = random.Random(0)")]
ret = "    return dot(*R) / dot(*S), raw\n"
assert ret in funcs
funcs = funcs.replace(ret, "    s = math.sqrt(dot(*S))\n    return [(p + q) / s for p, q in zip(*R)]\n")
funcs = funcs.replace("    raw = dot(*A) / dot(*S)\n", "")
funcs = funcs.replace("Cross-validated antisymmetric power ratio after removing channel delays, and before.",
                      "Antisymmetric lagged-covariance pattern, channel delays removed, scaled by covariance size.")
HEAD = '''"""CLAIM: is the direction of the delay-free 8-13 Hz lagged asymmetry shared across people?
Template = mean pattern of S041-S080; score = its dot product with each of S081-S109 (26 people).
Rule: failed (direction shared, not a frozen random current) if >=19/26 positive; void if surrogates give >=19."""
DATA = [
'''
MAIN = '''rng = random.Random(0)
train, test, null = [], [], []
for u, _ in DATA:
    f = os.path.basename(u)
    y = band(*(lambda r: (r[0], r[1]))(load("data/" + f)))
    p = stat(y, 160.0)
    if int(f[1:4]) <= 80:
        train.append(p)
    else:
        test.append(p)
        null.append(stat(shifted(y, rng), 160.0))
T = [sum(c) / len(train) for c in zip(*train)]
def cos(p):
    return dot(p, T) / math.sqrt(dot(p, p) * dot(T, T))
real, sur = [cos(p) for p in test], [cos(p) for p in null]
pos, npos, n = sum(c > 0 for c in real), sum(c > 0 for c in sur), len(CH)
pairs = sorted(((abs(T[i * n + j]), CH[i], CH[j]) for i in range(n) for j in range(i)), reverse=True)[:4]
verdict = "void" if npos >= 19 else ("failed" if pos >= 19 else "held")
print(json.dumps({"template_people": len(train), "test_people": len(test), "positive": pos, "null_positive": npos,
                  "median_cosine": round(median(real), 3), "null_median_cosine": round(median(sur), 3),
                  "strongest_pairs": [a + "-" + b for _, a, b in pairs], "verdict": verdict}))
'''.replace('band(*(lambda r: (r[0], r[1]))(load("data/" + f)))', 'band(*load("data/" + f))')
out = ROOT + "/analyses/" + sys.argv[1]
open(out + ".py", "w").write(HEAD.replace("CLAIM", sys.argv[1]) + data + "]\n" + funcs + MAIN)
with tempfile.TemporaryDirectory() as d:
    os.symlink(ROOT + "/sources/data", d + "/data")
    r = subprocess.run([sys.executable, "-I", out + ".py"], cwd=d, capture_output=True, text=True)
print(r.stdout, r.stderr[-800:])
if r.returncode == 0:
    open(out + ".json", "w").write(r.stdout)
