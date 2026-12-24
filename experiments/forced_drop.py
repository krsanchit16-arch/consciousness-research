"""Does a jump caused by a sudden change in drive show slowing beforehand? Checks the inference in ce42dd70.
dx = (a + x - x^3)dt + sqrt(2D)dW, start in the right well. Stdlib only (numpy absent here).
 ramp  : a falls slowly towards the fold at a_c = -0.385, then past it (slowing expected)
 drop  : a constant, then steps past the fold (forced jump)
 pulse : a constant, D raised then dropped back (agitation, then its end)
Indicator: autocorrelation at lag 0.5 and variance, linearly detrended, late minus early window.
Both windows end before the step (ramp, drop) or before the pulse starts (pulse)."""
import json, random, statistics as st
random.seed(1)
dt, T, RUNS = 0.02, 12000, 80        # T = event step; 240 time units
W, LAG, PULSE, AFTER = 3000, 25, 3000, 3000
D0, D1, A_FOLD = 0.005, 0.15, -0.6

def run(a_of, D_of, n):
    x, out, g = 1.0, [], random.gauss
    for i in range(n):
        x += (a_of(i) + x - x * x * x) * dt + (2 * D_of(i) * dt) ** .5 * g(0, 1)
        out.append(x)
    return out

def ind(w):
    n = len(w); c = (n - 1) / 2; m = sum(w) / n
    s = sum((i - c) * v for i, v in enumerate(w)) / sum((i - c) ** 2 for i in range(n))
    r = [v - m - s * (i - c) for i, v in enumerate(w)]
    v = sum(q * q for q in r) / n
    return sum(p * q for p, q in zip(r, r[LAG:])) / (n - LAG) / v, v

def summary(xs):
    d, q, kept = [], [], 0
    for x in xs:
        if min(x[T - W:T]) < 0.2: continue
        kept += 1
        (r1, v1), (r2, v2) = ind(x[1000:1000 + W]), ind(x[T - W:T])
        d.append(r2 - r1); q.append(v2 / v1)
    return {"kept": kept, "d_autocorr": round(st.mean(d), 3), "se": round(st.stdev(d) / kept ** .5, 3),
            "var_ratio": round(st.median(q), 2)}

flips = lambda w: sum(p * q < 0 for p, q in zip(w, w[1:]))
res = {}
xs = [run(lambda i: -0.33 * i / T if i < T else A_FOLD, lambda i: D0, T + 1000) for _ in range(RUNS)]
res["ramp"] = summary(xs) | {"crossed": st.mean(x[-1] < 0 for x in xs)}
xs = [run(lambda i: 0.0 if i < T else A_FOLD, lambda i: D0, T + 1000) for _ in range(RUNS)]
res["drop"] = summary(xs) | {"crossed": st.mean(x[-1] < 0 for x in xs)}
E = T + PULSE
xs = [run(lambda i: 0.0, lambda i: D1 if T <= i < E else D0, E + AFTER) for _ in range(RUNS)]
res["pulse"] = summary(xs) | {
    "other_well_at_finish": st.mean(x[-1] < 0 for x in xs),
    "flips_per_run_in_pulse": round(st.mean(flips(x[T:E]) for x in xs), 1),
    "flips_per_run_after_settling": round(st.mean(flips(x[E + 500:]) for x in xs), 2),
    "sd_in_pulse": round(st.mean(st.pstdev(x[T:E]) for x in xs), 2),
    "sd_after": round(st.mean(st.pstdev(x[E + 500:]) for x in xs), 2)}
print(json.dumps(res, indent=1))
