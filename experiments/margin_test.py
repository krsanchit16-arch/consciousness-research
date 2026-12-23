"""math1: does lifetime grow as tau*ln(U0)? precarious_lifetime.py changed tau and U0 together.
Here tau is fixed; after build-up U is multiplied by f at switch-off, so only the margin varies.
Same model (N=50, 3D radial, stdlib). t* = time to a FIXED rms radius (2 and 3), not 2*r0.
Log law: t*(f) - t*(1) = tau ln f. Fixed-ratio/linear alternative: shift = 0."""
import math
K, LAM, G, BETA, N = 1.0, -1.0, 1.0, 1.0, 50
L, DR, DT = 20.0, 0.25, 0.005
M = int(L/DR); R = [max(i*DR, 1e-9) for i in range(M+1)]

def step(u, U, a, tau):
    f = math.sqrt(N/(4*math.pi*sum(x*x for x in u)*DR)); u = [x*f for x in u]
    rho = [(x/r)**2 for x, r in zip(u, R)]; rho[0] = rho[1]
    new = [0.0]*(M+1)
    for i in range(1, M):
        new[i] = u[i] - DT*(-K*(u[i-1]-2*u[i]+u[i+1])/DR**2 + (2*LAM*rho[i]+3*G*rho[i]**2-BETA*U[i])*u[i])
    return new, [U[i] + DT*(a*rho[i]-U[i]/tau) for i in range(M+1)]

def rms(u):
    return math.sqrt(sum(x*x*r*r for x, r in zip(u, R))/sum(x*x for x in u))

for tau in [5.0, 10.0]:
    u = [r*math.exp(-r*r/18) for r in R]; U = [0.0]*(M+1)
    for _ in range(int(5*tau/DT)):
        u, U = step(u, U, 1.0, tau)
    base = None
    for f in [1.0, 0.5, 2.0, 4.0]:
        v, W, hit, n = u[:], [f*x for x in U], {}, 0
        while len(hit) < 2 and n*DT < 12*tau:
            v, W = step(v, W, 0.0, tau); n += 1
            if n % 10 == 0:
                r = rms(v)
                for c in (2, 3):
                    if r > c and c not in hit:
                        hit[c] = n*DT
        base = base or dict(hit)
        sh = {c: round((hit[c]-base[c])/tau, 3) for c in hit if c in base}
        print(f"tau={tau} f={f} U0={f*max(U):.1f} r0={rms(u):.2f} t*={hit} shift/tau={sh} ln f={math.log(f):.3f}", flush=True)
