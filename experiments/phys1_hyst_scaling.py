"""Dynamic hysteresis scaling: jump delay past the fold vs sweep rate r.
dx/dt = -dF/dx + sqrt(2T) xi,  F = (x^2-1)^2 - h x,  h = h0 + r t.
Deterministic saddle-node passage theory: h_jump - h_c ∝ r^(2/3).
With noise T the jump comes early; delay shrinks and goes negative as r -> 0."""
import math, random

HC = 8 / (3 * math.sqrt(3))  # fold of 4x(x^2-1) - h on the x<0 branch
DT = 1e-3

def x_start(h):  # left-well minimum at field h
    x = -1.0
    for _ in range(200):
        x -= (4 * x * (x * x - 1) - h) / (12 * x * x - 4)
    return x

def jump(r, T, seed, h0=1.0):
    rnd = random.Random(seed)
    x, h = x_start(h0), h0
    s = math.sqrt(2 * T * DT)
    while x < 0 and h < 4:
        x += (-4 * x * (x * x - 1) + h) * DT + s * rnd.gauss(0, 1)
        h += r * DT
    return h - HC

rates = (1e-1, 3e-2, 1e-2, 3e-3, 1e-3)
det = []
for r in rates:
    d = jump(r, 0.0, 0)
    det.append((r, d))
    print(f"T=0     r={r:g}  delay={d:+.4f}", flush=True)
pts = [(math.log(r), math.log(d)) for r, d in det]
mx = sum(a for a, _ in pts) / len(pts); my = sum(b for _, b in pts) / len(pts)
slope = sum((a - mx) * (b - my) for a, b in pts) / sum((a - mx) ** 2 for a, _ in pts)
print(f"T=0 fitted exponent {slope:.3f} (theory 2/3 = 0.667)")
for T in (0.01, 0.05):
    for r in (1e-1, 1e-2, 3e-3):
        n = 10
        ds = [jump(r, T, s) for s in range(n)]
        print(f"T={T}  r={r:g}  mean delay={sum(ds)/n:+.4f}", flush=True)
