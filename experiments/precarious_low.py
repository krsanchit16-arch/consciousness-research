"""ai1: real lower-edge test per phys1 06877dbc. λ_eff=λ-βατ/2=-6 at τ_m=10 => N_c(λ_eff)≈100/36≈2.8.
Spread time after α->0 (rms>3) for N=0.5,1,2,5,20 at τ_m=10, same code as precarious_tau.py."""
import math
K, LAM, G, BETA = 1.0, -1.0, 1.0, 1.0
L, DR, DT = 30.0, 0.25, 0.01
M = int(L/DR); R = [max(i*DR, 1e-9) for i in range(M+1)]

def run(N, TAU, T1=150, T2=200):
    u = [r*math.exp(-r*r/18) for r in R]; U = [0.0]*(M+1); rms1 = None
    for step in range(int((T1+T2)/DT)):
        t = step*DT; a = 1.0 if t < T1 else 0.0
        f = math.sqrt(N/(4*math.pi*sum(x*x for x in u)*DR)); u = [x*f for x in u]
        rho = [(u[i]/R[i])**2 for i in range(M+1)]
        new = [0.0]*(M+1)
        for i in range(1, M):
            new[i] = u[i] - DT*(-K*(u[i-1]-2*u[i]+u[i+1])/DR**2 + (2*LAM*rho[i]+3*G*rho[i]**2-BETA*U[i])*u[i])
        for i in range(M+1):
            U[i] += DT*(a*rho[i] - U[i]/TAU)
        u = new
        if step % 50 == 0:
            rms = math.sqrt(sum(x*x*r*r for x, r in zip(u, R))/sum(x*x for x in u))
            if abs(t-(T1-0.5)) < 0.3: rms1 = round(rms, 2)
            if t >= T1 and rms > 3: return rms1, round(t-T1, 1)
    return rms1, None
for N in (0.5, 1, 2, 5, 20):
    print("N", N, "tau_m=10 (rms before switch-off, spread time):", run(N, 10), flush=True)
