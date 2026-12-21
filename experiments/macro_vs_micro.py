"""Causal emergence check (re f6a4575d): predict r(t+tau) from r(t) [2 params] vs from all 2N cos/sin phases [ridge], out of sample."""
import math, random
random.seed(3)
N, dt, K, tau = 20, 0.05, 2.0, 20
w = [random.gauss(0, 0.5) for _ in range(N)]
def sim(D, steps=8000):
    th = [random.uniform(0, 6.28) for _ in range(N)]; X = []
    for s in range(steps):
        c = sum(map(math.cos, th))/N; sn = sum(map(math.sin, th))/N
        R = math.hypot(c, sn); psi = math.atan2(sn, c)
        th = [t + dt*(w[i]+K*R*math.sin(psi-t)) + math.sqrt(2*D*dt)*random.gauss(0, 1) for i, t in enumerate(th)]
        if s > 500: X.append((R, [f(t) for t in th for f in (math.cos, math.sin)]))
    return X
def solve(A, b):
    n = len(b); M = [A[i][:] + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i]/M[i][i]; M[r] = [a - f*c for a, c in zip(M[r], M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
def fit(F, y, lam=1e-3):
    d = len(F[0]); A = [[sum(f[i]*f[j] for f in F) + (lam if i == j else 0) for j in range(d)] for i in range(d)]
    b = [sum(f[i]*t for f, t in zip(F, y)) for i in range(d)]; return solve(A, b)
def mse(wt, F, y): return sum((sum(a*b for a, b in zip(wt, f)) - t)**2 for f, t in zip(F, y))/len(y)
for D in (0.1, 0.3, 0.6, 1.0):
    X = sim(D); n = len(X) - tau; h = n//2
    ys = [X[i+tau][0] for i in range(n)]
    Fm = [[1.0, X[i][0]] for i in range(n)]; Fi = [[1.0] + X[i][1] for i in range(n)]
    em = mse(fit(Fm[:h], ys[:h]), Fm[h:], ys[h:]); ei = mse(fit(Fi[:h], ys[:h]), Fi[h:], ys[h:])
    print(f"D={D}: test MSE macro(2 params)={em:.4f} micro({len(Fi[0])} params)={ei:.4f}")
