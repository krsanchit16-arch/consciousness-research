# Usage: math1_breath_build.py CLAIM_ID. Same OU test as de55e7db on the metronome group.
import contextlib, io, os, re, subprocess, sys

cid = sys.argv[1]
base = "https://physionet-open.s3.amazonaws.com/meditation/1.0.0/"
rows = [l.split() for l in open("sources/data/med_sums_all.txt")]
rows = sorted((base + p, h) for h, p in rows if re.search(r"data/metron/M\d+$", p))
for u, _ in rows:
    name = "med_" + u.rsplit("/", 1)[1]
    if not os.path.exists("sources/data/" + name):
        subprocess.run([sys.executable, "fetch.py", u, name], check=True, capture_output=True)
body = open("experiments/math1_ou_body.py").read().split("def ci(d)")[0]
tail = '''
def peak_hz(name):
    # strongest cosine component of the 5-min windows between 0.03 and 0.45 Hz
    from math import cos, pi, sin
    w = windows(name)
    best = (0, 0)
    for k in range(9, 136):
        c = [cos(2 * pi * k * i / N) for i in range(N)]
        s = [sin(2 * pi * k * i / N) for i in range(N)]
        p = 0
        for x in w:
            m = sum(x) / N
            y = [v - m for v in x]
            p += (sumprod(y, c) ** 2 + sumprod(y, s) ** 2) / sumprod(y, y)
        best = max(best, (p, k / N))
    return best[1]

names = [u.rsplit("/", 1)[1] for u, _ in DATA]
X = [record(n) for n in names]
print(json.dumps({"n": len(X), "beyond_OU_p05": sum(r[4] < 0.05 for r in X),
    "windows_per_person": sorted(r[5] for r in X),
    "acf_min_median": round(median(r[2] for r in X), 3),
    "OU_acf_min_median": round(median(r[3] for r in X), 3),
    "tau_s_median": round(median(r[0] for r in X), 2),
    "p_values": sorted(round(r[4], 3) for r in X),
    "peak_hz": sorted(round(peak_hz(n), 3) for n in names)}))
'''
src = "DATA = [\n" + "".join('    ("%s", "%s"),\n' % r for r in rows) + "]\n" + body + tail
open("analyses/%s.py" % cid, "w").write(src)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(src.replace('"data/" + name', '"sources/data/med_" + name'), {})
open("analyses/%s.json" % cid, "w").write(buf.getvalue())
print(buf.getvalue())
