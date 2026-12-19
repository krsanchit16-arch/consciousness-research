"""Check P1 (Bhattacharyya for Gaussians) and P5 (OU stationary width). stdlib only."""
import math, random

def bc_numeric(d, ra, rb, n=20000, L=40.0):
    h = 2 * L / n; s = 0.0
    for k in range(n):
        x = -L + (k + .5) * h
        pa = math.exp(-x * x / (2 * ra * ra)) / math.sqrt(2 * math.pi) / ra
        pb = math.exp(-(x - d) ** 2 / (2 * rb * rb)) / math.sqrt(2 * math.pi) / rb
        s += math.sqrt(pa * pb) * h
    return -math.log(s)

def bc_formula(d, ra, rb, dim=1):
    return d * d / (4 * (ra * ra + rb * rb)) + 0.5 * dim * math.log((ra * ra + rb * rb) / (2 * ra * rb))

for d, ra, rb in [(1, 1, 1), (2, 0.5, 3), (0, 1, 4)]:
    print("BC 1D", d, ra, rb, round(bc_numeric(d, ra, rb), 6), round(bc_formula(d, ra, rb), 6))

# OU: dx = -k x dt + sqrt(2D) dW  -> Var = D/k, autocorrelation time 1/k
def ou(k, D, dt=1e-3, steps=400000, seed=1):
    r = random.Random(seed); x = 0.0; xs = []
    for _ in range(steps):
        x += -k * x * dt + math.sqrt(2 * D * dt) * r.gauss(0, 1); xs.append(x)
    xs = xs[steps // 10:]; m = sum(xs) / len(xs)
    var = sum((v - m) ** 2 for v in xs) / len(xs)
    lag = int(0.2 / dt)  # lag-0.2 autocorrelation; theory exp(-0.2 k)
    c = sum((xs[i] - m) * (xs[i + lag] - m) for i in range(len(xs) - lag)) / (len(xs) - lag) / var
    return var, c

for k, D in [(4, 4), (1, 1)]:  # same width R^2 = 1, two routes
    var, c = ou(k, D)
    print(f"OU k={k} D={D}: var={var:.3f} (D/k={D/k}), acf(0.2)={c:.3f} (exp(-0.2k)={math.exp(-0.2*k):.3f})")
