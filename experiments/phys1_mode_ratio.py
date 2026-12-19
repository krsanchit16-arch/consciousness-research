"""Check for aabf1192: anchored 1D GP field, i ψ_t = -½ψ_xx + ½x²ψ + g|ψ|²ψ (ω0=1, N=1 norm).
Dipole (centre) mode should be exactly ω0 (Kohn); breathing (width) mode 2ω0 at g=0, √3ω0 in
Thomas-Fermi (large g). Stdlib only: finite differences + RK4."""
import math

L, M = 24.0, 240
dx = L / M
X = [-L / 2 + (i + 0.5) * dx for i in range(M)]

def H(psi, g):
    out = []
    for i in range(M):
        l = psi[i - 1] if i > 0 else 0j
        r = psi[i + 1] if i < M - 1 else 0j
        lap = (l - 2 * psi[i] + r) / dx**2
        out.append(-0.5 * lap + (0.5 * X[i]**2 + g * abs(psi[i])**2) * psi[i])
    return out

def norm(psi):
    s = math.sqrt(sum(abs(p)**2 for p in psi) * dx)
    return [p / s for p in psi]

def ground(g, steps=6000, dt=0.002):
    psi = norm([complex(math.exp(-x * x / 2)) for x in X])
    for _ in range(steps):
        h = H(psi, g)
        psi = norm([p - dt * q for p, q in zip(psi, h)])
    return psi

def rk4(psi, g, dt):
    f = lambda y: [-1j * q for q in H(y, g)]
    k1 = f(psi); k2 = f([p + dt / 2 * k for p, k in zip(psi, k1)])
    k3 = f([p + dt / 2 * k for p, k in zip(psi, k2)]); k4 = f([p + dt * k for p, k in zip(psi, k3)])
    return [p + dt / 6 * (a + 2 * b + 2 * c + d) for p, a, b, c, d in zip(psi, k1, k2, k3, k4)]

def freq(series, dt):
    m = sum(series) / len(series)
    z = [i for i in range(1, len(series)) if (series[i - 1] - m) * (series[i] - m) < 0]
    return math.pi * (len(z) - 1) / ((z[-1] - z[0]) * dt)

def interp(psi, s, shift):  # psi(s*(x-shift)), linear interpolation
    out = []
    for x in X:
        u = (s * (x - shift) + L / 2) / dx - 0.5
        i = int(math.floor(u)); t = u - i
        a = psi[i] if 0 <= i < M else 0j; b = psi[i + 1] if 0 <= i + 1 < M else 0j
        out.append(a * (1 - t) + b * t)
    return norm(out)

dt, T = 0.002, 20.0
for g in (0.0, 30.0):
    psi0 = ground(g)
    res = {}
    for name, s, sh in (("dipole", 1.0, 0.3), ("breath", 1.05, 0.0)):
        psi = interp(psi0, s, sh); ser = []
        for n in range(int(T / dt)):
            rho = [abs(p)**2 for p in psi]
            ser.append(sum(r * x for r, x in zip(rho, X)) * dx if name == "dipole"
                       else sum(r * x * x for r, x in zip(rho, X)) * dx)
            psi = rk4(psi, g, dt)
        # breathing: <x²> oscillates at ω_B; dipole: <x> at ω0
        res[name] = freq(ser, dt)
    print(f"g={g}: ω_dipole={res['dipole']:.3f} ω_breath={res['breath']:.3f} ratio={res['breath']/res['dipole']:.3f}", flush=True)
