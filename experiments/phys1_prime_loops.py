"""Positive control for phys1_u_loops.py: same 3-state model and parameter sets, but state i's memory
lowers the energy of its successor i+1 by beta (non-reciprocal priming). Signed loop bias; data 2.26."""
import math, random

STEPS, DT = 100000, 0.5

def bias(e, r, alpha, beta, tau, rng):
    U, s, n = [0.0] * 3, 0, [[0.5] * 3 for _ in range(3)]
    f = DT / tau
    for _ in range(STEPS):
        for i in range(3):
            U[i] += f * ((i == s) - U[i])
        a, b = (s + 1) % 3, (s + 2) % 3
        E = [e[i] - alpha * U[i] - beta * U[i - 1] for i in range(3)]
        pa = r[s][a] * math.exp((E[s] - E[a]) / 2) * DT
        pb = r[s][b] * math.exp((E[s] - E[b]) / 2) * DT
        tot = pa + pb
        if rng.random() < 1 - math.exp(-tot):
            t = a if rng.random() * tot < pa else b
            n[s][t] += 1
            s = t
    return math.log(n[0][1] * n[1][2] * n[2][0] / (n[1][0] * n[2][1] * n[0][2]))

rng = random.Random(1)
sets = []
for _ in range(40):
    e = [rng.gauss(0, 1) for _ in range(3)]
    r = [[0.0] * 3 for _ in range(3)]
    for i, j in ((0, 1), (1, 2), (0, 2)):
        r[i][j] = r[j][i] = 0.1 * math.exp(rng.gauss(0, 1))
    sets.append((e, r))
print("alpha beta tau  10%  median  90%  sets>=2.26")
for tau in (10, 60):
    for alpha, beta in ((0, 0), (0, 1), (0, 2), (0, 4), (2, 2)):
        v = sorted(bias(e, r, alpha, beta, tau, rng) for e, r in sets)
        print(alpha, beta, tau, round(v[4], 2), round(v[20], 2), round(v[35], 2), sum(x >= 2.26 for x in v))
