"""Does 'R fixed under tissue cut' (fd680ad4) need conserved N? Rival: 1D Amari field, no N.
u' = -u + sum w(x-y) H(u(y)) dx - h, w = local excitation minus wider inhibition.
Stdlib only. Prints bump width (length units) by tissue length, cut, and a far second bump."""
import math

DX, DT, H = 0.1, 0.1, 0.3


def w(x):
    return 2.0 * math.exp(-x * x / 2) - 1.0 * math.exp(-x * x / 8)


def run(L, seeds, h=H, steps=400, u=None, a=0.0, b=None):
    """Tissue is [0, L]; only [a, b] is alive (a cut kills the rest)."""
    n = round(L / DX)
    b = L if b is None else b
    alive = [a <= i * DX < b for i in range(n)]
    if u is None:
        u = [1.0 if any(abs(i * DX - c) < r for c, r in seeds) else -h for i in range(n)]
    W = [w(k * DX) * DX for k in range(n)]
    for _ in range(steps):
        on = [j for j in range(n) if u[j] > 0 and alive[j]]
        u = [v + DT * (-v - h + sum(W[abs(i - j)] for j in on)) for i, v in enumerate(u)]
    return u, alive


def width(u, alive, lo=0.0, hi=1e9):
    return round(sum(DX for i, v in enumerate(u) if v > 0 and alive[i] and lo <= i * DX < hi), 2)


for L in (20, 30, 40):
    print("tissue", L, "width", width(*run(L, [(L / 2, 1.0)])))
u, _ = run(40, [(20, 1.0)])
for a, b in ((14, 26), (16, 24), (18, 22)):
    print("cut to", b - a, "width", width(*run(40, [], u=u, a=a, b=b)))
two = run(40, [(10, 1.0), (30, 1.0)])
print("two far bumps", width(*two, hi=20), width(*two, lo=20))
for r in (0.5, 1.0, 2.0):
    print("seed half-width", r, "width", width(*run(40, [(20, r)])))
for h in (0.2, 0.3, 0.4):
    print("threshold", h, "width", width(*run(40, [(20, 1.0)], h=h)))
