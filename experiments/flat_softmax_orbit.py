import math, random
random.seed(0)
d, n = 16, 12
def unit():
    x = [random.gauss(0, 1) for _ in range(d)]; s = math.sqrt(sum(a*a for a in x)); return [a/s for a in x]
orbit = [unit() for _ in range(n)]  # stand-in for group transforms of one content (random rotations of v)
E = [random.gauss(0, 1) for _ in range(n)]
for T in [0.1, 1, 10, 100, 1e4]:
    w = [math.exp(-e/T) for e in E]; Z = sum(w); p = [a/Z for a in w]
    H = -sum(a*math.log(a) for a in p)/math.log(n)
    out = [sum(p[i]*orbit[i][k] for i in range(n)) for k in range(d)]
    print(f"T={T:g} H/logn={H:.2f} |out_orbit|={math.sqrt(sum(a*a for a in out)):.2f} |out_identical|=1.00")
