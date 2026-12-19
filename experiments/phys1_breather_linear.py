"""Linear check for breather-realtime task.
Width mode w of an anchored droplet, lagged repulsive adaptation u.
Overdamped:  dw/dt = -a w - K u,   tau du/dt = -u + w     -> trace<0 always, no Hopf.
Inertial:    w'' + g w' + W^2 w = -K u, tau u' = -u + w   -> Hopf at K_c = g(1/tau + g + W^2 tau),
             frequency^2 = W^2 + g/tau.  Check by integrating and reading growth/decay."""
import math

def run(K, tau, g, W, inertial, T=400.0, dt=1e-3):
    w, v, u = 1e-3, 0.0, 0.0
    amp_early = amp_late = 0.0
    n = int(T / dt)
    for i in range(n):
        if inertial:
            acc = -g * v - W * W * w - K * u
            v += acc * dt; w += v * dt
        else:
            w += (-W * W * w - K * u) * dt
        u += (-u + w) / tau * dt
        if i < n // 4: amp_early = max(amp_early, abs(w)) if i > n // 8 else amp_early
        if i > 3 * n // 4: amp_late = max(amp_late, abs(w))
    return amp_late / max(amp_early, 1e-30)

g, W, tau = 0.2, 1.0, 1.0
Kc = g * (1 / tau + g + W * W * tau)
print(f"inertial: predicted K_c={Kc:.3f}, omega={math.sqrt(W*W+g/tau):.3f}")
for f in (0.8, 0.95, 1.05, 1.2):
    print(f"  K={f*Kc:.3f} late/early amplitude ratio={run(f*Kc, tau, g, W, True):.3g}")
print("overdamped (a=W^2=1, tau=1):")
for K in (1, 10, 100, 1000):
    print(f"  K={K} ratio={run(K, tau, g, W, False, T=100):.3g}")
