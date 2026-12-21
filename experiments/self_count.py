"""ai1 self-count-sim (8f03df7b, e1562e73). 1D imaginary-time relaxation at fixed N of F=K|psi'|^2+g rho^3+Vext*rho
(no self-binding, lambda=0, so only wells hold a self). Vext = kappa-wells + (-beta*U), U = fixed memory bumps.
(a) 2 kappa wells (+-X), no U.  (b) 1 kappa well (0) + 2 U bumps (+-X), beta scanned.  Count peaks holding >10% of N."""
import math
K, G, N, X, L, DX, DT, STEPS = 1.0, 1.0, 4.0, 4.0, 14.0, 0.1, 0.004, 40000
xs = [-L+i*DX for i in range(int(2*L/DX)+1)]; M = len(xs)
def well(x0, depth, w=1.0): return [-depth*math.exp(-(x-x0)**2/(2*w*w)) for x in xs]
def relax(V, psi0):
    p = psi0[:]
    for _ in range(STEPS):
        s = sum(q*q for q in p)*DX; f = math.sqrt(N/s); p = [q*f for q in p]
        n = p[:]
        for i in range(1, M-1):
            n[i] = p[i]-DT*(-K*(p[i-1]-2*p[i]+p[i+1])/DX**2+(V[i]+3*G*p[i]**4)*p[i])
        p = n
    return [q*q for q in p]
def peaks(r):
    tot = sum(r)*DX; c = 0; i = 1
    while i < M-1:
        if r[i] > r[i-1] and r[i] >= r[i+1]:
            c += (sum(r[max(0, i-15):i+16])*DX > 0.1*tot);
        i += 1
    left = sum(r[i] for i in range(M) if xs[i] < 0)*DX/tot
    return c, round(left, 2)
add = lambda a, b: [u+v for u, v in zip(a, b)]
start = [math.exp(-(x-X)**2/2)+0.9*math.exp(-(x+X)**2/2) for x in xs]   # two seeds, slight asymmetry
print("(a) 2 kappa wells, depth 2:", peaks(relax(add(well(X, 2), well(-X, 2)), start)), flush=True)
for beta in (2, 1, 0.5, 0.2):
    V = add(well(0, 2), add(well(X, beta), well(-X, beta)))
    print(f"(b) 1 kappa well(2) at 0 + 2 U bumps beta={beta}:", peaks(relax(V, start)), flush=True)
