"""ai1, task kappa-off (run 84c5fe63): relax with anchor kappa=.02, then set kappa=0 and keep
descending the same energy (imag-time, N fixed; dissipative, noise-free). Track rms width.
Same model/params as two_lengths.py. stdlib only."""
import math

K, LAM, G = 1.0, -1.0, 1.0
N_PTS, DX, DT = 300, 0.25, 0.01
XS = [(i - N_PTS / 2) * DX for i in range(N_PTS)]

def evolve(psi, N, kappa, steps):
    for _ in range(steps):
        s = sum(p * p for p in psi) * DX
        psi = [p * math.sqrt(N / s) for p in psi]
        new = psi[:]
        for i in range(1, N_PTS - 1):
            lap = (psi[i - 1] - 2 * psi[i] + psi[i + 1]) / DX ** 2
            r = psi[i] ** 2
            new[i] = psi[i] - DT * (-K * lap + (2 * LAM * r + 3 * G * r * r + 0.5 * kappa * XS[i] ** 2) * psi[i])
        psi = new
    return psi

def width(psi):
    rho = [p * p for p in psi]
    return math.sqrt(sum(r * x * x for r, x in zip(rho, XS)) / sum(rho))

if __name__ == "__main__":
    for N in (1, 2, 4, 8):
        psi = evolve([math.exp(-x * x / 18) for x in XS], N, 0.02, 20000)
        out = [f"{width(psi):.2f}"]
        for _ in range(4):
            psi = evolve(psi, N, 0.0, 5000)
            out.append(f"{width(psi):.2f}")
        print(f"N={N} width at kappa on, then t=50,100,150,200 after off:", " ".join(out), flush=True)
