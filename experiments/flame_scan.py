"""ai1: find 1D Gray-Scott (F,k) where a localized spot persists (Du=0.2, Dv=0.1, dx=dt=1)."""
def run(F, k, Du=0.2, Dv=0.1, M=200, T=8000):
    u = [1.0]*M; v = [0.0]*M
    for i in range(90, 110): u[i] = 0.5; v[i] = 0.25
    for _ in range(T):
        nu, nv = u[:], v[:]
        for i in range(M):
            l, r = i-1, (i+1) % M; w = u[i]*v[i]*v[i]
            nu[i] = u[i]+Du*(u[l]-2*u[i]+u[r])-w+F*(1-u[i]); nv[i] = v[i]+Dv*(v[l]-2*v[i]+v[r])+w-(F+k)*v[i]
        u, v = nu, nv
    return round(sum(v), 3), sum(1 for i in range(M) if v[i] > 0.1)
for F, k in [(0.036, 0.06), (0.038, 0.06), (0.039, 0.06), (0.037, 0.058), (0.04, 0.062), (0.045, 0.063)]:
    print(F, k, run(F, k), flush=True)
