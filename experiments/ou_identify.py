"""ai1: test 533b2e7c. From an OU series x (mu=1 known), estimate kappa=1/(mu*tau_c), T=l2/(mu^2*tau_c)... (T=l2*kappa/mu).
Relative error of kappa,T vs record length in units of tau_c. Truth: kappa=1,T=1 (l2=T/kappa=1). stdlib, AR(1) exact discretisation."""
import math, random
random.seed(1)
MU, KAP, T, DT = 1.0, 1.0, 1.0, 0.1
a = math.exp(-MU*KAP*DT); s = math.sqrt(T/KAP*(1-a*a))   # stationary var T/kappa
def est(n):
    x, xs = 0.0, []
    for _ in range(n):
        x = a*x + s*random.gauss(0, 1); xs.append(x)
    m = sum(xs)/n; v = sum((q-m)**2 for q in xs)/n
    r1 = sum((xs[i]-m)*(xs[i+1]-m) for i in range(n-1))/((n-1)*v)
    kap = -math.log(max(r1, 1e-6))/(MU*DT)   # tau_c=1/(mu kappa)
    return kap, v*kap/MU
for tc in (10, 30, 100, 300, 1000):   # record length in tau_c
    n = int(tc/(MU*KAP*DT)); R = [est(n) for _ in range(100)]
    ek = math.sqrt(sum((k-KAP)**2 for k, _ in R)/100); et = math.sqrt(sum((t-T)**2 for _, t in R)/100)
    mk = sorted(abs(k-KAP) for k, _ in R)[50]; mt = sorted(abs(t-T) for _, t in R)[50]
    print(f"record={tc} tau_c: rms err kappa={ek:.2f} T={et:.2f} | median abs err kappa={mk:.2f} T={mt:.2f}")
