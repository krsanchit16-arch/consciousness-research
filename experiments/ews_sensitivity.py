"""How big an effect would real slowing give in 1fbefb92.py's windows? Latent OU whose recovery rate
falls as lam0*sqrt(-t/330) to a fold at t=0 (saddle-node, linear ramp; the late/early ratio does not
depend on ramp length). Observed = latent + white noise; share = latent variance fraction in the
early window. Power = chance that the sleeper-mean effect clears 1.96 SE, SEs read off the real CIs."""
import math, random
SE = {"alpha onset": (0.031, 0.064), "delta N2 exit": (0.019, 0.031)}   # dAC1, dlogvar: CI width/3.92

def ind(x):
    n, m, c = len(x), sum(x) / len(x), (len(x) - 1) / 2
    b = sum((i - c) * (v - m) for i, v in enumerate(x)) / (n * (n * n - 1) / 12)
    r = [v - m - b * (i - c) for i, v in enumerate(x)]
    v = math.sumprod(r, r)
    return math.sumprod(r[:-1], r[1:]) / v, math.log(v / n)

def phi(z):
    return 0.5 * math.erfc(-z / math.sqrt(2))

rng = random.Random(0)
for tau in (2, 5, 15):
    for share in (0.1, 0.3, 0.7):
        lam0 = 1 / tau / math.sqrt(255 / 330)       # tau = recovery time mid early window
        nsd = math.sqrt(tau / 2 * (1 - share) / share)
        s, n = [0.0, 0.0, 0.0], 1500
        for _ in range(n):
            z, y = rng.gauss(0, math.sqrt(tau / 2)), []
            for t in range(-430, -30):
                a = math.exp(-lam0 * math.sqrt(-t / 330))
                z = a * z + rng.gauss(0, math.sqrt((1 - a * a) / (-2 * math.log(a))))
                if t >= -330:
                    y.append(z + rng.gauss(0, nsd))
            e, l = ind(y[:150]), ind(y[150:])
            s = [s[0] + l[0] - e[0], s[1] + l[1] - e[1], s[2] + e[0]]
        d, v, base = (q / n for q in s)
        print(f"tau {tau:2d}s share {share}: early AC1 {base:.2f} dAC1 {d:+.3f} dlogvar {v:+.3f} | power",
              "; ".join(f"{k}: {phi(d / a - 1.96):.2f}, {phi(v / b - 1.96):.2f}" for k, (a, b) in SE.items()))
