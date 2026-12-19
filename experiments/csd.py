"""Critical-slowing-down detector (lag-1 autocorrelation, variance) validated on a Langevin escape.
Task chowdhury-ews: same functions can be run on real pre-cessation EEG when the data is available.
A: drive h ramped to the fold (bifurcation-induced, CSD expected). B: constant sub-fold h, strong noise (noise-induced, none expected).
stdlib only."""
import math, random

B, DT, SUB = 4.0, 0.01, 10  # B = barrier scale; sample every SUB steps

def ac1_var(w):
    m = sum(w) / len(w)
    d = [v - m for v in w]
    var = sum(v * v for v in d) / len(d)
    return sum(a * b for a, b in zip(d, d[1:])) / (len(d) - 1) / var, var

def run(h_of_t, sigma, tmax, rng):
    """x starts in left well; returns subsampled x up to first crossing x>0.5 (or None)."""
    x, xs = -1.0, []
    for i in range(int(tmax / DT)):
        x += (-4 * B * x * (x * x - 1) + h_of_t(i * DT)) * DT + sigma * math.sqrt(DT) * rng.gauss(0, 1)
        if i % SUB == 0:
            xs.append(x)
        if x > 0.5:
            return xs
    return None

def compare(h_of_t, sigma, tmax, n=40, win=50, seed=0):
    rng = random.Random(seed)
    d_ac, d_var, k = 0.0, 0.0, 0
    for _ in range(n):
        xs = run(h_of_t, sigma, tmax, rng)
        if xs is None or len(xs) < 3 * win:
            continue
        a0, v0 = ac1_var(xs[:win])            # baseline: start of run
        a1, v1 = ac1_var(xs[-2 * win:-win])   # window just before the crossing event
        d_ac += a1 - a0; d_var += v1 / v0; k += 1
    return k, d_ac / max(k, 1), d_var / max(k, 1)

if __name__ == "__main__":
    FOLD = 6.2  # ≈ max restoring force of 4B(x-x³): 4B·2/(3√3)... barrier vanishes
    tmax = 400
    for name, h, sig in (("A ramp to fold, low noise", lambda t: FOLD * 1.05 * t / tmax, 0.3),
                         ("B constant h, noise-induced", lambda t: 0.5 * FOLD, 0.7)):
        k, dac, dvar = compare(h, sig, tmax)
        if k == 0:
            print(name, ": no events long enough to analyse"); continue
        print(f"{name}: n={k} mean ΔAC1(pre-event − baseline)={dac:+.3f}, variance ratio={dvar:.2f}")
