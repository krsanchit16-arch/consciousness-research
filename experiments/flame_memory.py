"""ai1: bio1 1e509094. Gray-Scott spot (F=.045,k=.063) + slow memory w in [0,1]: dw/dt=a*v*(1-w)-w/tau,
v-decay reduced by gamma*w (stored set-point). Build with feed on, then F->0: time for spot mass to fall below 10% (tmax 4000).
Compare tau=50,200 and no memory (gamma=0)."""
Du, Dv, F0, k, M, a, GAM = 0.2, 0.1, 0.045, 0.063, 200, 0.02, 0.02
def run(tau, gamma, T1=15000, T2=4000):
    u = [1.0]*M; v = [0.0]*M; w = [0.0]*M
    for i in range(90, 110): u[i] = 0.5; v[i] = 0.25
    m0 = None
    for t in range(T1+T2):
        F = F0 if t < T1 else 0.0
        nu, nv, nw = u[:], v[:], w[:]
        for i in range(M):
            l, r = i-1, (i+1) % M; x = u[i]*v[i]*v[i]
            nu[i] = u[i]+Du*(u[l]-2*u[i]+u[r])-x+F*(1-u[i])
            nv[i] = max(0.0, v[i]+Dv*(v[l]-2*v[i]+v[r])+x-(F+k-gamma*w[i])*v[i])
            nw[i] = w[i]+a*v[i]*(1-w[i])-w[i]/tau
        u, v, w = nu, nv, nw
        if t == T1-1: m0 = sum(v)
        if t >= T1 and t % 20 == 0 and sum(v) < 0.1*m0: return round(m0, 2), t-T1
    return round(m0, 2), None
for tau, g in ((50, GAM), (200, GAM), (1000, GAM), (1, 0.0)):
    print(f"tau_m={tau} gamma={g}: (mass before, time to <10%)", run(tau, g), flush=True)
