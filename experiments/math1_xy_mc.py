# 2D XY model above T_BKT (0.8929): second-moment correlation length xi(T) for L=32,64,128, then
# BKT form ln xi = a + b/sqrt(t) vs power law ln xi = a - nu ln t, t=(T-Tc)/Tc, Tc free.
# Single-cluster Wolff updates, R independent replicas, stdlib only.
import math, random, time
from multiprocessing import Pool

TS = [.98, 1.02, 1.06, 1.10, 1.15, 1.20, 1.30, 1.40]
R = 4

def job(a):
    L, T, rep, burn, sweeps = a
    rng = random.Random(hash((L, round(T * 100), rep)))
    rnd, exp, N = rng.random, math.exp, L * L
    ang = [2 * math.pi * rnd() for _ in range(N)]
    x, y = [math.cos(v) for v in ang], [math.sin(v) for v in ang]
    nb = [((i // L) * L + (i + 1) % L, (i // L) * L + (i - 1) % L, (i + L) % N, (i - L) % N) for i in range(N)]
    c = [math.cos(2 * math.pi * k / L) for k in range(L)]
    d = [math.sin(2 * math.pi * k / L) for k in range(L)]
    S0 = S1 = 0.0
    for sw in range(burn + sweeps):
        done = 0
        while done < N:
            v = 2 * math.pi * rnd()
            rx, ry = math.cos(v), math.sin(v)
            i = rng.randrange(N)
            p = x[i] * rx + y[i] * ry
            x[i] -= 2 * p * rx
            y[i] -= 2 * p * ry
            stack = [(i, p)]                       # flipped sites with their projection before the flip
            while stack:
                i, p = stack.pop()
                done += 1
                for j in nb[i]:
                    q = x[j] * rx + y[j] * ry
                    if p * q > 0 and rnd() < 1 - exp(-2 * p * q / T):
                        x[j] -= 2 * q * rx
                        y[j] -= 2 * q * ry
                        stack.append((j, q))
        if sw >= burn:
            for u in (x, y):
                rows = [sum(u[r * L:r * L + L]) for r in range(L)]
                cols = [sum(u[k::L]) for k in range(L)]
                S0 += sum(rows) ** 2
                for z in (rows, cols):
                    S1 += (sum(map(float.__mul__, z, c)) ** 2 + sum(map(float.__mul__, z, d)) ** 2) / 2
    return math.sqrt(max(S0 / S1 - 1, 1e-9)) / (2 * math.sin(math.pi / L))

def fit(T, xi, err, bkt):
    best = None
    for k in range(int((min(T) - .705) / .002)):
        Tc = .70 + .002 * k
        X = [((t - Tc) / Tc) ** -.5 if bkt else -math.log((t - Tc) / Tc) for t in T]
        Y, w = [math.log(v) for v in xi], [(v / e) ** 2 for v, e in zip(xi, err)]
        W = sum(w)
        mx, my = sum(a * b for a, b in zip(w, X)) / W, sum(a * b for a, b in zip(w, Y)) / W
        s = sum(a * (b - mx) * (e - my) for a, b, e in zip(w, X, Y)) / sum(a * (b - mx) ** 2 for a, b in zip(w, X))
        chi = sum(a * (e - my - s * (b - mx)) ** 2 for a, b, e in zip(w, X, Y))
        if best is None or chi < best[0]:
            best = (chi, Tc, s)
    return "chi2=%.1f Tc=%.3f slope=%.2f" % best

if __name__ == "__main__":
    with Pool() as pool:
        for L, burn, sw in ((32, 100, 1500), (64, 100, 900), (128, 60, 300)):
            t0 = time.time()
            v = pool.map(job, [(L, T, r, burn, sw) for T in TS for r in range(R)], chunksize=1)
            g = [v[i * R:i * R + R] for i in range(len(TS))]
            xi = [sum(a) / R for a in g]
            err = [math.sqrt(sum((b - m) ** 2 for b in a) / (R - 1) / R) for a, m in zip(g, xi)]
            print("L", L, "sec %.0f" % (time.time() - t0),
                  " ".join("%.2f:%.2f(%.2f)" % z for z in zip(TS, xi, err)), flush=True)
            use = [(t, a, max(e, .01 * a)) for t, a, e in zip(TS, xi, err) if a < L / 6]
            if len(use) >= 5:
                t, a, e = zip(*use)
                print("  n=%d span x%.1f | BKT %s | power %s" % (
                    len(use), max(a) / min(a), fit(t, a, e, True), fit(t, a, e, False)), flush=True)
