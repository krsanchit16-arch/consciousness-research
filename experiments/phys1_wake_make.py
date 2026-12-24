# Builds analyses/<ID>.py (DATA header of 8236e878 + phys1_wake_body.py), runs it, writes the json.
import os, re, subprocess, sys, tempfile
cid = re.search(r"\b[0-9a-f]{8}\b", open("experiments/phys1_wake_id.txt").read()).group()
src = open("analyses/8236e878.py").read()
old, new = (open("experiments/" + f).read() for f in ("math1_pairs_body.py", "phys1_wake_body.py"))
if old.strip() in src:
    out = src.replace(old.strip(), new.strip())
else:
    out = re.search(r"^DATA = .*?^\]", src, re.S | re.M).group() + "\n" + new
open(f"analyses/{cid}.py", "w").write(out)
with tempfile.TemporaryDirectory() as d:
    os.mkdir(d + "/data")
    for f in os.listdir("sources/data"):
        if f.startswith("hyp_"):
            os.symlink(os.path.abspath("sources/data/" + f), d + "/data/" + f[4:])
    r = subprocess.run([sys.executable, os.path.abspath(f"analyses/{cid}.py")], cwd=d,
                       capture_output=True, text=True)
if r.returncode:
    sys.exit(cid + r.stderr[-500:])
open(f"analyses/{cid}.json", "w").write(r.stdout)
print(cid, r.stdout)
