# usage: exp1_run.py CLAIM_ID -- run the analysis on replicate.py's cached downloads, save its json
import pathlib, re, shutil, subprocess, sys, tempfile
cid = sys.argv[1]
src = pathlib.Path(f"analyses/{cid}.py").read_text()
want = {h: u.rsplit("/", 1)[1] for u, h in re.findall(r'\("(\S+)", "(\w{64})"\)', src)}
work = pathlib.Path(tempfile.mkdtemp())
(work / "data").mkdir()
(work / "analysis.py").write_text(src)
n = 0
for h, name in want.items():             # replicate.py names cached files by sha256 and checks them
    f = pathlib.Path("sources/data/.cache") / h
    if f.exists():
        shutil.copy(f, work / "data" / name)
        n += 1
print(n, "of", len(want), "files")
r = subprocess.run([sys.executable, "analysis.py"], cwd=work, capture_output=True, text=True)
print(r.stdout, r.stderr[-600:])
if r.returncode == 0:
    pathlib.Path(f"analyses/{cid}.json").write_text(r.stdout)
