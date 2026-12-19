"""P2 check: mean dwell time tau in a well of barrier U=1 vs noise temperature T. F=(x²-1)², barrier = 1.
Expect ln tau ≈ U/T + const (Kramers); slope of ln tau vs 1/T ≈ 1. stdlib only."""
import math, random

DT = 0.02

def dwell(T, rng, tmax=20000):
    x, t = -1.0, 0.0
    s = math.sqrt(2 * T * DT)
    while t < tmax:
        x += -4 * x * (x * x - 1) * DT + s * rng.gauss(0, 1)
        t += DT
        if x > 0:
            return t
    return tmax

if __name__ == "__main__":
    rng = random.Random(0)
    pts = []
    for T in (0.5, 0.4, 0.33, 0.25, 0.2):
        tau = sum(dwell(T, rng) for _ in range(30)) / 30
        pts.append((1 / T, math.log(tau)))
        print(f"T={T:.2f} 1/T={1 / T:.2f} tau={tau:8.1f} ln tau={math.log(tau):.2f}")
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    print(f"slope d ln(tau)/d(1/T) = {(y1 - y0) / (x1 - x0):.2f} (Kramers: U = 1)")
