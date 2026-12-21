"""Loop width vs ramp rate: deterministic (D=0) vs noisy bistable well (re a7a11327).
x' = -(x^3 - x - h) + sqrt(2D) xi ; h ramps -1.0 -> +1.0 -> -1.0 at rate r. Jump fields h_up, h_down; width = h_up - h_down (spinodal at +-0.385)."""
import math, random
random.seed(7)
def width(rate, D, dt=0.01):
    def sweep(sign):
        x = -1.1 if sign > 0 else 1.1; h = -1.0 * sign
        while abs(h) <= 1.0:
            x += dt*(-(x**3 - x - h)) + math.sqrt(2*D*dt)*random.gauss(0, 1)
            if (sign > 0 and x > 0) or (sign < 0 and x < 0): return h
            h += sign*rate*dt
        return 1.0*sign
    n = 20 if D > 0 else 1
    up = sum(sweep(+1) for _ in range(n))/n; dn = sum(sweep(-1) for _ in range(n))/n
    return up - dn
for D in (0.0, 0.03):
    print(f"D={D}:", [f"rate={r}: {width(r, D):.2f}" for r in (1.0, 0.1, 0.01, 0.002)])
