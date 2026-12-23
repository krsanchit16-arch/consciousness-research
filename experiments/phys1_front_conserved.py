"""Front growth: no conservation (Allen-Cahn) vs global conservation (Rubinstein-Sternberg).
du/dt = u_xx + u - u^3 + h - mu(t); mu=0 (free) or mu=mean(u - u^3 + h) (fixed total = fixed N analogue).
Seed: nucleus u=+1 of width 20 in u=-1 background, h>0 favours +1. Report domain width vs time."""
import numpy as np

def run(conserved, h=0.2, L=2000, dx=0.5, dt=0.05, T=600.0, W0=20.0):
    n = int(L / dx)
    x = (np.arange(n) - n / 2) * dx
    u = np.where(np.abs(x) < W0 / 2, 1.0, -1.0)
    out = []
    steps = int(T / dt)
    for s in range(steps + 1):
        if s % int(100 / dt) == 0:
            out.append((s * dt, dx * np.sum(u > 0)))
        lap = (np.roll(u, 1) + np.roll(u, -1) - 2 * u) / dx**2
        f = u - u**3 + h
        mu = f.mean() if conserved else 0.0
        u = u + dt * (lap + f - mu)
    return out

for c in (False, True):
    print("conserved" if c else "free     ", " ".join(f"t={t:.0f}:W={w:.0f}" for t, w in run(c)))
