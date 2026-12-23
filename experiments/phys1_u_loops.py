"""Can the habit well U drive net loops among three states? Energies E_i = e_i - alpha*U_i (T=1),
U_i -> 1 while in state i and -> 0 outside, time constant tau. Barriers r_ij symmetric, so alpha=0
is an equilibrium model. Bias = |ln(forward/backward transition products)|; sleep data: 2.26."""
import math, random

STEPS, DT = 100000, 0.5  # minutes

def bias(e, r, alpha, tau, rng):
    U, s, n = [0.0] * 3, 0, [[0.5] * 3 for _ in range(3)]
    f = DT / tau
    for _ in range(STEPS):
        for i in range(3):
            U[i] += f * ((i == s) - U[i])
        a, b = (s + 1) % 3, (s + 2) % 3
        E = [e[i] - alpha * U[i] for i in range(3)]
        pa = r[s][a] * math.exp((E[s] - E[a]) / 2) * DT
        pb = r[s][b] * math.exp((E[s] - E[b]) / 2) * DT
        tot = pa + pb
        if rng.random() < 1 - math.exp(-tot):
            t = a if rng.random() * tot < pa else b
            n[s][t] += 1
            s = t
    m = min(n[i][j] for i in range(3) for j in range(3) if i != j)
    return abs(math.log(n[0][1] * n[1][2] * n[2][0] / (n[1][0] * n[2][1] * n[0][2]))), m

rng = random.Random(1)
sets = []
for _ in range(40):
    e = [rng.gauss(0, 1) for _ in range(3)]
    r = [[0.0] * 3 for _ in range(3)]
    for i, j in ((0, 1), (1, 2), (0, 2)):
        r[i][j] = r[j][i] = 0.1 * math.exp(rng.gauss(0, 1))
    sets.append((e, r))
print("alpha tau  usable  median  90%  max  sets>=2.26")
for tau in (10, 60):
    for alpha in (0, 2, 4, -2, -4, -8):
        v = sorted(b for b, m in (bias(e, r, alpha, tau, rng) for e, r in sets) if m >= 30)
        if v:
            print(alpha, tau, len(v), round(v[len(v) // 2], 2), round(v[int(.9 * (len(v) - 1))], 2),
                  round(v[-1], 2), sum(x >= 2.26 for x in v))
        else:
            print(alpha, tau, 0)
