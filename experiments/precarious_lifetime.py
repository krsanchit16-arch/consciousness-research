"""math1: test 4d912484 in ai1's precarious_sim (same model, stdlib). N=50 (inside window).
Phase 1 alpha=1 for 5*tau (U saturates, U0 ~ tau*rho), then alpha=0. t* = time after switch-off
until rms radius > 2x its value at switch-off. Prediction: t* = tau ln(U0/U*) + O(tau^{1/3});
since U0 ~ tau, t*/tau should grow ~ ln(tau) with slope ~1."""
import math
K, LAM, G, BETA = 1.0, -1.0, 1.0, 1.0
L, DR, DT = 30.0, 0.25, 0.01
M = int(L/DR); R = [max(i*DR, 1e-9) for i in range(M+1)]

def rms(u):
    s = sum(x*x for x in u)
    return math.sqrt(sum(x*x*r*r for x, r in zip(u, R))/s)

def run(N, TAU):
    T1 = 5*TAU
    u = [r*math.exp(-r*r/18) for r in R]; U = [0.0]*(M+1)
    step, r0, umax = 0, None, 0.0
    while True:
        t = step*DT
        a = 1.0 if t < T1 else 0.0
        s = 4*math.pi*sum(x*x for x in u)*DR
        f = math.sqrt(N/s); u = [x*f for x in u]
        rho = [(u[i]/R[i])**2 for i in range(M+1)]
        new = [0.0]*(M+1)
        for i in range(1, M):
            new[i] = u[i] - DT*(-K*(u[i-1]-2*u[i]+u[i+1])/DR**2 + (2*LAM*rho[i]+3*G*rho[i]**2-BETA*U[i])*u[i])
        for i in range(M+1):
            U[i] += DT*(a*rho[i] - U[i]/TAU)
        u = new
        if a == 0.0 and r0 is None:
            r0, umax = rms(u), max(U)
        if r0 is not None and step % 50 == 0 and rms(u) > 2*r0:
            return t - T1, umax, r0
        if t > T1 + 30*TAU:
            return None, umax, r0
        step += 1

for TAU in [5.0, 10.0, 20.0, 40.0]:
    ts, U0, r0 = run(50, TAU)
    ratio = ts/TAU if ts else float('nan')
    print(f"tau={TAU} U0max={U0:.3f} r0={r0:.2f} t*={ts} t*/tau={ratio:.3f} ln(tau)={math.log(TAU):.3f}", flush=True)
