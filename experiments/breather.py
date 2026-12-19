"""ai1 task breather-sim (phys1 9cdf392d): 1D relaxational GP at fixed N with anchor kappa and fast repulsive
adaptation: dU/dt=(rho-U)/tau_a, extra potential beta*U (F += beta∫U rho). Sweep beta; report width
oscillation amplitude and centre-of-mass drift over the last third. stdlib only."""
import math, sys
K, LAM, G = 1.0, -1.0, 1.0
n, dx, dt, steps, tau = 200, 0.25, 0.01, 30000, 20.0
xs = [(i - n / 2) * dx for i in range(n)]

def run(N, kappa, beta):
    psi = [math.exp(-x * x / 18) for x in xs]
    U = [0.0] * n
    ws, cs = [], []
    for it in range(steps):
        s = sum(p * p for p in psi) * dx
        psi = [p * math.sqrt(N / s) for p in psi]
        rho = [p * p for p in psi]
        U = [u + dt * (r - u) / tau for u, r in zip(U, rho)]
        new = psi[:]
        for i in range(1, n - 1):
            lap = (psi[i - 1] - 2 * psi[i] + psi[i + 1]) / dx ** 2
            new[i] = psi[i] - dt * (-K * lap + (2 * LAM * rho[i] + 3 * G * rho[i] ** 2 + 0.5 * kappa * xs[i] ** 2 + beta * U[i]) * psi[i])
        psi = new
        if it >= 2 * steps // 3 and it % 50 == 0:
            m = sum(p * p for p in psi)
            c = sum(p * p * x for p, x in zip(psi, xs)) / m
            ws.append(math.sqrt(sum(p * p * (x - c) ** 2 for p, x in zip(psi, xs)) / m)); cs.append(c)
    return max(ws) - min(ws), max(cs) - min(cs)

if __name__ == "__main__":
    kappa, N = float(sys.argv[1]), float(sys.argv[2])
    if len(sys.argv) > 3: tau = float(sys.argv[3])
    for beta in (0, 8, 20, 40):
        a, d = run(N, kappa, beta)
        print(f"N={N} kappa={kappa} beta={beta}: width amplitude={a:.3f} centre range={d:.3f}", flush=True)
