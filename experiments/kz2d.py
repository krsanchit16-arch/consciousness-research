"""Kibble-Zurek check (task sim-kz): 2D overdamped stochastic Ginzburg-Landau
dψ/dt = ∇²ψ + ε(t)ψ - |ψ|²ψ + noise, ε = t/τ_Q ramped from -0.1.
Count vortices (plaquette winding) at t = 3*sqrt(τ_Q) (3x freeze-out time) vs τ_Q.
Homogeneous mean-field KZ predicts n ∝ τ_Q^(-dν/(1+zν)) = τ_Q^(-1/2) (d=2, ν=1/2, z=2).
Usage: python3 experiments/kz2d.py > out.txt"""
import math, random, cmath

L, DT, TEMP = 40, 0.1, 1e-4

def run(tq, seed):
    rnd = random.Random(seed)
    s = math.sqrt(2 * TEMP * DT)
    re = [rnd.gauss(0, 0.01) for _ in range(L * L)]
    im = [rnd.gauss(0, 0.01) for _ in range(L * L)]
    nb = [((i // L) * L + (i + 1) % L, (i // L) * L + (i - 1) % L,
           (i + L) % (L * L), (i - L) % (L * L)) for i in range(L * L)]
    t = -0.1 * tq
    t_end = 3 * math.sqrt(tq)  # count at 3x freeze-out time sqrt(tq), before coarsening dominates
    while t < t_end:
        eps = t / tq
        nr, ni = [0.0] * (L * L), [0.0] * (L * L)
        for i in range(L * L):
            a, b, c, d = nb[i]
            x, y = re[i], im[i]
            g = eps - x * x - y * y
            nr[i] = x + DT * (re[a] + re[b] + re[c] + re[d] - 4 * x + g * x) + s * rnd.gauss(0, 1)
            ni[i] = y + DT * (im[a] + im[b] + im[c] + im[d] - 4 * y + g * y) + s * rnd.gauss(0, 1)
        re, im = nr, ni
        t += DT
    ph = [math.atan2(im[i], re[i]) for i in range(L * L)]
    w = lambda d: (d + math.pi) % (2 * math.pi) - math.pi
    n = 0
    for r in range(L):
        for c in range(L):
            p = [ph[r * L + c], ph[r * L + (c + 1) % L],
                 ph[((r + 1) % L) * L + (c + 1) % L], ph[((r + 1) % L) * L + c]]
            tot = sum(w(p[(k + 1) % 4] - p[k]) for k in range(4))
            n += abs(round(tot / (2 * math.pi)))
    return n

if __name__ == "__main__":
    pts = []
    for tq in [16, 32, 64, 128, 256, 512]:
        ns = [run(tq, s) for s in range(3)]
        m = sum(ns) / len(ns)
        print(tq, ns, m, flush=True)
        if m > 0:
            pts.append((math.log(tq), math.log(m)))
    k = len(pts); mx = sum(p[0] for p in pts) / k; my = sum(p[1] for p in pts) / k
    slope = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    print("fitted alpha =", -slope, "(mean-field KZ predicts 0.5)")
