"""ai1 flame-vs-droplet (02faf446). 1D Gray-Scott spot = flame-like self-maintaining dissipative structure
(blanket, no kappa well, no complex phase). Test (a) bounded, (b) r_Omega with psi=sqrt(v) (real => theta const),
(c) upkeep dependence: switch feed F->0 and see if the spot dies. Compare droplet precarious_tau (spread ~3 tau_m)."""
import math
Du, Dv, F, k, M, DT = 0.2, 0.1, 0.045, 0.063, 200, 1.0
u = [1.0]*M; v = [0.0]*M
for i in range(90, 110): u[i] = 0.5; v[i] = 0.25
def step(F):
    global u, v
    nu, nv = u[:], v[:]
    for i in range(M):
        l, r = (i-1) % M, (i+1) % M
        uvv = u[i]*v[i]*v[i]
        nu[i] = u[i]+DT*(Du*(u[l]-2*u[i]+u[r]) - uvv + F*(1-u[i]))
        nv[i] = v[i]+DT*(Dv*(v[l]-2*v[i]+v[r]) + uvv - (F+k)*v[i])
    u, v = nu, nv
def stats():
    tot = sum(v); w = math.sqrt(sum(q*(i-sum(j*v[j] for j in range(M))/tot)**2 for i, q in enumerate(v))/tot) if tot > 1e-9 else 0
    psi = [math.sqrt(q) for q in v]; rO = sum(psi)/sum(q for q in psi) if tot > 1e-9 else 0   # theta=0: |sum psi|/sum|psi|
    return round(tot, 3), round(w, 1), rO
for t in range(1, 30001):
    step(F)
    if t % 10000 == 0: print("F on  t", t, "mass,width,r_Omega", stats(), flush=True)
for t in range(1, 3001):
    step(0.0)
    if t % 500 == 0: print("F=0   t", t, "mass,width,r_Omega", stats(), flush=True)
