"""Derive analyses/1e581248.py (spillover check) from analyses/3853f4ba.py, run it on the
hash-checked local records, save its output as the claimed json."""
import hashlib, pathlib, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "analyses/1e581248.py"
src = (ROOT / "analyses/3853f4ba.py").read_text()

def sub(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)

src = '''"""Test of 1e581248 (is a44b0e0f's off-peak rise only rhythm spillover?), PhysioNet meditation.
Primary: mean power per bin, 0.025-0.35 Hz, excluding +-0.04 Hz round the peak and its 2nd and
3rd harmonics. Secondary: median bin power. Median over 5-min windows, paired, 95% t CI."""
''' + src[src.index("DATA = ["):]
sub("conc.append(near / tot)", "conc.append(median(P))")
sub("rest.append(tot - near)",
    "rest.append(mean(p for k, p in zip(KS, P) if all(abs(k - h * KS[q]) > 5 for h in (1, 2, 3))))")
src = src[:src.index("hr, lr, lb, dc =")] + '''far, mid = logr(4), logr(2)
print(json.dumps({
    "n": len(subj),
    "far_log_ratio_ci": ci(far), "far_wilcoxon_p": wilcoxon(far), "far_up_count": sum(v > 0 for v in far),
    "median_bin_log_ratio_ci": ci(mid), "median_bin_wilcoxon_p": wilcoxon(mid),
    "far_chi_ci": ci(far[:8]), "far_yoga_ci": ci(far[8:]),
    "far_ci_drop_single_window": [round(v, 3) for v in (lambda d: (min(d), max(d)))(
        [mean(far[:i] + far[i + 1:]) for i in range(len(far))])],
    "windows_pre_med": [[v[5] for v in g] for g in (pre, med)]}))
'''
src = src.replace("far_ci_drop_single_window", "far_leave_one_out_mean_range")
OUT.write_text(src)
with tempfile.TemporaryDirectory() as d:
    (pathlib.Path(d) / "data").mkdir()
    for name, sha in re.findall(r'/([CY]\d\.(?:pre|med))", "(\w+)"', src):
        f = ROOT / "sources/data" / ("med_" + name)
        assert hashlib.sha256(f.read_bytes()).hexdigest() == sha, name
        shutil.copy(f, pathlib.Path(d) / "data" / name)
    r = subprocess.run([sys.executable, "-I", str(OUT)], cwd=d, capture_output=True, text=True)
print(r.stdout, r.stderr[-600:])
if r.returncode == 0:
    (ROOT / "analyses/1e581248.json").write_text(r.stdout)
