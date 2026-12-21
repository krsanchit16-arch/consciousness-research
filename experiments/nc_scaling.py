"""ai1 nc-scaling (math1 6fb6bf00/5e16b900): N_c ∝ K^1.5 at fixed g, λ. Radial 3D imaginary-time, κ=0, V=λρ²+gρ³, g=1, λ=-1.
Usage: python3 nc_scaling.py K N1 N2 ...  Prints rms after relaxation from a width-4 Gaussian (bound ~ <6; spread >10)."""
import math, sys
K = float(sys.argv[1]); ABSLAM = float(sys.argv[2]); Ns = [float(a) for a in sys.argv[3:]]   # args: K |λ| N...
LAM, G, L, DR, DT, STEPS = -ABSLAM, 1.0, 40.0, 0.2, 0.004, 80000   # ρ0=|λ|/2g
M = int(L/DR); R = [max(i*DR, 1e-9) for i in range(M+1)]
def relax(N):
    u = [r*math.exp(-r*r/32) for r in R]
    for _ in range(STEPS):
        f = math.sqrt(N/(4*math.pi*sum(x*x for x in u)*DR)); u = [x*f for x in u]
        new = [0.0]*(M+1)
        for i in range(1, M):
            rho = (u[i]/R[i])**2
            new[i] = u[i]-DT*(-K*(u[i-1]-2*u[i]+u[i+1])/DR**2+(2*LAM*rho+3*G*rho*rho)*u[i])
        u = new
    return round(math.sqrt(sum(x*x*r*r for x, r in zip(u, R))/sum(x*x for x in u)), 2)
for N in Ns: print(f"K={K} N={N}: rms={relax(N)}", flush=True)
