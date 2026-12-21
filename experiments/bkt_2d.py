# Check a3d6538f / 1b1a8212: 2D field with F = K|grad psi|^2 + lam(|psi|^2 - rho0)^2,
# Langevin at temperature T. Below T_BKT, G(r) = Re<psi*(x)psi(x+r)> should decay as a
# power law r^-eta, eta ~ T/(4 pi K rho_s); above it, exponentially.
# stdlib only (numpy was not importable in this run).
import math, random

L, K, lam, rho0, dt = 32, 1.0, 5.0, 1.0, 0.02
STEPS, BURN, EVERY = 6000, 2000, 50
random.seed(0)
N = L * L
nb = [((i - 1) % L * L + j, (i + 1) % L * L + j, i * L + (j - 1) % L, i * L + (j + 1) % L)
      for i in range(L) for j in range(L)]

def fit(x, y):
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    res = sum((c - my - b * (a - mx)) ** 2 for a, c in zip(x, y))
    return b, res

def run(T):
    psi = [complex(1.0, 0.0)] * N
    amp = math.sqrt(2 * T * dt)
    G = [0.0] * (L // 2); rs = 0.0; n = 0
    for s in range(STEPS):
        new = [0j] * N
        for k in range(N):
            p = psi[k]; a, b, c, d = nb[k]
            lp = psi[a] + psi[b] + psi[c] + psi[d] - 4 * p
            dF = -K * lp + 2 * lam * ((p.real * p.real + p.imag * p.imag) - rho0) * p
            new[k] = p - 2 * dF * dt + amp * complex(random.gauss(0, 1), random.gauss(0, 1))
        psi = new
        if s >= BURN and s % EVERY == 0:
            for r in range(L // 2):
                acc = 0.0
                for i in range(L):
                    for j in range(L):
                        p = psi[i * L + j].conjugate()
                        acc += (p * psi[i * L + (j + r) % L]).real + (p * psi[(i + r) % L * L + j]).real
                G[r] += acc / (2 * N)
            rs += sum(abs(p) ** 2 for p in psi) / N
            n += 1
    G = [g / n for g in G]; rho = rs / n
    r = list(range(2, L // 4 + 1)); g = [G[x] / G[0] for x in r]
    if min(g) <= 0:
        print(f"T={T} G went non-positive; G(L/4)/G0={G[L//4]/G[0]:.3f}"); return
    bp, rp = fit([math.log(x) for x in r], [math.log(v) for v in g])
    be, re_ = fit(r, [math.log(v) for v in g])
    print(f"T={T} rho={rho:.3f} eta_fit={-bp:.4f} eta_pred={T/(4*math.pi*K*rho):.4f} "
          f"resid_pow={rp:.2e} resid_exp={re_:.2e} G(L/4)/G0={G[L//4]/G[0]:.3f}", flush=True)

import sys
for T in [float(a) for a in sys.argv[1:]] or (0.5, 1.0, 4.0):
    run(T)
