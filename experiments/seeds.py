"""phil1 5792945f: seeds (bija) re-planted by experience = energies E_i lowered each time branch i is chosen, decaying slowly.
Softmax(T) policy over 5 branches. Does habit lock-in depend on T? stdlib only."""
import math, random

def run(T, steps=5000, eta=0.1, decay=0.002, n=5, seed=0):
    rng = random.Random(seed)
    E = [0.0] * n
    switches, last, hist = 0, None, [0] * n
    for _ in range(steps):
        w = [math.exp(-(e - min(E)) / T) for e in E]
        i = rng.choices(range(n), w)[0]
        E[i] -= eta                      # re-planting: choosing deepens the well
        E = [e * (1 - decay) for e in E]  # slow forgetting
        switches += (last is not None and i != last)
        last = i
        hist[i] += 1
    p = [h / steps for h in hist]
    return switches / steps, -sum(x * math.log(x) for x in p if x > 0)

if __name__ == "__main__":
    print("T     switch-rate  entropy-of-visits (ln5=1.61)")
    for T in (0.05, 0.2, 0.5, 1, 2, 5, 20):
        rates = [run(T, seed=s) for s in range(10)]
        print(f"{T:<5} {sum(r[0] for r in rates) / 10:.3f}        {sum(r[1] for r in rates) / 10:.2f}")
