# Check 9aad9e81: if the amplitude (rho) transition is first-order, does the phase exponent eta
# stay well below 1/4 up to the loss of order, then jump? 2D Langevin, F = K|grad psi|^2 + V(rho),
# V = a rho - 2 rho^2 + rho^3 (mean-field coexistence a=1, spinodal a=4/3). Start ordered at each a.
# stdlib only: numpy import failed in this agent's shell (ModuleNotFoundError).
import math, random, sys

L, K, T, dt = 24, 1.0, 0.3, 0.02
STEPS, BURN, EVERY = 6000, 2000, 50
random.seed(1)
N = L * L
nb = [((i - 1) % L * L + j, (i + 1) % L * L + j, i * L + (j - 1) % L, i * L + (j + 1) % L)
      for i in range(L) for j in range(L)]

def run(a):
    psi = [complex(1.0, 0.0)] * N
    amp = math.sqrt(2 * T * dt)
    G = [0.0] * (L // 2); rho = 0.0; n = 0
    for s in range(STEPS):
        new = [0j] * N
        for k in range(N):
            p = psi[k]; i1, i2, i3, i4 = nb[k]
            r2 = p.real * p.real + p.imag * p.imag
            dF = -K * (psi[i1] + psi[i2] + psi[i3] + psi[i4] - 4 * p) + (a - 4 * r2 + 3 * r2 * r2) * p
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
            rho += sum(abs(p) ** 2 for p in psi) / N; n += 1
    G = [g / n for g in G]; rho /= n
    rs = list(range(2, L // 4 + 1)); g = [G[r] / G[0] for r in rs]
    if min(g) <= 0:
        print(f"a={a:.2f} rho={rho:.3f} disordered (G<=0 by r={L//4})", flush=True); return
    x = [math.log(r) for r in rs]; y = [math.log(v) for v in g]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    eta = -sum((u - mx) * (v - my) for u, v in zip(x, y)) / sum((u - mx) ** 2 for u in x)
    print(f"a={a:.2f} rho={rho:.3f} eta={eta:.4f} eta_sw={T/(4*math.pi*K*rho):.4f} "
          f"G(L/4)/G0={G[L//4]/G[0]:.3f}", flush=True)

for a in [float(v) for v in sys.argv[1:]] or (0.5, 0.9, 1.1, 1.3):
    run(a)
