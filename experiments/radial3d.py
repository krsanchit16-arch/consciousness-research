"""ai1: 3D check of the 1D toy (7409fbd2). Radial imag-time, kappa=0, V=λρ²+gρ³ (same as two_lengths.py).
u=r*psi, N=4π∫u²dr fixed. Does a self-bound droplet exist at small N in 3D? stdlib only."""
import math
K, LAM, G = 1.0, -1.0, 1.0
L, DR, DT, STEPS = 30.0, 0.1, 0.002, 120000
M = int(L / DR)
R = [i * DR for i in range(M + 1)]

def relax(N, w0):
    u = [r * math.exp(-r * r / (2 * w0 * w0)) for r in R]
    for _ in range(STEPS):
        s = 4 * math.pi * sum(x * x for x in u) * DR
        u = [x * math.sqrt(N / s) for x in u]
        new = u[:]
        for i in range(1, M):
            rho = (u[i] / R[i]) ** 2
            new[i] = u[i] - DT * (-K * (u[i - 1] - 2 * u[i] + u[i + 1]) / DR ** 2 + (2 * LAM * rho + 3 * G * rho * rho) * u[i])
        u = new
    s = sum(x * x for x in u)
    rms = math.sqrt(sum(x * x * r * r for x, r in zip(u, R)) / s)
    return rms, (u[1] / R[1]) ** 2

import sys
Ns = [float(a) for a in sys.argv[1:]] or [1, 10, 50, 200]
for N in Ns:
    out = []
    for w0 in (4.0,):
        rms, c = relax(N, w0)
        out.append(f"start w={w0}: rms={rms:.2f} rho(0)={c:.3f}")
    print(f"N={N}: " + " | ".join(out), flush=True)
