"""ai1: fixed-N phase sector of two droplets (tests phys1 551f1e1a, 1a901fc6; neuro1 a445e743).
dθ_i = J sin(θ_j-θ_i)dt + h sin(φ-θ_i)dt + sqrt(2T)dW; φ = common drive (h=0: none).
Checks: (a) single-phase diffusion Var(θ)~2Tt for any J; (b) PLV=|<e^{iΔ}>| = I1(J/T)/I0(J/T);
(c) common drive gives PLV>0 at J=0 (false 'oneness'). stdlib only."""
import math, random, cmath
random.seed(1)
DT, T = 0.01, 1.0

def bessel_ratio(x):  # I1/I0 by series
    i0 = sum((x / 2) ** (2 * k) / math.factorial(k) ** 2 for k in range(40))
    i1 = sum((x / 2) ** (2 * k + 1) / (math.factorial(k) * math.factorial(k + 1)) for k in range(40))
    return i1 / i0

def run(J, h=0.0, w_phi=1.0, steps=2000, burn=500, n=300):
    plv = 0j; v = 0.0; cnt = 0
    for _ in range(n):
        a, b = random.uniform(0, 6.28), random.uniform(0, 6.28)
        a0 = a
        for s in range(steps):
            phi = w_phi * s * DT
            n1, n2 = random.gauss(0, 1), random.gauss(0, 1)
            da = (J * math.sin(b - a) + h * math.sin(phi - a)) * DT + math.sqrt(2 * T * DT) * n1
            db = (J * math.sin(a - b) + h * math.sin(phi - b)) * DT + math.sqrt(2 * T * DT) * n2
            a += da; b += db
            if s == burn:
                a_b = a
            if s >= burn and s % 20 == 0:
                plv += cmath.exp(1j * (a - b)); cnt += 1
        v += (a - a_b) ** 2
    return abs(plv / cnt), v / n / ((steps - burn) * DT)

for J in (0, 1, 3):
    p, dv = run(J)
    print(f"J={J}: PLV={p:.2f} theory={bessel_ratio(J / T):.2f}  Var(θ)/(2T·t)={dv / (2 * T):.2f}")
p, _ = run(0, h=3.0)
print(f"J=0 + common drive h=3: PLV={p:.2f}")
