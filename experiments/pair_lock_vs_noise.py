"""Is lock between two coupled oscillator areas non-monotonic in noise D? (re 01f7ec0b/1a51de4e)
Adler pair: dphi' = dw - 2K sin(phi) + sqrt(4D) xi. Lock index = |<exp(i phi)>|. Detuning dw inside and outside lock range 2K."""
import math, random
random.seed(5)
def lock(dw, K, D, steps=60000, dt=0.01):
    phi = 0.0; c = s = 0.0
    for i in range(steps):
        phi += dt*(dw - 2*K*math.sin(phi)) + math.sqrt(4*D*dt)*random.gauss(0, 1)
        if i > 5000: c += math.cos(phi); s += math.sin(phi)
    n = steps - 5000; return math.hypot(c, s)/n
K = 1.0
for dw in (0.0, 1.5, 2.5):
    print(f"dw={dw} (lock range 2K=2):", [f"D={D}:{lock(dw, K, D):.2f}" for D in (0.02, 0.1, 0.3, 0.6, 1.2, 2.5)])
