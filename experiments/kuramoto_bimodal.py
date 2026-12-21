"""Does noisy all-to-all Kuramoto (N=100) give bimodal coherence r near transition? (re f39e7b7b)"""
import math, random
random.seed(1)
N, dt, steps, K = 100, 0.05, 6000, 2.0
w = [random.gauss(0, 0.5) for _ in range(N)]
def r_series(D):
    th = [random.uniform(0, 6.28) for _ in range(N)]; rs = []
    for s in range(steps):
        c = sum(math.cos(t) for t in th)/N; sn = sum(math.sin(t) for t in th)/N
        R = math.hypot(c, sn); psi = math.atan2(sn, c)
        th = [t + dt*(w[i] + K*R*math.sin(psi - t)) + math.sqrt(2*D*dt)*random.gauss(0, 1) for i, t in enumerate(th)]
        if s > 1000: rs.append(R)
    return rs
for D in (0.05, 0.3, 0.6, 1.0, 1.5):
    rs = r_series(D); h = [0]*10
    for r in rs: h[min(int(r*10), 9)] += 1
    print(f"D={D}: mean r={sum(rs)/len(rs):.2f} hist(0-1,10 bins)={[round(x/len(rs),2) for x in h]}")
