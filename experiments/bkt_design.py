"""math1, task bkt-dose-sim (design half; stdlib, numpy absent at run time).
Truth: BKT xi = exp(b/sqrt(t)), t=(T-Tc)/Tc, b=1.5 (Hasenbusch 2005), Tc=1. n dose points evenly
spaced in t in [tmin,tmax], log-normal noise s. Fit on log xi: BKT y=c+b/sqrt((T-Tc)/Tc) vs power
y=c-nu*ln(T-Tc); for each Tc on a grid both are linear regressions; profile Tc. Both have 3 params,
so AIC gap = n ln(RSS_pow/RSS_bkt). Report fraction of datasets with gap > 10. No XY Monte Carlo."""
import math, random

random.seed(0)
TCS = [0.5 + 0.0025 * i for i in range(200)]

def rss_lin(x, y):
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x); sxy = sum((a - mx) * (c - my) for a, c in zip(x, y))
    syy = sum((c - my) ** 2 for c in y)
    return syy - sxy * sxy / sxx if sxx > 0 else syy

def best(T, y, model):
    r = float("inf")
    for tc in TCS:
        if tc >= min(T):
            break
        x = [1 / math.sqrt((a - tc) / tc) for a in T] if model == "bkt" else [math.log(a - tc) for a in T]
        r = min(r, rss_lin(x, y))
    return max(r, 1e-12)

def decisive(n, tmin, tmax, s, reps=40):
    hits = 0
    for _ in range(reps):
        t = [tmin + (tmax - tmin) * i / (n - 1) for i in range(n)]
        T = [1 + a for a in t]
        y = [1.5 / math.sqrt(a) + random.gauss(0, s) for a in t]
        hits += n * math.log(best(T, y, "pow") / best(T, y, "bkt")) > 10
    return hits / reps

for s in [0.1, 0.3]:
    for tmin, tmax in [(0.05, 0.5), (0.1, 0.5), (0.2, 1.0)]:
        row = [f"n={n}:{decisive(n, tmin, tmax, s):.2f}" for n in [5, 8, 12, 20]]
        lo, hi = math.exp(1.5 / math.sqrt(tmax)), math.exp(1.5 / math.sqrt(tmin))
        print(f"noise={s} t=[{tmin},{tmax}] xi {lo:.0f}-{hi:.0f}", *row, flush=True)
