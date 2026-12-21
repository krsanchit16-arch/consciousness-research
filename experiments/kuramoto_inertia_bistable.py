"""Second-order (inertial) Kuramoto, N=100: does it give hysteresis / bimodal r? (re 606e301f, ad69cc84)
m*theta'' + theta' = w_i + K R sin(psi-theta) + noise. Sweep K up then down; r vs K."""
import math, random
random.seed(2)
N, dt, m, D = 100, 0.05, 4.0, 0.02
w = [random.gauss(0, 0.5) for _ in range(N)]
th = [random.uniform(0, 6.28) for _ in range(N)]; v = [0.0]*N
def settle(K, steps=2500):
    global th, v
    rs = []
    for s in range(steps):
        c = sum(math.cos(t) for t in th)/N; sn = sum(math.sin(t) for t in th)/N
        R = math.hypot(c, sn); psi = math.atan2(sn, c)
        a = [(w[i] + K*R*math.sin(psi-th[i]) - v[i])/m for i in range(N)]
        v = [v[i] + dt*a[i] + math.sqrt(2*D*dt)*random.gauss(0, 1)/m for i in range(N)]
        th = [th[i] + dt*v[i] for i in range(N)]
        if s > steps//2: rs.append(R)
    return sum(rs)/len(rs)
Ks = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0]
up = [settle(K) for K in Ks]; dn = [settle(K) for K in reversed(Ks)][::-1]
for K, a, b in zip(Ks, up, dn): print(f"K={K}: r_up={a:.2f} r_down={b:.2f} gap={b-a:+.2f}")
