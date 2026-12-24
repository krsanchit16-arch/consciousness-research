"""python3 experiments/n2_depth_build.py CLAIM_ID : write analyses/<id>.py + .json, then replicate check."""
import ast, hashlib, os, re, subprocess, sys, tempfile, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
cid = sys.argv[1]
pairs = {}
for f in sorted((ROOT / "analyses").glob("*.py")):
    if f.stem != cid:
        for u, h in re.findall(r"\(\s*['\"](https://\S+?/sleep-cassette/SC4\S+?\.edf)['\"],\s*['\"]([0-9a-f]{64})['\"]", f.read_text()):
            pairs[u] = h
pairs = {u: pairs[u] for u in {u.split("/")[-1]: u for u in sorted(pairs)}.values()}  # one mirror per file
psg = [u for u in sorted(pairs) if "PSG" in u]
data = []
for u in psg:
    hy = [v for v in sorted(pairs) if "Hypno" in v and v.split("/")[-1][:6] == u.split("/")[-1][:6]]
    if hy:
        data += [(u, pairs[u]), (hy[0], pairs[hy[0]])]
body = (ROOT / "experiments/n2_depth_body.py").read_text()
out = ROOT / f"analyses/{cid}.py"
out.write_text("DATA = [\n" + "".join(f"    {p!r},\n" for p in data) + "]\n" + body)
cache = ROOT / "sources/data/.cache"
cache.mkdir(parents=True, exist_ok=True)
print("recordings", len(data) // 2, "cached", sum((cache / h).exists() for _, h in data), flush=True)
with tempfile.TemporaryDirectory() as d:
    (Path(d) / "data").mkdir()
    for u, h in data:
        c = cache / h
        if not c.exists():
            raw = urllib.request.urlopen(u, timeout=300).read()
            assert hashlib.sha256(raw).hexdigest() == h, u
            c.write_bytes(raw)
        os.symlink(c, Path(d) / "data" / u.split("/")[-1])
    r = subprocess.run([sys.executable, str(out)], cwd=d, capture_output=True, text=True)
print(r.stderr[-1500:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    print(r.stdout)
    c = subprocess.run([sys.executable, "replicate.py", "check", cid], cwd=ROOT, capture_output=True, text=True)
    print((c.stdout + c.stderr)[-400:])
