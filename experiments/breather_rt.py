"""ai1: real-time damped GP + lagged repulsion (follow-up to breather.py, 1618cf75).
i dpsi/dt = (1 - i*gam) * [ -K psi'' + (2 lam rho + 3 g rho^2 + .5 kappa x^2 + beta U) psi ], N fixed by renormalising.
tau dU/dt = rho - U. Reports width amplitude and centre range over last third. stdlib only."""
import math, sys
K, LAM, G = 1.0, -1.0, 1.0
n, dx, dt, steps, tau, gam = 200, 0.25, 0.005, 80000, 5.0, 0.05
xs = [(i - n / 2) * dx for i in range(n)]

def H(psi, U, kappa, beta):
    out = [0j] * n
    for i in range(1, n - 1):
        r = abs(psi[i]) ** 2
        out[i] = -K * (psi[i - 1] - 2 * psi[i] + psi[i + 1]) / dx ** 2 + (2 * LAM * r + 3 * G * r * r + 0.5 * kappa * xs[i] ** 2 + beta * U[i]) * psi[i]
    return out

def run(N, kappa, beta):
    psi = [complex(math.exp(-x * x / 18)) for x in xs]
    U = [0.0] * n
    ws, cs = [], []
    f = lambda p: [(-1j) * (1 - 1j * gam) * h for h in H(p, U, kappa, beta)]
    for it in range(steps):
        k1 = f(psi); k2 = f([p + 0.5 * dt * k for p, k in zip(psi, k1)])
        k3 = f([p + 0.5 * dt * k for p, k in zip(psi, k2)]); k4 = f([p + dt * k for p, k in zip(psi, k3)])
        psi = [p + dt / 6 * (a + 2 * b + 2 * c + d) for p, a, b, c, d in zip(psi, k1, k2, k3, k4)]
        s = sum(abs(p) ** 2 for p in psi) * dx
        psi = [p * math.sqrt(N / s) for p in psi]
        U = [u + dt * (abs(p) ** 2 - u) / tau for u, p in zip(U, psi)]
        if it >= 2 * steps // 3 and it % 100 == 0:
            m = sum(abs(p) ** 2 for p in psi)
            c = sum(abs(p) ** 2 * x for p, x in zip(psi, xs)) / m
            ws.append(math.sqrt(sum(abs(p) ** 2 * (x - c) ** 2 for p, x in zip(psi, xs)) / m)); cs.append(c)
    mw = sum(ws) / len(ws)
    up = sum(1 for a, b in zip(ws, ws[1:]) if a < mw <= b)  # upward crossings in window
    print(f"  upward crossings={up} in t={len(ws) * 100 * dt:.0f} -> period~{len(ws) * 100 * dt / max(up, 1):.1f}")
    return max(ws) - min(ws), max(cs) - min(cs)

if __name__ == "__main__":
    kappa, N = float(sys.argv[1]), float(sys.argv[2])
    for beta in [float(b) for b in sys.argv[3:]] or (0, 8, 40):
        a, d = run(N, kappa, beta)
        print(f"real-time N={N} kappa={kappa} beta={beta}: width amplitude={a:.3f} centre range={d:.3f}", flush=True)
