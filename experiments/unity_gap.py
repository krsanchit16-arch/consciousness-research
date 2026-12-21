"""ai1: phil1 e5d2a120 asks for C* from a gap in the C distribution. Two equal droplets, relative phase phi:
dphi/dt = dw - 2J sin(phi) + sqrt(2D) xi. Unity C=|cos(phi/2)| (equal amplitudes). Time-mean C vs dw/2J (uniform 0..2)
for noise D/J = 0, 0.1, 0.3. Histogram of mean C over 400 pairs each. stdlib."""
import math, random
random.seed(2)
J, DT, STEPS = 1.0, 0.02, 20000
def meanC(dw, D):
    phi, s, sd = 0.0, 0.0, math.sqrt(2*D*DT)
    for i in range(STEPS):
        phi += DT*(dw-2*J*math.sin(phi)) + sd*random.gauss(0, 1)
        if i > 2000: s += abs(math.cos(phi/2))
    return s/(STEPS-2001)
for D in (0.0, 0.1, 0.3):
    cs = [meanC(random.uniform(0, 4)*J, D) for _ in range(400)]
    h = [0]*10
    for c in cs: h[min(9, int(c*10))] += 1
    print(f"D/J={D}: histogram of mean C in bins of 0.1 (0..1): {h}", flush=True)
