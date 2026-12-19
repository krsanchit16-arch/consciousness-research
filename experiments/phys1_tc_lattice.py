"""Check 8e71808f: classical free lattice field at fixed N. Equipartition: each k≠0 mode holds T/ε_k,
ε_k = (2K/a²)Σ_i(1−cos k_i a). T_c is where Σ_{k≠0} T/ε_k / V = ρ̄. Same physical box L, two spacings a."""
import math
K, rho, L = 1.0, 0.5, 16.0
for a in (1.0, 0.5, 0.25):
    M = int(round(L / a)); V = L ** 3
    c = [1 - math.cos(2 * math.pi * n / M) for n in range(M)]
    s = 0.0
    for i in range(M):
        for j in range(M):
            cij = c[i] + c[j]
            for k in range(M):
                e = cij + c[k]
                if e > 0: s += 1.0 / e
    s *= a * a / (2 * K)        # Σ 1/ε_k
    Tc = rho * V / s
    print(f"a={a}: Lambda=pi/a={math.pi/a:.2f}  T_c={Tc:.4f}  T_c*Lambda={Tc*math.pi/a:.3f}", flush=True)
print("continuum classical estimate T_c*Lambda = 2π²Kρ =", round(2 * math.pi**2 * K * rho, 3), "(cubic BZ, differs by O(1) geometric factor)")
