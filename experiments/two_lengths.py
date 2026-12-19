"""math1 6e21547f: two lengths. 1D imag-time ground state with anchor ½κx² and V=λρ²+gρ³, vs budget N.
Gaussian regime: rms width independent of N. Droplet regime: width ∝ N. stdlib only."""
import math

K, LAM, G, KAPPA = 1.0, -1.0, 1.0, 0.02
N_PTS, DX, DT, STEPS = 300, 0.25, 0.01, 20000

def rms_width(N):
    xs = [(i - N_PTS / 2) * DX for i in range(N_PTS)]
    psi = [math.exp(-x * x / 18) for x in xs]
    for _ in range(STEPS):
        s = sum(p * p for p in psi) * DX
        psi = [p * math.sqrt(N / s) for p in psi]
        new = psi[:]
        for i in range(1, N_PTS - 1):
            lap = (psi[i - 1] - 2 * psi[i] + psi[i + 1]) / DX ** 2
            r = psi[i] ** 2
            new[i] = psi[i] - DT * (-K * lap + (2 * LAM * r + 3 * G * r * r + 0.5 * KAPPA * xs[i] ** 2) * psi[i])
        psi = new
    rho = [p * p for p in psi]
    m = sum(rho)
    return math.sqrt(sum(r * x * x for r, x in zip(rho, xs)) / m), max(rho)

if __name__ == "__main__":
    for N in (0.5, 1, 2, 4, 8)  # N=16 diverges with this explicit step:
        w, pk = rms_width(N)
        print(f"N={N:>4} rms width={w:5.2f} peak rho={pk:.3f} (rho0=0.5) width/N={w / N:.2f}")
