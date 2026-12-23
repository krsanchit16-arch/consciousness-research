"""Derive the held-out, EOG-regressed version of the sleep cut analysis: python3 sleep_cut_eog.py <new id>.
Patches copies of sleep_cut_body.py / sleep_cut_make.py; each patch must match exactly once."""
import sys
from pathlib import Path

here = Path(__file__).resolve().parent


def patch(text, pairs):
    for old, new in pairs:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text


body = patch((here / "sleep_cut_body.py").read_text(), [
    ('("EEG Fpz-Cz", "EEG Pz-Oz")]', '("EEG Fpz-Cz", "EEG Pz-Oz", "EOG horizontal")]'),
    ("def band(L, lo, hi):", '''def clean(X, E):
    """Regress the EOG coefficient out of the EEG coefficient, per bin, across windows."""
    out = {}
    for k in BINS:
        (a, b), (c, d) = X[k], E[k]
        see = math.sumprod(c, c) + math.sumprod(d, d)
        gr = (math.sumprod(a, c) + math.sumprod(b, d)) / see
        gi = (math.sumprod(b, c) - math.sumprod(a, d)) / see
        out[k] = ([x - gr * u + gi * v for x, u, v in zip(a, c, d)],
                  [y - gr * v - gi * u for y, u, v in zip(b, c, d)])
    return out


def fastpower(X):
    return sum(math.sumprod(a, a) + math.sumprod(b, b) for k, (a, b) in X.items() if k >= 32)


def band(L, lo, hi):'''),
    ("    n = len(P)\n", '''    fp = [{s: [fastpower(c) for c in p[s][:2]] for s in USE} for p in P]
    P = [{s: [clean(p[s][0], p[s][2]), clean(p[s][1], p[s][2])] for s in USE} for p in P]
    n = len(P)
'''),
    ("    print(json.dumps(out))", '''    for i, c in enumerate(("Fpz", "Pz")):
        for s in ("W", "REM"):
            out[f"fast_power_{c}_N3_over_{s}"] = round(median(q["N3"][i] / q[s][i] for q in fp), 4)
    print(json.dumps(out))'''),
])
BANDED = sys.argv[2:3] == ["bands"]                             # spindle test: narrower bands, all 32 ids
if BANDED:
    body = patch(body, [('{"all": (1, 30), "slow": (1, 4), "fast": (8, 30)}',
                         '{"alpha": (8, 10.75), "sigma": (11, 16), "beta": (17, 30)}')])
if sys.argv[3:] == ["late"]:                                    # older sleepers, little N3: 20 epochs per stage
    body = patch(body, [("NEP = 100, 400, 40 ", "NEP = 100, 400, 20 ")])
(here / "sleep_cut_eog_body.py").write_text(body)
make = patch((here / "sleep_cut_make.py").read_text(), [
    ("int(k[18:20]) < 16", "32 <= int(k[18:20]) < 52" if sys.argv[3:] == ["new"]
     else "52 <= int(k[18:20])" if sys.argv[3:] == ["late"] else f"{0 if BANDED else 16} <= int(k[18:20]) < 32"),
    ("experiments/sleep_cut_body.py", "experiments/sleep_cut_eog_body.py"),
])
exec(compile(make, str(here / "sleep_cut_make.py"), "exec"))
