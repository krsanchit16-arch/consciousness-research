# Usage: math1_bouts_build.py CLAIM_ID. Fetches the hypnograms, writes analyses/<id>.py and .json.
import contextlib, io, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

cid = sys.argv[1]
body, pat = sys.argv[2:4] if len(sys.argv) > 2 else ("experiments/math1_bouts_body.py", r"/SC4\d\d1")
base = "https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/"
rows = [l.split() for l in open("sources/data/sleepedfx_sums.txt")]
rows = sorted((base + p, h) for h, p in rows if re.search(pat + r"..-Hypnogram", p))

def get(row):
    name = "hyp_" + row[0].rsplit("/", 1)[1]
    if not os.path.exists("sources/data/" + name):
        subprocess.run([sys.executable, "fetch.py", row[0], name], check=True, capture_output=True)

with ThreadPoolExecutor(6) as ex:
    list(ex.map(get, rows))
src = "DATA = [\n" + "".join('    ("%s", "%s"),\n' % r for r in rows) + "]\n"
src += open(body).read()
open("analyses/%s.py" % cid, "w").write(src)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(src.replace('"data/" +', '"sources/data/hyp_" +'), {})
open("analyses/%s.json" % cid, "w").write(buf.getvalue())
print(buf.getvalue())
