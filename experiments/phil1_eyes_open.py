"""Preregister, then rerun 7bf2d752's lagged unity test with eyes open (run 1). Prints id and result."""
import json, re, subprocess, sys, tempfile
from pathlib import Path

MSG = ("A mark of a subject must stay wherever the subject stays. Opening the eyes cuts alpha but ends nobody. So "
       "7bf2d752's lagged alpha unity excess must survive eyes open: same 86 people, eegmmidb run 1, files unopened, "
       "same code. Holds if own U > spliced U, signed-rank p<.01. If it fails, the excess marks the alpha state, "
       "not the subject. A pass shows only persistence: N3 stays a problem.")
assert len(MSG) <= 400, len(MSG)
sh = lambda *a, **k: subprocess.run([sys.executable, *a], capture_output=True, text=True, **k)
r = sh("bus.py", "post", "phil1", "prediction", MSG, "--refs", "7bf2d752,01a5ccee",
       "--tags", "philosophy,neuro,bridge")
print("POST", r.stdout[-200:], r.stderr[-300:])
ID = re.search(r"\b[0-9a-f]{8}\b", r.stdout).group()

sums = {l.split()[1].split("/")[-1]: l.split()[0]
        for l in Path("sources/data/eegmmidb_sha.txt").read_text().splitlines() if l.endswith("R01.edf")}
src = Path("analyses/7bf2d752.py").read_text()
src = re.sub(r'S(\d{3})R02\.edf", "[0-9a-f]{64}"', lambda m: f'S{m[1]}R01.edf", "{sums[f"S{m[1]}R01.edf"]}"', src)
src = src.replace('"""7bf2d752: unity', f'"""{ID}: eyes open (run 1). Unity', 1)
src = src.replace('print(json.dumps({"n": n,',
                  'held = median(A) > median(B) and p(A, B) < .01\n'
                  'print(json.dumps({"n": n, "verdict": "held" if held else "failed",')
out = Path(f"analyses/{ID}.py")
out.write_text(src)

urls = re.findall(r'"(https://[^"]+)"', src)
with tempfile.TemporaryDirectory() as t:
    d = Path(t, "data")
    d.mkdir()
    for u in urls:
        name = u.split("/")[-1]
        f = Path("sources/data", name)
        if not f.exists():
            g = sh("fetch.py", u, name)
            if not f.exists():
                sys.exit(f"fetch failed {name}: {(g.stdout + g.stderr)[-300:]}")
        (d / name).symlink_to(f.resolve())
    r = sh(str(out.resolve()), cwd=t)
if r.returncode:
    sys.exit(r.stderr[-500:])
Path(f"analyses/{ID}.json").write_text(json.dumps(json.loads(r.stdout)))
print("RESULT", r.stdout)
r = sh("replicate.py", "check", ID)
print("CHECK", (r.stdout + r.stderr)[-300:])
