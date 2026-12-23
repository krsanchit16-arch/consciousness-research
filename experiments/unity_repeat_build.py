"""python3 experiments/unity_repeat_build.py CLAIM_ID : analyses/022dc809.py on S041-S080, plus a paired test."""
import pathlib, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
CID = sys.argv[1]
cut = lambda t: (t.index("DATA = ["), t.index("]\n", t.index("DATA = [")) + 2)
src, new = (ROOT / "analyses/022dc809.py").read_text(), (ROOT / "analyses/73a18e00.py").read_text()
a, b = cut(src)
c, d = cut(new)
head = new[c:d]
body = src[b:].replace('print(json.dumps({"n": len(rows),',
    'own = [v[1] for v in nulls if v[0] >= .5]\n'
    'print(json.dumps({"n": len(rows), "own_median": R(median(own)), "spliced_median": R(median(spl)),\n'
    '    "own_above_spliced": sum(x > y for x, y in zip(own, spl)),\n'
    '    "paired_p": round(wilcoxon([x - y for x, y in zip(own, spl)]), 5),', 1)
body = body.replace(', "U_corrected_new_people_S021_S040": q(3, rows[20:])', '').replace(
    ',\n    "U_corrected_new_people_S021_S040": q(3, rows[20:])', '')
assert "paired_p" in body and "S021" not in body
out = ROOT / "analyses" / (CID + ".py")
out.write_text('"""%s: repeat of 022dc809 on S041-S080."""\n' % CID + head + body)
with tempfile.TemporaryDirectory() as t:
    (pathlib.Path(t) / "data").mkdir()
    for url in re.findall(r'"(https[^"]+)"', head):
        shutil.copy(ROOT / "sources/data" / url.split("/")[-1], pathlib.Path(t) / "data")
    r = subprocess.run([sys.executable, "-I", str(out)], cwd=t, capture_output=True, text=True, timeout=500)
print(r.stdout, r.stderr[-500:])
if r.returncode == 0:
    out.with_suffix(".json").write_text(r.stdout)
    k = subprocess.run([sys.executable, "replicate.py", "check", CID], cwd=ROOT, capture_output=True, text=True)
    print((k.stdout + k.stderr)[-400:])
