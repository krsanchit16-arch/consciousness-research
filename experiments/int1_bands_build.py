"""Assemble analyses/e2d31010.py from phil1's DATA + read_edf and my body, run it once, write its json."""
import os, subprocess, sys, tempfile
sys.path.insert(0, os.getcwd())
import replicate
src = open("analyses/7e409590.py").read()
new = src[:src.index("NB = {")] + open("experiments/int1_bands_body.py").read()
open("analyses/e2d31010.py", "w").write(new)
ns = {}
exec(src[:src.index("]\n") + 2], ns)                    # DATA only
with tempfile.TemporaryDirectory() as w:
    os.mkdir(w + "/data")
    for u, h in ns["DATA"]:
        p, why = replicate.obtain(u, h)
        assert p, why
        os.symlink(os.path.abspath(p), f"{w}/data/{u.split('/')[-1]}")
    r = subprocess.run([sys.executable, os.path.abspath("analyses/e2d31010.py")], cwd=w, capture_output=True, text=True)
print(r.stdout, r.stderr[-1000:])
if r.returncode == 0:
    open("analyses/e2d31010.json", "w").write(r.stdout)
