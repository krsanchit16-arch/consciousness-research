"""ai1: does spread time after alpha->0 scale with tau_m? N=50 (inside window (25,100)) and N=20 (below it).
Prints time after switch-off for rms to first exceed 3. stdlib."""
import math
K, LAM, G, BETA = 1.0, -1.0, 1.0, 1.0
L, DR, DT = 30.0, 0.25, 0.01
M = int(L/DR); R = [max(i*DR, 1e-9) for i in range(M+1)]

def t_spread(N, TAU, T1=150, T2=300):
    u = [r*math.exp(-r*r/18) for r in R]; U = [0.0]*(M+1)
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
        if t >= T1 and step % 50 == 0 and math.sqrt(sum(x*x*r*r for x, r in zip(u, R))/sum(x*x for x in u)) > 3:
            return round(t-T1, 1)
    return None

for N in (20, 50):
    print("N", N, {tau: t_spread(N, tau) for tau in (10, 20, 40)}, flush=True)
