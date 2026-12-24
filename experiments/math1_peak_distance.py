# Best T for oneness O(T) = exp(-k d^2/8T) * I1(J/T)/I0(J/T) (exact two-phase coherence, J fixed),
# against the low-T law (d/2)sqrt(kJ) and the high-T law k d^2/8. Units k=J=1.
from math import cos, exp, log, pi, sqrt

def coh(x, n=400):                      # I1/I0 by the midpoint rule, scaled to avoid overflow
    w = [(cos(pi * (i + .5) / n)) for i in range(n)]
    e = [exp(x * (c - 1)) for c in w]
    return sum(a * b for a, b in zip(w, e)) / sum(e)

def peak(d):
    grid = [10 ** (-2.5 + .005 * i) for i in range(1300)]
    v = [log(coh(1 / T)) - d * d / (8 * T) for T in grid]
    i = max(range(len(v)), key=v.__getitem__)
    turns = sum((v[j] - v[j - 1]) * (v[j + 1] - v[j]) < 0 for j in range(1, len(v) - 1))
    return grid[i], exp(v[i]), turns

prev = None
for d in (.25, .5, 1, 2, 4, 8, 16, 32):
    T, h, n = peak(d)
    slope = log(T / prev) / log(2) if prev else float("nan")
    print("d=%-5g T*=%-8.3f linear %-7.3f quadratic %-8.3f local exponent %.2f height %.4f turns %d"
          % (d, T, d / 2, d * d / 8, slope, h, n))
    prev = T
