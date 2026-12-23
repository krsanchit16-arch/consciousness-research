"""Usable 5-min windows per record for 3853f4ba, and the comparison without short records."""
import contextlib, io, os, pathlib, shutil, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "analyses/3853f4ba.py").read_text()
with tempfile.TemporaryDirectory() as d:
    (pathlib.Path(d) / "data").mkdir()
    for f in (ROOT / "sources/data").glob("med_[CY]*"):
        shutil.copy(f, pathlib.Path(d) / "data" / f.name[4:])
    os.chdir(d)
    g = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(src, g)
    os.chdir(ROOT)
for s, p, m, l, c in zip(g["subj"], g["pre"], g["med"], g["lr"], g["dc"]):
    print(s, "windows", p[5], m[5], "HR %.1f %.1f" % (p[0], m[0]), "lnSDNN %.2f" % l,
          "share %.2f %.2f" % (p[2], m[2]), "peakHz %.3f %.3f" % (p[3], m[3]))
for k in (2, 3):
    keep = [i for i in range(12) if min(g["pre"][i][5], g["med"][i][5]) >= k]
    for name in ("lr", "dc"):
        v = [g[name][i] for i in keep]
        print("min windows", k, "n", len(v), name, "mean %.3f" % (sum(v) / len(v)), "p", g["wilcoxon"](v))
