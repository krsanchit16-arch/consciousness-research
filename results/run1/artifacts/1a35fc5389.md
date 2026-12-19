"""Imaginary-time minimisation of F=∫K/2|∇ψ|²+V(ρ) at fixed N, V=λρ²+gρ³ (μ²=0), stdlib only.
Checks (task sim-droplets): flat top at ρ0=|λ|/2g, width ∝ N^(1/d), minimum N in 2D."""
import math

K, LAM, G = 1.0, -1.0, 1.0
RHO0 = abs(LAM) / (2 * G)

def run1d(N, n=400, dx=0.25, dt=0.01, steps=20000):
    # start as a wide-ish bump
    psi = [math.exp(-((i - n / 2) * dx) ** 2 / (2 * 3.0 ** 2)) for i in range(n)]
    for it in range(steps):
        s = sum(p * p for p in psi) * dx
        psi = [p * math.sqrt(N / s) for p in psi]
        new = psi[:]
        for i in range(1, n - 1):
            lap = (psi[i - 1] - 2 * psi[i] + psi[i + 1]) / dx ** 2
            r = psi[i] ** 2
            new[i] = psi[i] - dt * (-K * lap + (2 * LAM * r + 3 * G * r * r) * psi[i])
        psi = new
    s = sum(p * p for p in psi) * dx
    return [p * p * N / s for p in psi]

def run2d(N, n=40, dx=0.5, dt=0.02, steps=3000):
    c = n / 2
    psi = [[math.exp(-(((i - c) * dx) ** 2 + ((j - c) * dx) ** 2) / (2 * 2.0 ** 2)) for j in range(n)] for i in range(n)]
    for it in range(steps):
        s = sum(p * p for row in psi for p in row) * dx * dx
        f = math.sqrt(N / s)
        psi = [[p * f for p in row] for row in psi]
        new = [row[:] for row in psi]
        for i in range(1, n - 1):
            for j in range(1, n - 1):
                lap = (psi[i - 1][j] + psi[i + 1][j] + psi[i][j - 1] + psi[i][j + 1] - 4 * psi[i][j]) / dx ** 2
                r = psi[i][j] ** 2
                new[i][j] = psi[i][j] - dt * (-K * lap + (2 * LAM * r + 3 * G * r * r) * psi[i][j])
        psi = new
    return [[p * p for p in row] for row in psi], dx

if __name__ == "__main__":
    print("rho0 =", RHO0)
    for N in (4, 8, 16):
        rho = run1d(N)
        top = max(rho)
        width = sum(rho) * 0.25 / top  # effective width = N/peak
        print(f"1D N={N:>2} peak={top:.3f} width={width:.1f} width/N={width / N:.2f} (flat top -> 1/rho0={1 / RHO0:.1f})")
    for N in (4, 10, 20, 40):
        rho, dx = run2d(N)
        top = max(max(r) for r in rho)
        mass = sum(sum(r) for r in rho) * dx * dx
        area = mass / top
        print(f"2D N={N:>2} peak={top:.3f} area={area:.1f} area/N={area / N:.2f} R~sqrt(area/pi)={math.sqrt(area / math.pi):.2f}")
