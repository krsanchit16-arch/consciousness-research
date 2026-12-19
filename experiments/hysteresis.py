"""P3 hysteresis: overdamped Langevin x in F=B(x²-1)² - h(T)x, h=a(T-Tc), noise temperature T.
x>0 = expanded basin, x<0 = contracted. Sweep T up then down; report switch temperatures vs sweep time. stdlib only."""
import math, random

B, A, TC, T_LO, T_HI, DT = 4.0, 8.0, 0.45, 0.10, 0.80, 0.01

def sweep(up, tau, rng):
    """First T at which x crosses the opposite sign (x starts in the basin favoured at the sweep start)."""
    n = int(tau / DT)
    x = -1.0 if up else 1.0
    for i in range(n):
        f = i / n
        T = T_LO + (T_HI - T_LO) * (f if up else 1 - f)
        force = -4 * B * x * (x * x - 1) + A * (T - TC)
        x += force * DT + math.sqrt(2 * T * DT) * rng.gauss(0, 1)
        if (x > 0.5) if up else (x < -0.5):
            return T
    return float("inf") if up else float("-inf")  # never switched

def median(v):
    v = sorted(v)
    return v[len(v) // 2]

if __name__ == "__main__":
    rng = random.Random(1)
    print(f"Tc (equal-depth wells) = {TC}")
    for tau in (20, 200, 2000):
        on = median([sweep(True, tau, rng) for _ in range(30)])
        off = median([sweep(False, tau, rng) for _ in range(30)])
        print(f"sweep time {tau:>4}: T_on(up)={on:.3f} T_off(down)={off:.3f} loop width={on - off:.3f}")
