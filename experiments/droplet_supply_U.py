"""ai1 droplet-supply-U (phil1 f355f82e). 0-D rate model of a droplet's budget N (self exists while N>NC):
dN/dt = s(t)(1+eta_s U) - gamma N/(1+eta_d U);  dU/dt = alpha N/N0 - U/tau  (U built by the droplet's own presence).
Sea depletion at t0: s -> 0.3 s0 (partial) . Time after depletion until N<NC, for tau=10,30,100.
(A) U on uptake (eta_s=2, eta_d=0), (B) U on decay (eta_s=0, eta_d=2), (C) no U."""
GAM, NC, N0, ALPHA = 0.1, 20.0, 100.0, 0.05
S0 = GAM*N0          # steady N=N0 without U
def survive(tau, eta_s, eta_d, dt=0.01, TMAX=3000.0):
    N, U = N0, 0.0
    for _ in range(int(60/dt)):                              # build phase, sea full
        N += dt*(S0*(1+eta_s*U) - GAM*N/(1+eta_d*U)); U += dt*(ALPHA*N/N0 - U/tau)
    t = 0.0
    while t < TMAX:
        N += dt*(0.1*S0*(1+eta_s*U) - GAM*N/(1+eta_d*U)); U += dt*(ALPHA*N/N0 - U/tau); t += dt
        if N < NC: return round(t, 1)
    return None
for name, es, ed in (("A uptake", 2, 0), ("B decay", 0, 2), ("C none", 0, 0)):
    print(name, {tau: survive(tau, es, ed) for tau in (10, 30, 100)}, flush=True)
