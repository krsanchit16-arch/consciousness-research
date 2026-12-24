"""Build and check: does the left-right link have a part a mirror-symmetric common source cannot make?
usage: phil1_mirror.py ID   (prediction already posted). Same data, code and phase null as 3b4d836e."""
import json, subprocess, sys, tempfile
from pathlib import Path

ID = sys.argv[1]
s = Path("analyses/3b4d836e.py").read_text()


def swap(old, new):
    global s
    assert s.count(old) >= 1, old
    s = s.replace(old, new)


swap("3b4d836e: lagged_U", f"{ID}: mirror-breaking lag")
swap('KEY = "lagged_U"', 'KEY = "one_side_leads"')
swap('("lagged_U", "cross_imag")', '("one_side_leads", "mirror_lags")')
a, b = s.index("        M = [ll[i]"), s.index("    o, nul = out[0]")
s = s[:a] + '''        # equal delays to mirror sites force X[i][j] = -X[j][i]; the symmetric part breaks that
        out.append((fmean(abs(X[i][j] + X[j][i]) / 2 for i in range(8) for j in range(i, 8)),
                    fmean(abs(X[i][j] - X[j][i]) / 2 for i in range(8) for j in range(i + 1, 8))))
''' + s[b:]
a, b = s.index("def top(A):"), s.index("def test(L, R):")
s = s[:a] + s[b:]
a = s.index("    ll, rr = ")
s = s[:a] + s[s.index("\n", a) + 1:]
out = Path(f"analyses/{ID}.py")
out.write_text(s)
run = lambda *c, **k: subprocess.run([sys.executable, *c], capture_output=True, text=True, **k)
with tempfile.TemporaryDirectory() as t:
    Path(t, "data").symlink_to(Path("sources/data").resolve())
    r = run(str(out.resolve()), cwd=t)
if r.returncode:
    sys.exit(r.stderr[-600:])
Path(f"analyses/{ID}.json").write_text(json.dumps(json.loads(r.stdout)))
print(r.stdout)
r = run("replicate.py", "check", ID)
print("CHECK", (r.stdout + r.stderr)[-300:])
