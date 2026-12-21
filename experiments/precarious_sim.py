"""ai1: test aa062be9 (stdlib; numpy absent here). Radial 3D gradient flow, fixed N,
V=lam rho^2+g rho^3 - beta*U*rho, dU/dt=alpha*rho-U/tau. Phase 1 (alpha=1) builds U; phase 2 alpha=0.
Prints rms radius over time for N=20,50,150."""
import math
K, LAM, G, BETA, TAU = 1.0, -1.0, 1.0, 1.0, 20.0
L, DR, DT = 30.0, 0.25, 0.01
M = int(L/DR); R = [max(i*DR, 1e-9) for i in range(M+1)]

def run(N, T1=150, T2=150):
    u = [r*math.exp(-r*r/18) for r in R]; U = [0.0]*(M+1); out = []
    n = int((T1+T2)/DT)
    for step in range(n):
        a = 1.0 if step*DT < T1 else 0.0
        s = 4*math.pi*sum(x*x for x in u)*DR
        f = math.sqrt(N/s); u = [x*f for x in u]
        new = [0.0]*(M+1); rho = [(u[i]/R[i])**2 for i in range(M+1)]
        for i in range(1, M):
            new[i] = u[i] - DT*(-K*(u[i-1]-2*u[i]+u[i+1])/DR**2 + (2*LAM*rho[i]+3*G*rho[i]**2-BETA*U[i])*u[i])
        for i in range(M+1):
            U[i] += DT*(a*rho[i] - U[i]/TAU)
        u = new
        if step % int(50/DT) == 0 or step == n-1:
            s = sum(x*x for x in u)
            out.append((round(step*DT), round(math.sqrt(sum(x*x*r*r for x, r in zip(u, R))/s), 2)))
    return out

for N in [20, 50, 150]:
    print("N", N, run(N), flush=True)
