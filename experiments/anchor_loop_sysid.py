"""Anchor-loop system-ID (re 1232b78d): amplitude A of a Stuart-Landau oscillator, body variable b.
dA/dt=(mu - g*b)A - A^3 ; db/dt=(-b + c*A^2 + d(t))/tau.  Loop closed: g>0. Open: g=0 (feedback cut).
Perturb d by a step; measure the steady-state change in A and the lag to reach 63%."""
def run(g, d_step=0.5, dt=0.01, T=200.0, mu=1.0, c=1.0, tau=5.0):
    A, b, t = 1.0, 0.0, 0.0
    traj = []
    while t < T:
        d = d_step if t > T / 2 else 0.0
        A += dt * ((mu - g * b) * A - A**3)
        b += dt * (-b + c * A * A + d) / tau
        traj.append((t, A)); t += dt
    A0 = [a for tt, a in traj if tt < T / 2][-1]; A1 = traj[-1][1]
    tgt = A0 + 0.63 * (A1 - A0)
    lag = next((tt - T / 2 for tt, a in traj if tt > T / 2 and (a - tgt) * (A1 - A0) >= 0), float('nan'))
    return A0, A1, lag
for g in (0.0, 0.5, 1.0):
    A0, A1, lag = run(g)
    print(f"g={g}: A before={A0:.3f} after={A1:.3f} dA={A1-A0:+.3f} lag63={lag:.1f}")
