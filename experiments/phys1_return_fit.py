# Exploratory fit on Sleep-EDF cassette: how long until an Ornstein-Uhlenbeck depth returns to the edge?
# S(t) = erf(a / sqrt(exp(2t/tau) - 1)); rivals: Weibull, gamma mixture of memoryless bouts, one rate.
import os
from collections import Counter
from math import erf, exp, expm1, log, log1p, sqrt
src = open("experiments/phys1_wake_body.py").read().split("def table")[0]
exec(src)
T0, CAP = 2, 120                               # bouts of >= 1 min, censored at 60 min

MODELS = {  # survival, t in epochs
    "return": lambda a, c, t: erf(a / sqrt(expm1(min(2 * t / c, 600)))),
    "weibull": lambda a, c, t: exp(-(t / c) ** a),
    "mixture": lambda a, c, t: exp(-a * log1p(t / c)),
    "one_rate": lambda a, c, t: exp(-t / c)}

def loglik(f, a, c, h):                        # h: Counter of (epochs, exit seen)
    S = [f(a, c, t) if t else 1.0 for t in range(CAP + 1)]
    L = 0.0
    for (n, seen), k in h.items():
        p = S[n - 1] - S[n] if seen and n <= CAP else S[min(n, CAP)]
        L += k * (log(max(p, 1e-300)) - log(max(S[T0 - 1], 1e-300)))
    return L

def fit(f, h):
    best = (-1e99, 0, 0)
    for x in range(-8, 9):
        for y in range(1, 15):
            best = max(best, (loglik(f, exp(x / 4), exp(y / 2), h), x / 4, y / 2))
    s = .2
    while s > .002:
        L, x, y = best
        new = max((loglik(f, exp(x + i * s), exp(y + j * s), h), x + i * s, y + j * s)
                  for i in (-1, 0, 1) for j in (-1, 0, 1))
        if new[0] > L + 1e-9:
            best = new
        else:
            s /= 2
    return best[0], exp(best[1]), exp(best[2])

if __name__ == "__main__":
    for st in "NRW":
        h = Counter((b[1], b[2]) for f in sorted(os.listdir("sources/data")) if f.startswith("hyp_")
                    for b in bouts("sources/data/" + f) if b[0] == st and b[1] >= T0)
        print(st, sum(h.values()))
        for k, f in MODELS.items():
            print("  %-8s loglik %.1f  shape %.3f scale %.2f epochs" % (k, *fit(f, h)))
