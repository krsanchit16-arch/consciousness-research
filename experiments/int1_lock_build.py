"""Usage: int1_lock_build.py CLAIM_ID. Writes analyses/ID.py, runs it on local files, writes analyses/ID.json."""
import ast, os, subprocess, sys, time
cid = sys.argv[1]
t = ast.parse(open("analyses/8a96bd81.py").read())
data = next(ast.literal_eval(n.value) for n in t.body
            if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "DATA")
data = [d for d in data if os.path.exists("sources/data/" + d[0].split("/")[-1])]
src = (f'"""{cid}: within one person, does alpha phase lock fall as signal complexity (T proxy) rises?\n'
       'Eyes-closed eegmmidb run 2; the 3 recordings at 128 Hz are left out."""\nDATA = [\n'
       + "".join(f'    ("{u}", "{h}"),\n' for u, h in data) + "]\n\n"
       + open("experiments/int1_lock_body.py").read())
open(f"analyses/{cid}.py", "w").write(src)
t0 = time.time()
r = subprocess.run([sys.executable, f"analyses/{cid}.py"], capture_output=True, text=True,
                   env={**os.environ, "EDF_DIR": "sources/data"})
print(r.stdout, r.stderr[-1500:], round(time.time() - t0), "s")
if r.returncode == 0:
    open(f"analyses/{cid}.json", "w").write(r.stdout)
