"""Symmetric couplings + uneven noise: does a steady one-way flow of fixed sign appear?
dx = -A x dt + sqrt(2T_i) dW, A symmetric. Balance <=> lagged covariance C(lag) symmetric.
Pure stdlib (3x3 only)."""
import math
import random

A = [[1, -.4, -.2], [-.4, 1, -.4], [-.2, -.4, 1]]
LAG, DT, R = 0.5, 0.01, range(3)


def mul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in R) for j in R] for i in R]


def expm(t):  # exp(-A t), Taylor
    E = [[float(i == j) for j in R] for i in R]
    term = E
    for n in range(1, 30):
        term = [[-t / n * v for v in row] for row in mul(term, A)]
        E = [[E[i][j] + term[i][j] for j in R] for i in R]
    return E


def stationary(T):  # iterate S <- P S P + Q(1) by doubling; Q from fine RK-free midpoint sum
    h, S = 1e-3, [[0.0] * 3 for _ in R]
    for _ in range(20000):
        AS = mul(A, S)
        S = [[S[i][j] + h * (2 * T[i] * (i == j) - AS[i][j] - AS[j][i]) for j in R] for i in R]
    return S  # Euler fixed point is the exact Lyapunov solution


def exact(T):
    S = stationary(T)
    C = mul(expm(LAG), S)
    k = [C[i][j] - C[j][i] for i, j in ((0, 1), (0, 2), (1, 2))]
    # best delays span S_ij(d_i-d_j); residual = projection on the one direction they cannot reach
    n = [1 / S[0][1], -1 / S[0][2], 1 / S[1][2]]
    left = abs(sum(a * b for a, b in zip(k, n))) / math.hypot(*n)
    return S, k, left


def simulate(T, seed, n=150000):
    g, m = random.Random(seed).gauss, int(LAG / DT)
    x, xs = [0.0] * 3, []
    s = [math.sqrt(2 * t * DT) for t in T]
    for _ in range(n):
        x = [x[i] - DT * (A[i][0] * x[0] + A[i][1] * x[1] + A[i][2] * x[2]) + s[i] * g(0, 1) for i in R]
        xs.append(x)
    return sum(b[0] * a[2] - b[2] * a[0] for a, b in zip(xs, xs[m:])) / (n - m)


for name, T in (("even", (1, 1, 1)), ("uneven", (2, 1, .5))):
    S, k, left = exact(T)
    print(name, "exact K01 K02 K12", [round(v, 4) for v in k], "left after delay removal", round(left, 5),
          "of", round(math.hypot(*k), 4))
    print("  simulated K02, 6 seeds", [round(simulate(T, s), 3) for s in range(6)])
