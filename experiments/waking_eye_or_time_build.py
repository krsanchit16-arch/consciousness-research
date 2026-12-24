"""Usage: waking_eye_or_time_build.py CLAIM_ID. Fetches R01-R03 of S001-S040, builds and runs analyses/CLAIM_ID.py."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(here + "/waking_open_closed_build.py").read()

def sub(a, b):
    global src
    assert a in src, a
    src = src.replace(a, b)

sub("range(41, 81) for r in (1, 2)]", "range(1, 41) for r in (1, 2, 3)]")
i, j = src.index("HEAD = '''"), src.index("MAIN = '''")
src = src[:i] + '''HEAD = \'\'\'"""CLAIM: does the delay-free 8-13 Hz asymmetry follow eye state or time?
S001-S040. Run 1 eyes open, run 2 eyes closed, run 3 eyes open (hand task), in that order.
Every cosine compares two half-runs. d = cosine(1,3) - cosine(1,2), per person.
Rule: void if median within-run cosine < .3; held if 95% CI of median d is above 0; else failed."""
DATA = [
\'\'\'
''' + src[j:]
i, j = src.index("wo, wc = "), src.index("'''\nout = ")
src = src[:i] + '''def across(p, q, a, b):
    return sum(cos(u, v) for u in p[a] for v in q[b]) / 4
n = len(P)
w = [median(cos(*p[r]) for p in P) for r in ("01", "02", "03")]
b12, b13 = [across(p, p, "01", "02") for p in P], [across(p, p, "01", "03") for p in P]
o13 = [across(P[i], P[(i + 1) % n], "01", "03") for i in range(n)]
d = [a - b for a, b in zip(b13, b12)]
rng = random.Random(0)
boot = sorted(median(rng.choices(d, k=n)) for _ in range(4000))
ci = [boot[100], boot[3899]]
verdict = "void" if median(w) < 0.3 else ("held" if ci[0] > 0 else "failed")
print(json.dumps({"people": n, "within_1_2_3": [round(v, 3) for v in w],
                  "between_1_2": round(median(b12), 3), "between_1_3": round(median(b13), 3),
                  "other_person_1_3": round(median(o13), 3),
                  "diff": round(median(d), 3), "diff_ci": [round(v, 3) for v in ci],
                  "diff_positive": sum(v > 0 for v in d), "verdict": verdict}))
''' + src[j:]
exec(compile(src, here + "/waking_open_closed_build.py", "exec"), {"__file__": here + "/waking_open_closed_build.py", "__name__": "x"})
