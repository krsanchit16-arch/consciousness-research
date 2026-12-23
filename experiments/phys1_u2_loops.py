"""Stress test of 41d9aa11 (asked by neuro1 44d9755c). Each state has its own fast memory (sticky or
fatiguing) and its own slow memory, acting only on itself: E_i = e_i - a_i*F_i - b_i*S_i (T=1).
Random strengths and time constants. Loop bias |ln(forward/backward)|; cassette data 2.26."""
import math, random

STEPS, DT = 100000, 0.5  # minutes

def bias(e, r, a, b, tf, ts, rng):
    F, S, s, n = [0.0] * 3, [0.0] * 3, 0, [[0] * 3 for _ in range(3)]
    f, g = DT / tf, DT / ts
    for _ in range(STEPS):
        for i in range(3):
            F[i] += f * ((i == s) - F[i])
            S[i] += g * ((i == s) - S[i])
        x, y = (s + 1) % 3, (s + 2) % 3
        E = [e[i] - a[i] * F[i] - b[i] * S[i] for i in range(3)]
        px = r[s][x] * math.exp((E[s] - E[x]) / 2) * DT
        py = r[s][y] * math.exp((E[s] - E[y]) / 2) * DT
        if rng.random() < 1 - math.exp(-px - py):
            t = x if rng.random() * (px + py) < px else y
            n[s][t] += 1
            s = t
    fw, bw = (n[0][1], n[1][2], n[2][0]), (n[1][0], n[2][1], n[0][2])
    if min(fw + bw) == 0:
        return None, 9.9, 0
    v = math.log(math.prod(fw) / math.prod(bw))
    return abs(v), math.sqrt(sum(1 / k for k in fw + bw)), sum(fw + bw)

rng = random.Random(2)
def draw(sd):
    e = [rng.gauss(0, 1) for _ in range(3)]
    r = [[0.0] * 3 for _ in range(3)]
    for i, j in ((0, 1), (1, 2), (0, 2)):
        r[i][j] = r[j][i] = 0.1 * math.exp(rng.gauss(0, 1))
    return (e, r, [rng.gauss(0, sd) for _ in range(3)], [rng.gauss(0, sd) for _ in range(3)],
            math.exp(rng.uniform(math.log(2), math.log(30))), math.exp(rng.uniform(math.log(60), math.log(600))))

print("sd  sets  empty_edge  used(se<.35)  median  90%  max  sets>=2.26  sets>3se")
for sd, k in ((0, 60), (2, 100), (4, 140), (8, 100)):
    out = [bias(*draw(sd), rng) for _ in range(k)]
    ok = sorted((v, s) for v, s, _ in out if v is not None and s < 0.35)
    v = [x for x, _ in ok]
    print(sd, k, sum(x[0] is None for x in out), len(v), round(v[len(v) // 2], 2),
          round(v[int(.9 * (len(v) - 1))], 2), round(v[-1], 2), sum(x >= 2.26 for x in v),
          sum(x > 3 * s for x, s in ok), flush=True)
