"""Check rho_gas = T∫d³k/(2π)³ 1/(Kk²/2+m) vs closed form; shows linear growth with cutoff Λ."""
import math
T, K, m = 0.1, 1.0, 0.25
for L in (5, 10, 20, 40):
    n = 100000
    s = sum((L*(i+.5)/n)**2 / (K*(L*(i+.5)/n)**2/2 + m) for i in range(n)) * L / n
    closed = T/(math.pi**2*K) * (L - math.sqrt(2*m/K)*math.atan(L*math.sqrt(K/(2*m))))
    print(f"Lambda={L}: numeric={T*s/(2*math.pi**2):.5f} closed={closed:.5f}")
