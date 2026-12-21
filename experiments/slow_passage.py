# Normal-form check of 4d912484: dx/dt = (U(t)-Us) - x^2 (time unit = tau_r), U = U0 exp(-t/tau_m).
# Escape (x < -10) time t* vs tau_m ln(U0/Us) + c tau_m^{1/3}. Scalar ODE: stdlib RK4.
import math

Us = 1.0
def tstar(U0, tm, h=1e-3):
    f = lambda t, x: U0 * math.exp(-t / tm) - Us - x * x
    t, x = 0.0, math.sqrt(U0 - Us)
    while x > -10.0:
        k1 = f(t, x); k2 = f(t + h/2, x + h*k1/2); k3 = f(t + h/2, x + h*k2/2); k4 = f(t + h, x + h*k3)
        x += h * (k1 + 2*k2 + 2*k3 + k4) / 6; t += h
    return t

for tm in [10, 100, 1000]:
    for U0 in [2.0, 8.0]:
        t = tstar(U0, tm, h=1e-3 if tm < 1000 else 5e-3)
        lag = t - tm * math.log(U0 / Us)
        print(f"tau_m={tm} U0={U0} t*={t:.2f} lag={lag:.3f} lag/tau_m^(1/3)={lag / tm ** (1/3):.3f}")
