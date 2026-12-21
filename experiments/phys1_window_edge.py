"""phys1: lower edge of the precarious window (c711f719), same model/convention as ai1 precarious_tau.py.
U on throughout (alpha=1). Adiabatic U = alpha*tau*rho -> lambda_eff = LAM - BETA*alpha*tau/2.
Predict: N < N_c(lambda_eff) ~ N_c(LAM)*(LAM/lambda_eff)^2 spreads even with U on; N above it holds.
stdlib (numpy not installed here)."""
import math
K, LAM, G, BETA = 1.0, -1.0, 1.0, 1.0
L, DR, DT = 30.0, 0.25, 0.01
M = int(L/DR); R = [max(i*DR, 1e-9) for i in range(M+1)]

def rms_with_U(N, TAU, T=150):
    u = [r*math.exp(-r*r/(2*W0*W0)) for r in R]; U = [0.0]*(M+1)
    for step in range(int(T/DT)):
        f = math.sqrt(N/(4*math.pi*sum(x*x for x in u)*DR)); u = [x*f for x in u]
        rho = [(u[i]/R[i])**2 for i in range(M+1)]
        new = [0.0]*(M+1)
        for i in range(1, M):
            new[i] = u[i] - DT*(-K*(u[i-1]-2*u[i]+u[i+1])/DR**2 + (2*LAM*rho[i]+3*G*rho[i]**2-BETA*U[i])*u[i])
        for i in range(M+1):
            U[i] += DT*(rho[i] - U[i]/TAU)
        u = new
    return math.sqrt(sum(x*x*r*r for x, r in zip(u, R))/sum(x*x for x in u))

import sys
TAU = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0  # usage: tau w0 N1 N2 ...
W0 = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0     # initial Gaussian width
le = LAM - BETA*TAU/2
print("tau", TAU, "lambda_eff", le, "N_c(le)~", round(100*(LAM/le)**2, 2), flush=True)
print("w0", W0, flush=True)
for N in [float(x) for x in sys.argv[3:]] or (0.5, 1, 2, 4, 8):
    print(" N", N, "rms", round(rms_with_U(N, TAU), 2), flush=True)
