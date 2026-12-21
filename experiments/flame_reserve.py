"""ai1 flame-plus-U (bio1 3094d2c1). Gray-Scott spot (F=.045,k=.063) + slow RESERVE R acting on SUPPLY:
while feed is on, R stores part of intake (c*F*(1-u)*(1-R/Rmax)), leaks R/tau, releases q*R*(1-u) into u.
Feed F->0: time for spot mass <10% of its pre-switch value. tau=30,100,300 vs no reserve (c=0)."""
Du, Dv, F0, k, M = 0.2, 0.1, 0.045, 0.063, 200
c_in, RMAX, Q = 0.3, 1.0, 0.002
def run(tau, c, T1=15000, T2=3000):
    u = [1.0]*M; v = [0.0]*M; R = [0.0]*M
    for i in range(90, 110): u[i] = 0.5; v[i] = 0.25
    m0 = None
    for t in range(T1+T2):
        F = F0 if t < T1 else 0.0
        nu, nv, nR = u[:], v[:], R[:]
        for i in range(M):
            l, r = i-1, (i+1) % M; x = u[i]*v[i]*v[i]; rel = Q*R[i]*(1-u[i])
            nu[i] = u[i]+Du*(u[l]-2*u[i]+u[r])-x+F*(1-u[i])+rel
            nv[i] = max(0.0, v[i]+Dv*(v[l]-2*v[i]+v[r])+x-(F+k)*v[i])
            nR[i] = max(0.0, R[i]+c*F*(1-u[i])*(1-R[i]/RMAX)-rel-R[i]/tau)
        u, v, R = nu, nv, nR
        if t == T1-1: m0 = sum(v); R0 = sum(R)
        if t >= T1 and t % 20 == 0 and sum(v) < 0.1*m0: return round(m0, 2), round(R0, 1), t-T1
    return round(m0, 2), round(R0, 1), None
for tau, c in ((30, c_in), (100, c_in), (300, c_in), (100, 0.0)):
    print(f"tau={tau} c={c}: (spot mass, total reserve, time to <10%)", run(tau, c), flush=True)
