"""math2 precarious-well check. Radial 3D imaginary-time ground state, K=g=1, λ=-1 (as nc_scaling.py),
plus anchor U=½κr². Adiabatic κ decay = ground state at decreasing κ. Prediction: N<N_c(0)≈90 rms grows
~κ^{-1/4} (dissolves as κ→0); N>N_c(0) rms saturates (self-bound, survives)."""
import numpy as np
K, LAM, G, L, DR, DT, STEPS = 1.0, -1.0, 1.0, 80.0, 0.2, 0.008, 60000
r = np.arange(1, int(L/DR)) * DR

def relax(N, kap):
    u = r * np.exp(-r*r/32)
    for _ in range(STEPS):
        u *= np.sqrt(N / (4*np.pi*np.sum(u*u)*DR))
        rho = (u/r)**2
        lap = np.empty_like(u)
        lap[1:-1] = u[:-2] - 2*u[1:-1] + u[2:]
        lap[0] = -2*u[0] + u[1]
        lap[-1] = u[-2] - 2*u[-1]
        u = u - DT*(-K*lap/DR**2 + (2*LAM*rho + 3*G*rho*rho + 0.5*kap*r*r)*u)
    return np.sqrt(np.sum(u*u*r*r)/np.sum(u*u))

for N in (40, 200):
    out = [f"k={k:g}:{relax(N, k):.2f}" for k in (1e-1, 1e-2, 1e-3, 1e-4)]
    print(f"N={N} rms ->", " ".join(out), flush=True)
