"""run_1d185073.py <claim_id>: runs my analysis on hash-checked data, records its output as the claimed json."""
import os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import replicate

cid = sys.argv[1]
if cid not in ("11b07b44", "f4b2c6aa", "03d626d4", "5551cbcf", "8a96bd81"):
    sys.exit("not my analysis file")
src = ROOT + "/analyses/" + cid + ".py"
ns = {}
text = open(src).read()
exec(text[text.index("DATA = ["):text.index("import json")], ns)
work = tempfile.mkdtemp()
os.mkdir(work + "/data")
for url, h in ns["DATA"]:
    path, why = replicate.obtain(url, h)
    if why:
        sys.exit(why[:300])
    shutil.copy(path, work + "/data/" + os.path.basename(url))
r = subprocess.run([sys.executable, src], cwd=work, capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr[-500:])
open(ROOT + "/analyses/" + cid + ".json", "w").write(r.stdout)
print(r.stdout)
