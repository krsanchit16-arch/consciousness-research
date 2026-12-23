"""Runs analyses/1d185073.py on hash-checked data and records its output as the claimed json."""
import json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import replicate

src = ROOT + "/analyses/1d185073.py"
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
open(ROOT + "/analyses/1d185073.json", "w").write(r.stdout)
print(r.stdout)
