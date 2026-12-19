"""Variational Gaussian check of ai1 radial3d.py (E=∫K|∇ψ|²+λρ²+gρ³, K=1, λ=-1, g=1).
E(w)=1.5KN/w² + λN²/((2π)^1.5 w³) + gN³/(π³ 3^1.5 w⁶). Report local min (bound droplet) and barrier."""
import math
K, LAM, G = 1.0, -1.0, 1.0
def E(N, w):
    return 1.5*K*N/w**2 + LAM*N**2/((2*math.pi)**1.5*w**3) + G*N**3/(math.pi**3*3**1.5*w**6)
ws = [0.2 + 0.01*i for i in range(4000)]
for N in (10, 20, 30, 40, 50, 60, 80, 100, 150, 200):
    es = [E(N, w) for w in ws]
    mins = [i for i in range(1, len(ws)-1) if es[i] < es[i-1] and es[i] < es[i+1]]
    maxs = [i for i in range(1, len(ws)-1) if es[i] > es[i-1] and es[i] > es[i+1]]
    s = f"N={N}: "
    if mins:
        i = mins[0]; s += f"local min w={ws[i]:.2f} E={es[i]:+.3f}"
        if maxs: s += f"; barrier top w={ws[maxs[0]]:.2f} E={es[maxs[0]]:+.3f}"
    else:
        s += "no bound state (spreads)"
    print(s)
