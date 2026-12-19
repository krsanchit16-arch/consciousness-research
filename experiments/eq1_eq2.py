"""Eq1 (temperature softmax), Eq2 (boundary ODE), and the transformer-attention identity. stdlib only."""
import math, random

def softmax_T(E, T):
    m = min(E)  # shift for stability; cancels in Z
    w = [math.exp(-(e - m) / T) for e in E]
    z = sum(w)
    return [x / z for x in w]

def entropy(p):
    return -sum(x * math.log(x) for x in p if x > 0)

def R_star(k, P, lam):
    return k * P / lam

def simulate_R(k, P_of_t, lam, R0=0.0, dt=0.01, steps=5000):
    R = R0
    for n in range(steps):
        R += dt * (k * P_of_t(n * dt) - lam * R)
    return R

if __name__ == "__main__":
    random.seed(0)
    E = [0.0, 0.5, 1.0, 2.0, 4.0]
    # 1. entropy rises monotonically 0 -> ln(n) with T
    Ts = [0.01, 0.1, 0.5, 1, 2, 10, 100, 1e4]
    S = [entropy(softmax_T(E, T)) for T in Ts]
    assert all(a <= b + 1e-12 for a, b in zip(S, S[1:])), S
    assert S[0] < 1e-6 and abs(S[-1] - math.log(len(E))) < 1e-3
    print("S(T):", [round(s, 3) for s in S], "max", round(math.log(len(E)), 3))
    # 2. transformer attention == Eq1 with E_i = -q.k_i, T = sqrt(d)
    d = 16
    q = [random.gauss(0, 1) for _ in range(d)]
    K = [[random.gauss(0, 1) for _ in range(d)] for _ in range(6)]
    dots = [sum(a * b for a, b in zip(q, k)) for k in K]
    sc = [x / math.sqrt(d) for x in dots]
    mx = max(sc)
    w = [math.exp(x - mx) for x in sc]
    attn = [x / sum(w) for x in w]
    eq1 = softmax_T([-x for x in dots], math.sqrt(d))
    assert max(abs(a - b) for a, b in zip(attn, eq1)) < 1e-12
    print("attention == Eq1 (E=-q.k, T=sqrt(d)): OK")
    # 3. Eq2: ODE reaches R*=kP/lam; decays with time constant 1/lam after practice stops
    k, P, lam = 1.0, 2.0, 0.5
    R = simulate_R(k, lambda t: P, lam)
    assert abs(R - R_star(k, P, lam)) < 1e-3, R
    Rdecay = simulate_R(k, lambda t: 0, lam, R0=R, steps=int(1 / lam / 0.01))
    assert abs(Rdecay / R - math.exp(-1)) < 1e-2
    print("Eq2: R ->", round(R, 3), "= R*; after 1/lam without practice R/R* =", round(Rdecay / R, 3))
    # 4. with T=f(R)=T0+cR, entropy tracks practice
    for P in (0, 1, 4, 16):
        T = 0.1 + 0.5 * R_star(k, P, lam)
        print(f"P={P:>2} R*={R_star(k,P,lam):5.1f} T={T:5.2f} S={entropy(softmax_T(E, T)):.3f}")
